# Risk management methodology · Northbridge Health Ltd
Version 1.0 · Approved by Priya Raman, 5 Dec 2026

## 1. Purpose
This methodology establishes consistent, repeatable rules for identifying, scoring, treating, and reviewing information security risks across Northbridge Health Ltd's ISMS scope so that any two reviewers reach the same score from the same evidence. It ensures the board and executive leadership can rely on the risk register when prioritising remediation and approving risk acceptance.

## 2. Definitions
- **Risk:** The potential that a threat will exploit a vulnerability to harm the confidentiality, integrity, or availability of Northbridge's information assets, care delivery, or regulatory compliance.
- **Risk statement:** A structured single-event statement written as: *"Because of [cause], [event] could happen, leading to [consequence]."*
- **Inherent risk:** **The current risk level taking into account the existing controls already in place today** (also referred to as "current risk"). *(Note: some audit frameworks define inherent risk before any controls; Northbridge scores inherent risk with existing controls so scores reflect today's actual exposure.)*
- **Residual risk:** The expected risk level remaining after planned treatment actions are completed and verified.
- **Scenario:** The realistic worst-case event documented and scored for a given risk, allowing reviewers to evaluate the scenario directly rather than debating numbers in the abstract.
- **Risk owner vs. action owner:** The **risk owner** (department head or above, recorded as `Role (Name)`) decides the treatment option, holds accountability for funding and governance, reviews the risk quarterly, and signs off within authority limits. The **action owner** delivers specific remediation tasks by an agreed target date.

## 3. How to score a risk (step by step)
1. **Write the risk statement:** Express a single realistic cause, event, and consequence using `"Because of…, … could happen, leading to…"`.
2. **Write the scenario:** Document the specific realistic worst-case scenario being scored (including the affected data subjects, record volume, or service disruption).
3. **List existing controls:** Record all controls currently operating and verified (or owner-confirmed) today.
4. **Choose Likelihood (L) using the rule text:** Score the likelihood of the scenario occurring over the next 12 months (1–5) using Section 4. **When a risk sits between two levels, quote the sentence from the scale that you matched, in the register's Existing controls or Threat field. If no sentence matches, choose the lower level and note why.**
5. **Choose Impact (I) as the highest row for that scenario:** Evaluate the realistic worst-case scenario across all impact categories in Section 5 and take the highest applicable level (1–5).
6. **Multiply, then read off the rating:** Calculate `Score = L × I` (1–25) and assign the corresponding Rating, response expectation, and acceptance authority from Sections 6 and 9.

## 4. Likelihood scale (next 12 months)
| Score | Label | Rule |
| --- | --- | --- |
| 1 | Rare | Under 5%. Not seen in our sector; several controls would have to fail at once. |
| 2 | Unlikely | 5–20%. Seen in the sector; our controls are mostly in place. |
| 3 | Possible | 20–50%. Hit a peer in the last 2 years; our controls are partial. |
| 4 | Likely | 50–80%. Known weakness, active threat, or a near miss here. |
| 5 | Almost certain | Over 80%. Happened here in the last 12 months, or no effective control exists. |

## 5. Impact scale
*(Take the highest row that applies.)*

| Score | Label | Money | Data | Service and safety | Regulatory and reputation |
| --- | --- | --- | --- | --- | --- |
| 1 | Negligible | Under £10k | No personal data | Under 1 hour degraded | None |
| 2 | Minor | £10k–£50k | Under 100 non-sensitive records | Under 4 hours degraded | Internal only |
| 3 | Moderate | £50k–£250k | 100–1,000 records, or health data of under 10 people | 4–24 hours down | Customer complaint or contract warning |
| 4 | Major | £250k–£1m | 1,000–10,000 records, or health data of 10+ people | 1–3 days down; care visits missed | Reportable to the ICO; a council contract at risk |
| 5 | Severe | Over £1m | Over 10,000 records | Over 3 days down, or harm to a service user (e.g. missed medication) | ICO enforcement; loss of Eastmere or the NHS pilots; national press |

## 6. Score, rating and response
| Score | Rating | Response |
| --- | --- | --- |
| 15–25 | Critical | CEO told within 24 hours; treatment plan within 14 days |
| 10–14 | High | Treatment plan within 30 days |
| 5–9 | Medium | Treatment plan within 90 days |
| 1–4 | Low | Monitor; review yearly |

The CEO-notice rule applies to risks in live operation. Risks scored for a proposed activity (such as a new supplier) are reported through its decision record until it goes live. *(added 9 Dec 2026, Priya Raman)*

## 7. Risk appetite
Low appetite for any risk to the confidentiality of care data or to service availability that could cause missed care. Target residual score for those risks: 9 or below. Moderate appetite for commercial and delivery risk.

In practice, any risk affecting the confidentiality of care data or the risk of missed care with a residual score above 9 cannot be left untreated—it requires a funded treatment plan to bring residual risk to 9 or below, or formal board/executive acceptance under Section 9.

## 8. Treatment options
- **Mitigate:** Reduce likelihood or impact by implementing or strengthening technical, procedural, or contractual controls (for example, encrypting CarePath's production RDS database and backups under R-01).
- **Transfer:** Share or shift financial or operational impact to a third party through contracts or insurance (for example, buying cyber insurance or binding sub-processor data-protection clauses).
- **Avoid:** Eliminate the risk by stopping the activity or removing the vulnerable component (for example, retiring an unused legacy IAM user or banning unapproved AI tools for work data).
- **Accept:** Retain the risk without further treatment where residual risk is within appetite or remediation is disproportionate, subject to formal sign-off by the authority level in Section 9 (for example, formally accepting a Low residual risk after control implementation).

## 9. Who can accept a risk
| Rating | Authority | Maximum period |
| --- | --- | --- |
| Low | Risk owner | 12 months |
| Medium | Head of Security and Compliance | 12 months |
| High | CTO and CEO together | 6 months |
| Critical | Board only | 3 months, with a mitigation plan |

## 10. Review
The risk register is submitted to the security steering group for formal review every quarter, starting in January 2027. Risk owners review their assigned risks, action progress, and residual scores at each quarterly cycle (and sooner if a major incident, audit finding, or architectural change occurs). When a risk owner disputes a proposed score, both views and the underlying evidence are recorded in the ticket or register notes. Scores are determined strictly against the rule sentences in Sections 4 and 5 rather than organisational seniority, and factual claims (such as system usage or control status) are verified before re-scoring. If a disagreement remains unresolved after reviewing the evidence, the Head of Security and Compliance decides the score, and the risk owner may escalate or seek formal risk acceptance under Section 9.

## 11. Worked examples

### Example 1 · R-01: why Likelihood is 3, not 4
**Scenario:** an attacker with stolen engineer credentials, or a careless insider, copies a database snapshot outside the account and reads it.
**Likelihood 3, not 4.** Rule 4 says "Known weakness", and the missing encryption *is* known. But exploiting it needs a second failure first: someone must get into AWS, past MFA. Rule 3, "our controls are partial", matches better. **Lesson:** a known weakness is not the same as a likely event. Score how likely the event is.
**Impact 5.** One snapshot is the whole database: more than 10,000 health records ("Over 10,000 records"), plus "ICO enforcement".
**Score:** 3 × 5 = 15, Critical.

### Example 2 · R-06: why Impact is 4, not 5
**Scenario:** an extended AWS eu-west-2 outage or severe database failure takes CarePath offline for 1–3 days, preventing carers from accessing schedules and causing missed care visits.
**Likelihood 3.** Automated RDS backups run in `eu-west-2` (35-day retention), but there is no BCP, no written DR plan, no planned restore test, and no multi-region failover. Rule 3, "our controls are partial", matches.
**Impact 4, not 5.** On the Operations scale, 1–3 days of downtime causing missed care visits matches Impact 4 ("1–3 days down; care visits missed"). Impact 5 requires "Over 3 days down, or harm to a service user" (for example, an outage lasting more than three days or causing missed critical medication and clinical harm). **Lesson:** the Impact score must match the exact outage duration and consequence stated in the scenario.
**Score:** 3 × 4 = 12, High.

### Example 3 · R-13: how evidence changed the score
**Initial views:** the analyst scored R-13 as L4 × I3 = 12 (High) because service-user names are written to CloudWatch logs today and assumed to expose care identifiers; the CTO (David Lin) disputed this as "Low at most" on the claim that "nobody reads CloudWatch."
**What the evidence showed:** Leo Park confirmed on 3 Dec that engineers check CloudWatch logs "most days" during bug hunts (typically seeing a few dozen lines with names), disproving the claim that nobody reads them, but also confirmed that log lines contain only a name and visit time (no medication, care notes, or health details) and are accessible only to 9 MFA-protected engineering and security staff.
**Re-score:** Likelihood stays at **4** ("Known weakness, active threat, or a near miss here") because engineers read the logs most days and see plaintext names. Impact drops from 3 to **2** ("Under 100 non-sensitive records" / "Internal only") because no health data is logged and access is limited to 9 authorised internal staff.
**Score:** 4 × 2 = 8, Medium (agreed by CTO on 5 Dec).