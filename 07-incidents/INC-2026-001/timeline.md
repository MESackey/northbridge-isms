# INC-2026-001 · Timeline
All times UK (GMT). Facts only: what happened, when, and the source.
| Date and time | Event or action | Source / who |
| --- | --- | --- |
| 2026-12-21 to 2026-12-26 | Attacker used a compromised SignalPost support engineer account to access parts of SignalPost's messaging platform; customer contact lists and message logs were accessed for some customers. | SignalPost Security email |
| 2026-12-27 16:10 | SignalPost Security sent breach notification email to `support@` inbox recommending precautionary API key rotation. | SignalPost Security email (`support@` inbox) |
| 2026-12-29 19:00 | Kwame Boateng found the SignalPost Security email in `support@` while checking over the break and forwarded it (`Is this something?`). | Kwame Boateng |
| 2026-12-30 07:40 | Forwarded email opened by Junior GRC Analyst (late start: ~12h 40m after ticket opened; recorded honestly for lessons learned). | Junior GRC Analyst |
| 2026-12-30 07:42 | Declared suspected incident **INC-2026-001** (possible personal data breach at sub-processor SignalPost, SMS visit-reminder provider). | Junior GRC Analyst |
| 2026-12-30 07:45 | Notified Incident Lead (**Priya Raman**) per IR Plan v0.3. | Junior GRC Analyst → Priya Raman |
| 2026-12-30 07:48 | Sent first two detection/analysis questions: (1) Asked **SignalPost Security** whether Northbridge's account was affected; (2) Asked **Leo Park** what data Northbridge stores/sends in SignalPost and prematurely requested precautionary API key rotation (subsequently held and logged as Decision #2). | Junior GRC Analyst → SignalPost / Leo Park |
| 2026-12-30 08:16 | **Tom Adeyemi** reported: SignalPost API key has only ever been used from Northbridge's own servers; account holds ~210,000 messages from the last 90 days (first name, mobile number, agency name, visit time); one agency built a medication template (`"Time for your 8pm insulin"`) used for ~1,140 service users across 3 agencies. | Tom Adeyemi |
| 2026-12-30 08:16 | **Leo Park** reported he is holding off on rotating the SignalPost API key until a formal decision is made, noting there is a trade-off. | Leo Park |
| 2026-12-30 08:16 | **Priya Raman** (on train, patchy signal) instructed Junior GRC Analyst to coordinate, make routine calls, phone her for anything needing Incident Lead sign-off, and log everything. | Priya Raman |
| 2026-12-30 08:21 | **Severity re-assessed: P1 / Critical (potential Special Category health data breach at scale).** Messages containing `"Time for your 8pm insulin"` alongside a first name and mobile number reveal medical/health conditions (**Special Category Data** under UK GDPR Article 9 / Restricted data) for **~1,140 service users across 3 agencies**, within a total exposed message log of **~210,000 messages** (90 days). | Junior GRC Analyst |
| 2026-12-30 08:23 | **Marcus Hale** reported a call from Brightwell Care's manager: a family member received a scam text reading `"Brightwell Care: your mum's visit is cancelled, pay £45 to rebook"` with a link, and Brightwell asked whether it came from Northbridge. | Marcus Hale (via Brightwell Care manager) |
| 2026-12-30 08:25 | **Assessment:** likely misuse of SignalPost data (scam text to a Brightwell family naming the right agency). Harm is occurring, not just possible. | Junior GRC Analyst |
| 2026-12-30 08:39 | **SignalPost Security** confirmed Northbridge's account was accessed during the 21–26 Dec incident; contact lists and **30 days of message logs** were exported. | SignalPost Security |
| 2026-12-30 08:39 | **Grace Whitfield** out-of-office received: on leave until **Mon 4 Jan 2027**. | Grace Whitfield (auto-reply) |
| 2026-12-30 08:39 | **Marcus Hale** confirmed some affected service users are funded by **Eastmere County Council** (activating Eastmere's 24-hour notification requirement, deadline **Wed 30 Dec 2026 19:00** from Tue 29 Dec 19:00 awareness). | Marcus Hale |
| 2026-12-30 08:39 | **Priya Raman** (phone call, logged by Junior GRC Analyst): with Grace on leave, Priya will sign off notifications herself; instructed to try Grace's mobile once without waiting for her, and to send Priya the agency notice first, then the Eastmere notice. | Priya Raman (phone call) |
| 2026-12-30 08:41 | Requested **30-day exported window counts** from **Tom Adeyemi** (messages, distinct service users, and medication-template messages/service users, broken down per agency) to replace the 90-day / 210,000-message estimate. | Junior GRC Analyst → Tom Adeyemi |

## Open actions
| Action | Owner | Due |
| --- | --- | --- |
| Count messages, distinct service users, and medication-template messages and service users in the exported **30-day window**, per agency | Tom Adeyemi | Wed 30 Dec 2026 09:30 |
| Replace the medication template (`"Time for your 8pm insulin"`) with generic visit-reminder text (no health/medication details) | Tom Adeyemi (with Leo Park) | Wed 30 Dec 2026 before 19:00 (prior to 8pm reminders) |
| Try Grace Whitfield's mobile once (do not wait for reply) | Junior GRC Analyst / Priya Raman | Wed 30 Dec 2026 09:00 |
| Send the agency heads-up (`notifications/agency-heads-up.md`) to **all** agencies using SignalPost visit reminders | Marcus Hale | Wed 30 Dec 2026 09:00 |
| Reply to Brightwell Care's manager confirming the text is not from Northbridge, sharing the family warning wording, and noting a formal update will follow | Marcus Hale | Wed 30 Dec 2026 09:00 |
| Sign off formal agency notice (`notifications/agency-notice.md`), then Eastmere notice (`24h` clock expires `19:00` today) | Priya Raman (acting for Grace Whitfield) | Wed 30 Dec 2026 (well before 19:00) |
| Hold API key rotation while visit reminders run; prepare to rotate once SignalPost confirms support-account compromise is eradicated | Leo Park | Wed 30 Dec 2026 |