# Month-2 report · Northbridge Health Ltd (23 Nov – 19 Dec 2026)
*Prepared Thu 17 Dec 2026 (metrics as of 17 Dec 2026; note: final paperwork/report deadline of Sat 19 Dec 12:00 passed prior to Sunday 20 Dec review).*

## Delivered
- Completed and closed four tickets on time (`GRC-005` through `GRC-008`), covering customer security assurance, risk register v0.1 (`03-risk/methodology.md` v1.0 and 14 scored risks `R-01`–`R-14`), Tier 1–3 supplier tiering and the Rotamind pilot assessment (`04-vendors/vendor-inventory.csv` and `04-vendors/rotamind-assessment.md`), and the NoteNest exception review (`05-policy/EXC-001-ai-note-taker.md` and `05-policy/exceptions-log.csv`).

## Found
- **Unencrypted production storage (`R-01`) and unrotated IAM key (`R-04`):** CarePath database/backups remain unencrypted (`R-01`, due `31 Dec 2026`) and the static `ci-deploy` IAM key remains unrotated (`R-04`, due `18 Dec 2026`); both were escalated to the CEO.
- **Unapproved AI tool usage and sign-ups (`R-09` and `EXC-001`):** Alongside prior free ChatGPT usage in `GRC-005`, an account manager signed up for a free NoteNest account with no technical control blocking sign-ups (no call data shared; NoteNest free-tier exception declined by Priya Raman on `17 Dec 2026`, re-scoring `R-09` to `5 × 4 = 20, Critical`, triggering CEO notice within 24 hours and a 14-day treatment plan).
- **Zero prior supplier assessments (`04-vendors/vendor-inventory.csv`):** 11 of 12 listed suppliers show `Last assessed` as `Never` (Rotamind was assessed on `9 Dec 2026` under `GRC-007`), and the Rotamind pilot review exposed Restricted data/US AI transfer gaps, an unverified 72-hour breach notice window vs. our 24-hour Eastmere commitment, and a 30-day agency notice window pushing earliest data flow to `Mon 11 Jan 2027` (`R-14`).
- **DPIA and sub-processor governance gaps (`R-02` and `R-03`):** Carer location/GPS tracking still lacks a completed DPIA (`R-02`), and sub-processor authorisation/notice controls require ongoing enforcement (`R-03`, `R-14`).

## Blocked
- Critical risk `R-09` (`20, Critical`) requires a 24-hour CEO notice and 14-day treatment plan; High-risk treatment-plan target dates for `R-02`, `R-03`, `R-06`, `R-07`, `R-08`, and `R-10` remain pending owner target dates ahead of the `2 Jan 2027` methodology deadline.
- Rotamind pilot data transfer cannot start until pre-data conditions are met and the 30-day agency notice window clears (earliest `Mon 11 Jan 2027` if notices go out `Fri 11 Dec 2026` with no objections; DPIA due `Fri 18 Dec 2026`; contract clauses and GPS export removal due `Mon 4 Jan 2027`).

## Next month
- GRC-009 · Phishing simulation results
- GRC-010 · Unplanned (opens Tue 29 Dec 19:00)
- GRC-011 · Quarterly access review
- GRC-012 · Full risk assessment and treatment plan
- GRC-013 · Board summary

## Key metrics (as of 17 Dec 2026)
- **Risks by rating (14 total):** 4 Critical (`R-01`, `R-04`, `R-09`, `R-14`) · 6 High · 4 Medium · 0 Low.
- **Tickets on time (GRC-005 to GRC-008):** 4 of 4.
- **Suppliers never assessed:** 11 of 12 (Rotamind assessed `9 Dec 2026`).
- **Overdue actions (as of 17 Dec):** 0. `R-04` due `18 Dec`; completion not yet confirmed.