"""Print the risk-register.md table from risk-register.csv (the CSV is the source of truth).
Run from the repo root:  python3 tools/register_table.py
Then paste the output over the table in 03-risk/risk-register.md."""
import csv
from datetime import date

# Short titles for the readable register. Add a line here when a new risk is added.
TITLES = {
    "R-01": "Unencrypted CarePath production database and backups",
    "R-02": "Carer GPS check-in and visit tracking operating without a completed DPIA",
    "R-03": "Missing documented agency sub-processor authorisations for Zendesk and SignalPost",
    "R-04": "Unrotated 412-day `ci-deploy` static IAM key",
    "R-05": "Unencrypted internal HTTP traffic between load balancer and application containers",
    "R-06": "No business continuity or written DR plan, no restore test, and single-region hosting",
    "R-07": "Overdue annual penetration test and 3 open medium findings from Feb 2025",
    "R-08": "Slow remediation of critical/high container vulnerabilities and no formal patch SLA",
    "R-09": "Unapproved AI tools (including free ChatGPT and NoteNest free-tier request/sign-up, EXC-001)",
    "R-10": "CloudTrail S3 data events, log validation, alerting, and GuardDuty disabled in production",
    "R-11": "Engineers with production access do not undergo pre-employment DBS checks",
    "R-12": "Informal leaver access revocation outside Microsoft 365 with no checklist or log",
    "R-13": "Service-user names written into CarePath CloudWatch application logs",
    "R-14": "Proposed AI rota pilot (Rotamind) data transfer, AI model, and agency notice gaps",
}

def due(text):
    try:
        return date.fromisoformat(text).strftime("%d %b %Y").lstrip("0")
    except ValueError:
        return text

rows = list(csv.DictReader(open("03-risk/risk-register.csv", encoding="utf-8")))
# Highest score first; ties broken by higher impact, then by ID.
rows.sort(key=lambda r: (-int(r["Inherent score"]), -int(r["I"]), r["ID"]))

print("| # | ID | Risk | Owner | Inherent | Rating | Treatment | Residual | Action due |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for n, r in enumerate(rows, 1):
    print(f"| {n} | {r['ID']} | {TITLES.get(r['ID'], 'TITLE MISSING')} | {r['Owner']} | "
          f"{r['L']} × {r['I']} = {r['Inherent score']} | {r['Rating']} | {r['Treatment']} | "
          f"{r['Residual score']} {r['Residual rating']} | {due(r['Action due'])} |")