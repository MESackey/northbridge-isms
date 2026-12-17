# Month-2 report · Northbridge Health Ltd (23 Nov – 19 Dec 2026)

## Delivered
- Completed and closed four tickets on time (`GRC-005` through `GRC-008`), covering customer security assurance, risk register v0.1 (`03-risk/methodology.md` v1.0 and 14 scored risks `R-01`–`R-14`), Tier 1–3 supplier tiering and the Rotamind pilot assessment (`04-vendors/vendor-inventory.csv` and `04-vendors/rotamind-assessment.md`), and the NoteNest exception review (`05-policy/EXC-001-ai-note-taker.md` and `05-policy/exceptions-log.csv`).

## Found
- **Unencrypted production storage (`R-01` and `L5`):** CarePath database/backups and the `reports-legacy` root EBS volume (`/dev/xvda`) lack encryption at rest, while unrotated static IAM credentials (`R-04`) and a 43-day-old AMI on `reports-legacy` (`L7`) add cloud hygiene exposure.
- **Zero prior supplier assessments (`04-vendors/vendor-inventory.csv`):** All 12 listed suppliers show `Last assessed` as `Never`, and the Rotamind pilot review exposed Restricted data/US AI transfer gaps, an unverified 72-hour breach notice window vs. our 24-hour Eastmere commitment, and a 30-day agency notice window pushing earliest data flow to `Mon 11 Jan 2027` (`R-14`).
- **Unapproved AI tool usage and sign-ups (`R-09` and `EXC-001`):** Alongside prior free ChatGPT usage in `GRC-005`, an account manager signed up for a free NoteNest account with no technical control blocking sign-ups (no call data shared; NoteNest free-tier exception declined by Priya Raman on `17 Dec 2026` in favour of Microsoft Teams transcription).
- **DPIA and sub-processor governance gaps (`R-02` and `R-03`):** Carer location/GPS tracking still lacks a completed DPIA (`R-02`), and sub-processor authorisation/notice controls require ongoing enforcement (`R-03`, `R-14`).

## Blocked
- High-risk treatment-plan target dates for several `High` risks (`R-02`, `R-03`, `R-06`, `R-07`, `R-08`, `R-09`, `R-10`) remain pending owner target dates ahead of the `2 Jan 2027` methodology deadline, and `R-09` still has `Action due` as `Not yet agreed`.
- Rotamind pilot data transfer cannot start until pre-data conditions are met and the 30-day agency notice window clears (earliest `Mon 11 Jan 2027` if notices go out `Fri 11 Dec 2026` with no objections; DPIA due `Fri 18 Dec 2026`; contract clauses and GPS export removal due `Mon 4 Jan 2027`).

## Next month
- **GRC-009:** Phishing simulation and awareness follow-up
- **GRC-010:** Vendor breach response readiness
- **GRC-011:** User and privileged access review
- **GRC-012:** Full risk assessment and treatment plan
- **GRC-013:** Executive and board risk summary

## Key metrics
- **Risks by rating (14 total):** 3 Critical (`R-01`, `R-04`, `R-09` re-scored to `20`, plus `R-14` at `16`), 7 High, 4 Medium, 0 Low.
- **Tickets on time (GRC-005 to GRC-008):** 4 of 4 closed on time.
- **Suppliers never assessed:** 12 of 12 in `04-vendors/vendor-inventory.csv` show `Last assessed` as `Never`.
- **Overdue register actions (as of 19 Dec 2026):** Check `Action due` dates prior to `2026-12-19` against owner completion records before reporting any overdue action.