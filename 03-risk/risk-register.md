# Risk register v0.1 · Northbridge Health Ltd
Prepared by: Junior GRC Analyst · Date: Sat 5 Dec 2026 · Method: [methodology.md](methodology.md) · Data: [risk-register.csv](risk-register.csv)

**13 risks:** 2 Critical · 7 High · 4 Medium · 0 Low. All 13 have an agreed owner.
**Above appetite today:** 8 risks touching care data confidentiality or missed care score above 9: R-01, R-04, R-03, R-06, R-07, R-08, R-10, and R-09 (R-02 is not counted because it concerns carers' GPS check-in/visit location data rather than service-user care data or missed care; if counted under personal-data privacy, the total is 9). After planned actions, 0 remain above 9.

| # | ID | Risk (short title) | Owner | L × I = Score | Rating | Treatment | Residual | Action due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | R-01 | Production database and backups not encrypted at rest | CTO (David Lin) | 3 × 5 = 15 | Critical | Mitigate | 5 Medium | 31 Dec 2026 |
| 2 | R-04 | Legacy `ci-deploy` IAM access key 412 days old and never rotated | CTO (David Lin) | 3 × 5 = 15 | Critical | Mitigate | 5 Medium | 18 Dec 2026 |
| 3 | R-02 | Carer GPS check-in and visit tracking operating without a completed DPIA | Head of Legal and DPO (Grace Whitfield) | 3 × 4 = 12 | High | Mitigate | 4 Low | Not yet agreed |
| 4 | R-03 | Missing documented agency sub-processor authorisations for Zendesk and SignalPost | Head of Legal and DPO (Grace Whitfield) | 3 × 4 = 12 | High | Mitigate | 4 Low | Not yet agreed |
| 5 | R-06 | No business continuity or written DR plan, no restore test, and single-region hosting | CTO (David Lin) | 3 × 4 = 12 | High | Mitigate | 8 Medium | 30 Jun 2027 |
| 6 | R-07 | Overdue annual penetration test and 3 open medium findings from Feb 2025 | Head of Security and Compliance (Priya Raman) | 3 × 4 = 12 | High | Mitigate | 8 Medium | Not yet agreed |
| 7 | R-08 | Slow remediation of critical/high container vulnerabilities and no formal patch SLA | CTO (David Lin) | 3 × 4 = 12 | High | Mitigate | 8 Medium | Not yet agreed |
| 8 | R-10 | CloudTrail S3 data events, log validation, alerting, and GuardDuty disabled in production | Head of Security and Compliance (Priya Raman) | 3 × 4 = 12 | High | Mitigate | 4 Low | Not yet agreed |
| 9 | R-09 | Unmanaged use of free ChatGPT on company laptops without an AI policy | Head of Security and Compliance (Priya Raman) | 4 × 3 = 12 | High | Mitigate | 3 Low | Not yet agreed |
| 10 | R-12 | Informal leaver access revocation outside Microsoft 365 with no checklist or log | IT Manager (Kwame Boateng) | 3 × 3 = 9 | Medium | Mitigate | 3 Low | Not yet agreed |
| 11 | R-05 | Unencrypted internal HTTP traffic between load balancer and application containers | CTO (David Lin) | 2 × 4 = 8 | Medium | Mitigate | 4 Low | Not yet agreed |
| 12 | R-11 | Engineers with production access do not undergo pre-employment DBS checks | CTO (David Lin) | 2 × 4 = 8 | Medium | Mitigate | 4 Low | Not yet agreed |
| 13 | R-13 | Service-user names written into CarePath CloudWatch application logs | CTO (David Lin) | 4 × 2 = 8 | Medium | Mitigate | 2 Low | 31 Mar 2027 |
| 1 | R-14 | Proposed AI rota pilot (Rotamind) data transfer, AI model, and agency notice gaps | Head of Customer Success (Marcus Hale) · Agreed 2026-12-09 | 4 × 4 = 16 | Critical | Mitigate | 8 Medium | 11 Jan 2027 |