Decision: (pending)

# Vendor security assessment · Rotamind · GRC-007
Prepared by: Junior GRC Analyst · Date: Mon 7 Dec 2026
Requested by: Marcus Hale (Head of Customer Success). Service: AI carer-rota optimisation. Contract value: Unknown. Start date: January 2027 (3-month pilot, 5 agencies).
Access, how data moves: a nightly export from CarePath to Rotamind on Google Cloud (London). Route explanations are generated through a US-based AI model API.
Tier: Tier 1 (proposed under A2), because the export involves Restricted location/care-related data and supports carer scheduling across five agencies.
Evidence received: Rotamind's questionnaire answers (Mon 7 Dec) only. No certificate, no policies, no pen test report.

## Data in scope
| Data item | Whose data | Classification | Why | Does Rotamind need it in this form? |
| --- | --- | --- | --- | --- |
| Visit schedules | Service users and carers | Restricted | Shows when and where care visits are scheduled to occur, which alongside postcodes reveals vulnerable service users' care routines and addresses | Unclear: ask Rotamind (check whether anonymised/pseudonymised shift slots or visit times without identifiable service-user/agency links suffice for route optimisation) |
| Carers' home postcodes | Carers | Restricted | Location/address data used to calculate travel routes from home or shift start/end points | Unclear: ask Rotamind (check whether outward postcode/area or travel-time matrix from shift origin works without full home postcode) |
| Carers' GPS check-in history | Carers | Restricted | Location tracking history showing where carers have been and checked in | No — a rota optimiser plans schedules and travel; historical GPS check-in traces are not needed for rota optimisation and expand existing DPIA gap `R-02` |
| Service users' postcodes | Service users | Restricted | Location/address data indicating where vulnerable individuals receive care, especially when paired with visit schedules | Unclear: ask Rotamind (check whether postcode district such as `SW1A` or geocoded travel matrix suffices instead of full residential postcode) |

Records in scope: unknown; asked Marcus for the five agencies' service-user and carer counts.

## Findings by domain
(To be completed in Step 3/4 once questionnaire answers and follow-up replies are reviewed.)