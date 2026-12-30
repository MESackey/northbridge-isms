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
| 2026-12-30 08:54 | Coordinator on a short break; no actions pending in the next few minutes (stopwatch paused at 1:14). | Junior GRC Analyst |
| 2026-12-30 10:05 | **Tom Adeyemi** reported exported 30-day window counts: **12 agencies affected**, ~71,400 messages, ~6,900 distinct service users; medication template ~9,800 messages to ~1,090 service users across 3 agencies (Brightwell Care 520, Harbourside Home Care 380, Meadowview Care 190); Eastmere-funded service users ~1,310 of 6,900 (including 240 in medication template). Per-agency files can be produced within the hour. | Tom Adeyemi |
| 2026-12-30 10:05 | **Local journalist** sent a LinkedIn message to Northbridge asking for comment on `"scam texts to elderly people in Eastmere"`. | Local journalist (LinkedIn) |
| 2026-12-30 10:05 | **Amara Mensah (CEO)** asked: `"What do I say?"` | Amara Mensah |
| 2026-12-30 10:08 | Drafted holding statement (`notifications/holding-statement.md`, 70 words) for Amara Mensah's approval (Decision #5). | Junior GRC Analyst → Amara Mensah |
| 2026-12-30 10:08 | Updated `notifications/agency-notice.md` with 30-day figures, removed internal names/filenames, updated key-rotation wording, and **sent to Priya Raman for sign-off**. | Junior GRC Analyst → Priya Raman |
| 2026-12-30 10:21 | Approved holding statement wording finalised (`notifications/holding-statement.md`, 78 words) and formal agency notice committed (`by 10:21, per commit`). | Junior GRC Analyst |
| 2026-12-30 10:22 | **Priya Raman** approved `notifications/agency-notice.md` and instructed Marcus Hale to send it immediately to all 12 agencies without holding for Tom's per-agency files (to follow within the hour). | Priya Raman |
| 2026-12-30 10:22 | **Amara Mensah (CEO)** approved `notifications/holding-statement.md` with two edits (`Media enquiries: please contact us through the Northbridge website.` and clarified Northbridge wording); Amara will send it to the journalist herself. | Amara Mensah |
| 2026-12-30 10:22 | **Leo Park** reported SignalPost API key rotation takes 10 minutes but stops reminders for ~1 hour while servers pick up the new key: morning batch until 12:00 (~1,800 reminders); quietest hour **14:00–15:00 (~120 reminders)**; evening batch 21:00–22:00 (~2,300 reminders). | Leo Park |
| 2026-12-30 11:02 | **Tom Adeyemi** sent per-agency 30-day export breakdown files for all 12 agencies to Marcus Hale (Marcus forwarding to agencies). | Tom Adeyemi |
| 2026-12-30 11:14 | Formal notice sent by Marcus Hale to all 12 agencies (Priya's sign-off 10:22) and draft `notifications/eastmere-notice.md` completed (`by 11:14, per commit`). | Marcus Hale / Junior GRC Analyst |
| 2026-12-30 11:15 | **Tom Adeyemi** confirmed per-agency files were sent to Marcus at 11:02. | Tom Adeyemi |
| 2026-12-30 11:15 | **Priya Raman** approved `notifications/eastmere-notice.md` subject to four edits; instructed to send before 12:00 and log the send time. | Priya Raman |
| 2026-12-30 11:45 | **Eastmere County Council notice sent** by Priya Raman / Junior GRC Analyst (all four edits applied; ahead of 12:00 target). | Priya Raman / Junior GRC Analyst |
| 2026-12-30 11:45 | **Live response window closed; open actions handed over (see below).** | Junior GRC Analyst |

## Open actions
| Action | Owner | Due |
| --- | --- | --- |
| Produce per-agency 30-day export breakdown files for all 12 affected agencies | Tom Adeyemi | **Done (11:02)** |
| Replace the medication template (`"Time for your 8pm insulin"`) with generic visit-reminder text **before** the 14:00 key rotation | Tom Adeyemi (with Leo Park) | Wed 30 Dec 2026 13:30 |
| Confirm the medication template change (13:30) and SignalPost API key rotation (14:00–15:00) actually happened | Leo Park | Wed 30 Dec 2026 (this afternoon) |
| SignalPost to confirm the compromised support engineer account is shut down / eradicated | SignalPost Security | Urgent — Wed 30 Dec 2026 / Thu 31 Dec 2026 |
| Implement monitoring of the `support@` inbox (or create a dedicated, monitored address for supplier security notices) | Kwame Boateng | Wed 6 Jan 2027 (proposed) |
| Send approved holding statement (`notifications/holding-statement.md`) to local journalist | Amara Mensah (CEO) | Wed 30 Dec 2026 |
| Send next scheduled update to Eastmere County Council | Priya Raman | Mon 4 Jan 2027 (or sooner if anything changes) |
| Try Grace Whitfield's mobile once (do not wait for reply) | Junior GRC Analyst / Priya Raman | Done / no reply expected until 4 Jan |