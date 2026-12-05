# Risk owner agreement requests · GRC-006
Sent by: Junior GRC Analyst · Date: Tue 1 Dec 2026 · Response requested by: Thu 3 Dec 2026

## To: David Lin (CTO) · Tue 1 Dec 2026
**Subject:** Risk ownership: 5 risks for the new register

Hi David,

Priya has asked me to rebuild our risk register for the January board. I'm proposing you as owner of the risks below, because they sit in AWS, platform infrastructure, and engineering.

Owning a risk means you decide how we treat it, you're accountable for the actions (Leo or Tom may deliver them), and you review it quarterly. It doesn't mean fixing it yourself.

- R-01: Production database and backups not encrypted at rest (C-12)
- R-04: Legacy `ci-deploy` IAM access key 412 days old and never rotated (C-16)
- R-05: Unencrypted internal HTTP traffic between load balancer and application containers (C-17)
- R-06: No business continuity or written disaster recovery plan, no planned restore test, and single-region hosting (C-22)
- R-08: Inconsistent remediation of critical/high container vulnerabilities and no formal patch SLA (C-23)

Could you reply by **Thu 3 Dec** to agree, or tell me who should own them instead? You'll see the scores before Priya does.

### Update · Tue 1 Dec 2026
Hi David,

Following review with Kwame and Priya today, I am also proposing you as owner of two additional risks that sit under Engineering and AWS:

- R-11: Engineers with production access do not undergo pre-employment DBS checks (C-20 — redirected by Kwame and Priya as production access and engineering vetting decisions sit with the CTO)
- R-13: Service-user names written into CarePath CloudWatch application logs (C-07 — AWS CloudWatch logging)

Please include R-11 and R-13 in your reply by **Thu 3 Dec**.

**Reply:** Wed 2 Dec · Agreed R-01, R-04, R-05, R-06, R-08, and R-11. Disputed R-13 score ("the log-lines-with-names risk is Low at most. Nobody reads CloudWatch. I'll own it if it's scored sensibly.").

### Reply on R-13 · Thu 3 Dec 2026
Hi David,

Thank you for confirming ownership of R-01, R-04, R-05, R-06, R-08, and R-11.

On R-13, Leo confirmed engineers check CloudWatch logs "most days", keeping Likelihood at 4, while log lines hold only names and visit times (no health data) for 9 MFA-protected staff, lowering Impact to 2.

Revised score: **L4 × I2 = 8 (Medium)**.

Will you agree to own R-13 at Medium (8)? If we still disagree, Priya will decide per our methodology.

**Reply:** (pending)

### Treatment plan date · Sat 5 Dec 2026
Hi David,

Could you give me a target date for the actions on R-08 before 2 Jan? Our methodology requires a treatment plan within 30 days for High risks (R-06 already has your 30 Jun 2027 target).

---

## To: Grace Whitfield (Head of Legal and DPO) · Tue 1 Dec 2026
**Subject:** Risk ownership: 2 privacy & sub-processor risks for the new register

Hi Grace,

Priya has asked me to rebuild our risk register for the January board. I'm proposing you as owner of the two risks below, because they sit under UK GDPR governance, DPIAs, and sub-processor authorisations.

Owning a risk means you decide how we treat it, you're accountable for the actions, and you review it quarterly.

- R-02: Carer GPS check-in and visit tracking operating without a completed DPIA (C-13)
- R-03: Missing documented agency sub-processor authorisations for Zendesk and SignalPost (C-14)

Could you reply by **Thu 3 Dec** to agree, or tell me who should own them instead? You'll see the scores before Priya does.

**Reply:** Tue 1 Dec · Agreed R-02 and R-03. Noted correction on R-02: GPS tracking affects about 9,800 carers (not service users). Confirmed sub-processor notices for R-03 go to agencies by 4 Dec.

### Treatment plan dates · Sat 5 Dec 2026
Hi Grace,

Could you give me a target date for the actions on R-02 and R-03 before 2 Jan? Our methodology requires a treatment plan within 30 days for High risks.

---

## To: Priya Raman (Head of Security and Compliance) · Tue 1 Dec 2026
**Subject:** Risk ownership: 3 security governance & monitoring risks for the new register

Hi Priya,

As part of rebuilding the risk register for the January board, I'm proposing you as owner of the three risks below, because they cover assurance testing, security monitoring, and AI governance policy.

Owning a risk means you decide how we treat it, you're accountable for the actions, and you review it quarterly.

- R-07: Overdue annual penetration test and 3 open medium findings from Feb 2025 (C-15)
- R-09: Unmanaged use of free ChatGPT on company laptops without an AI policy (C-24)
- R-10: Missing AWS CloudTrail audit logging in production (C-01)

Could you reply by **Thu 3 Dec** to agree, or tell me who should own them instead? You'll see the scores before they go into the final board pack.

**Reply:** Tue 1 Dec · Agreed R-07 and R-09. Agreed R-10 in principle, subject to confirming production CloudTrail status with Leo before scoring.

### Treatment plan dates · Sat 5 Dec 2026
Hi Priya,

Could you give me a target date for the actions on R-07, R-09, and R-10 before 2 Jan? Our methodology requires a treatment plan within 30 days for High risks.

---

## To: Kwame Boateng (IT Manager) · Tue 1 Dec 2026
**Subject:** Risk ownership: 2 identity & vetting risks for the new register

Hi Kwame,

Priya has asked me to rebuild our risk register for the January board. I'm proposing you as owner of the two risks below, because they cover staff vetting and leaver access revocation across IT systems.

Owning a risk means you decide how we treat it, you're accountable for the actions (with HR or Engineering support where needed), and you review it quarterly.

- R-11: Engineers with production access do not undergo pre-employment DBS checks (C-20)
- R-12: Leaver access revocation outside Microsoft 365 lacks a formal checklist or removal record (C-21)

Could you reply by **Thu 3 Dec** to agree, or tell me who should own them instead? You'll see the scores before Priya does.

**Reply:** Sat 5 Dec · Agreed to own R-13 at Medium (8), with redacting names from CloudWatch logs targeted for **31 Mar 2027** (Leo Park, Q1 list). Also confirmed R-04 target date: Leo will replace the `ci-deploy` key with short-lived role credentials by **18 Dec 2026**.

**Reply:** Tue 1 Dec · Agreed R-12. Declined R-11 (vetting decisions and engineers sit with the CTO); suggested David Lin.

---

## To: Leo Park (Platform Engineering Lead) · Tue 1 Dec 2026
**Subject:** Production CloudTrail check for risk register (R-10 / C-01)

Hi Leo,

Does the production AWS account have a CloudTrail trail logging all regions? A screenshot of CloudTrail → Trails (names only, no IDs) would do. Could you confirm by **Thu 3 Dec** so I know whether to include R-10 in the register?

**Reply:** Tue 1 Dec · Confirmed production has a trail (`carepath-audit`) logging management events in all regions to an S3 bucket, but S3 data events are off (cannot see who read DBS scans or care-plan PDFs), log file validation is off, nobody reviews or alerts on logs, and GuardDuty is off.

---

## To: Leo Park (Platform Engineering Lead) · Thu 3 Dec 2026
**Subject:** Quick factual check for R-13 (CloudWatch log access and usage)

Hi Leo,

Quick factual check for R-13: roughly how many people can read the CarePath CloudWatch log groups, and how often do engineers look at those logs when troubleshooting?

**Reply:** Thu 3 Dec · Confirmed 9 people (8 engineers and Tom) can read the logs, all signing in via IAM Identity Center with MFA and no one outside engineering having access; engineers check CloudWatch "most days" when debugging agency issues (typically seeing a few dozen lines with names); lines contain only a name and visit time (e.g. `visit 48213 checked in: <name>, 09:14`) with no medication, care notes, or health details; logs are retained for 1 year.