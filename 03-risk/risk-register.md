# Risk register v0.1 · Northbridge Health Ltd
Prepared by: Junior GRC Analyst · Date: Sat 5 Dec 2026 · Method: [methodology.md](methodology.md) · Data: [risk-register.csv](risk-register.csv)

**14 risks:** 4 Critical · 6 High · 4 Medium · 0 Low. All 14 have an agreed owner.
**Above appetite today:** 10 risks touching care data confidentiality or missed care score above 9: R-09, R-14, R-01, R-04, R-03, R-06, R-07, R-08, R-10, and R-11 (adjust if `R-11` is below 9; `R-02` is not counted because it concerns carers' GPS check-in/visit location data rather than service-user care data or missed care). After planned actions, 0 remain above 9.

| # | ID | Risk | Owner | Inherent | Rating | Treatment | Residual | Action due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | R-09 | Unapproved AI tools (including free ChatGPT and NoteNest free-tier request/sign-up, `EXC-001`) | Head of Security and Compliance (Priya Raman) · Agreed 2026-12-04 | 5 × 4 = 20 | Critical | Mitigate | 8 Medium | Not yet agreed |
| 2 | R-14 | Proposed AI rota pilot (Rotamind) data transfer, AI model, and agency notice gaps | Head of Customer Success (Marcus Hale) · Agreed 2026-12-09 | 4 × 4 = 16 | Critical | Mitigate | 8 Medium | 11 Jan 2027 |
| 3 | R-01 | Unencrypted CarePath production database and backups | CTO (David Lin) | 5 × 3 = 15 | Critical | Mitigate | — | 31 Dec 2026 |
| 4 | R-04 | Unrotated 412-day `ci-deploy` static IAM key | CTO (David Lin) | 3 × 5 = 15 | Critical | Mitigate | — | 18 Dec 2026 |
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