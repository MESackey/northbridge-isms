# EXC-001 · AI note-taker (NoteNest) for Sales
Decision: Declined by Priya Raman, Thu 17 Dec 2026. Alternative: Microsoft Teams transcription (approved tool; no exception needed).

Requested by: Sofia Brennan (Sales Director), Mon 14 Dec 2026 · For: 3 account managers, customer calls
Policy: Acceptable Use Policy v2.1 §4.2: only approved tools may process Confidential or Restricted information.
Data on the calls: Restricted (identifiable service-user names alongside care/missed-visit details on Friday's renewal call and most renewal calls, per Sofia Brennan on 16 Dec).

## Options considered
| Option | What happens to the data | Meets Friday's need? | Needs an exception? |
| --- | --- | --- | --- |
| NoteNest free tier (as requested) | Stored in the US and NoteNest's terms allow recordings to be used for model training; puts Restricted call data with an unapproved US AI vendor. | No — unapproved tool with unvetted US storage and model training on Restricted call data. | Yes (and not recommended). |
| NoteNest business tier ($18 per user per month) | Commercial tier with business terms, but NoteNest is still an unapproved supplier with no completed TPRM/sub-processor assessment (unlike Rotamind in GRC-007) and cannot be vetted before Friday. | No — not an approved supplier and cannot complete supplier due diligence before Friday's call. | Yes (requires full supplier assessment and governance sign-off first). |
| Microsoft Teams transcription (approved) | Stays in Northbridge's M365 tenant in UK data centres, expires automatically after 60 days, and displays a call banner to everyone including guests (Kwame Boateng, 16 Dec); no AI summary generated. | Yes — provides a call transcript for Friday's call without needing a new vendor or policy exception. | No. |

## Risk score: the request as asked (free tier)
Scenario: Three account managers use the NoteNest free tier to record and process customer calls (including Friday's renewal call, which is likely to name two service users with missed visits) where recordings are stored in the US and used to train NoteNest's models.
Likelihood: 5 — matches `"Over 80%. Happened here in the last 12 months, or no effective control exists."` because there is no effective control between the recording and NoteNest's servers on the free tier when calls go through it.
Impact: 4 — matches `"health data of 10+ people"` and `"Reportable to the ICO…"` across recurring renewal calls naming service users alongside care/missed-visit details for three account managers over up to six months.
Score and rating: 5 × 4 = 20 (Critical) on the request as asked.
Who could approve it at this score (§9): Under methodology v1.0 §9, a Critical rating (15+) sits with the Board only—not the analyst or a single manager—though Priya Raman confirmed on 16 Dec (and reiterated on 17 Dec) that declining a request is hers at any score.

## Recommendation
Decline the NoteNest free-tier exception request. Microsoft Teams is already approved and provides transcription in UK M365 data centres with a 60-day retention limit and guest banner, meeting Friday's call need immediately without a policy exception. If the Sales team later wants an approved AI note-taker or summary capability for calls with Restricted data, it should go through a formal supplier assessment like GRC-007 (with UK/EU data residency, no model training on Restricted data, DPIA/sub-processor checks, and contract terms) before any data is shared.

## Telling call participants
"Before we start, please note that Microsoft Teams is transcribing this call—you'll see a banner on screen—and the recording and transcript stay in our UK Microsoft 365 environment and are automatically deleted after 60 days."

## Link to the register
Update `R-09` (unapproved AI tools) in `03-risk/risk-register.csv` and `03-risk/risk-register.md` on Saturday to reflect this NoteNest exception request alongside existing unapproved AI tool usage. 
Review date: 2027-01-15 — chosen to coincide with the January 2027 assessment for a paid AI note-taker requested by Sofia Brennan so we verify that the NoteNest decline has held and no unapproved tool usage or free-account retention continues into the new assessment cycle. 