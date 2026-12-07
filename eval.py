"""Checks: both invoices extracted, amounts exact, validation passes, drain log written."""
import json, subprocess, sys, os
sys.path.insert(0, ".")
from main import run_workflow

def check(name, cond):
    print(("PASS" if cond else "FAIL"), "-", name); return cond

workflow = json.load(open("workflow.json"))
invoices = json.load(open("data/invoices.json"))
rows, drain = run_workflow(workflow, invoices)
ok = True
ok &= check("2 spreadsheet rows produced", len(rows) == 2)
ok &= check("INV-1001 amount is 1250.00", rows[0]["amount_usd"] == 1250.00)
ok &= check("INV-1002 amount is 89.50", rows[1]["amount_usd"] == 89.50)
ok &= check("all rows valid", all(r["valid"] for r in rows))
subprocess.run([sys.executable, "main.py"], check=True, capture_output=True)
ok &= check("drain.log written with 2 events", os.path.exists("drain.log") and len(open("drain.log").readlines()) == 2)
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
