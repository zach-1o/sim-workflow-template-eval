"""Sim Workflow Template + Eval Harness (Sim pitch demo).
Workflow-as-code: invoice-from-email into a spreadsheet, with a run log and
a Splunk-style data drain (JSON lines). LLM_SEAM: extraction is regex here.
"""
import json, re, datetime

def run_workflow(workflow, invoices):
    rows, drain = [], []
    for inv in invoices:
        m = re.search(r"Invoice (\S+) for \$([\d,]+\.\d{2}) due (\d{1,2} \w+ \d{4})", inv["text"])
        if not m:
            drain.append({"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                          "email": inv["email_id"], "status": "FAILED", "reason": "no invoice pattern found"})
            continue
        number, amount, due = m.group(1), float(m.group(2).replace(",", "")), m.group(3)
        valid = amount > 0
        rows.append({"invoice": number, "amount_usd": amount, "due": due, "from": inv["from"], "valid": valid})
        drain.append({"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      "email": inv["email_id"], "status": "OK" if valid else "FAILED",
                      "invoice": number, "amount_usd": amount})
    return rows, drain

def main():
    workflow = json.load(open("workflow.json"))
    invoices = json.load(open("data/invoices.json"))
    print(f"Workflow: {workflow['name']} v{workflow['version']} — steps: {', '.join(s['step'] for s in workflow['steps'])}")
    rows, drain = run_workflow(workflow, invoices)
    print("Spreadsheet rows:")
    for r in rows:
        print(" ", r)
    with open("drain.log", "w") as f:
        for d in drain:
            f.write(json.dumps(d) + "\n")
    print(f"Data drain written to drain.log ({len(drain)} events).")

if __name__ == "__main__":
    main()
