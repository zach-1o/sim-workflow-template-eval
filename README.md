# Sim Workflow Template + Eval Harness — Sim

Built for Amit Sahu's application — IIT Madras, Computer Science, Bengaluru, India. Available full-time now, remote from India.

## The problem
Sim's Forward Deployed Engineers turn customer workflows into agents that run in production, owning deployments end to end — integrations, agents, evals, continuous improvement. Their newest releases are dominated by governed enterprise rollouts: audit records for integration tool calls, credential groups, SIEM log streaming. This template ships one library use case (invoice-from-email into a spreadsheet) with pass/fail evals and a Splunk-style data drain already wired in, so a deployment ships with its continuous-improvement loop built, not bolted on.

## What this does
See `main.py` — runnable with the Python standard library only, no API keys needed.
A deterministic mock stands in where a real LLM API would plug in (marked `LLM_SEAM` in the code); swap that function for an OpenAI/Gemini/Claude call and nothing else changes.

## Run it
```bash
python3 main.py        # demo on the sample data in data/
python3 eval.py        # runs the checks and prints a pass/fail report
```

## Push it to GitHub
```bash
cd sim-workflow-template-eval
git init
git add .
git commit -m "Initial commit: Sim Workflow Template + Eval Harness — Sim"
git branch -M main
git remote add origin https://github.com/zach-1o/sim-workflow-template-eval.git
git push -u origin main
```
Repo name: `sim-workflow-template-eval` — create it on github.com/zach-1o first (empty repo, no README).
