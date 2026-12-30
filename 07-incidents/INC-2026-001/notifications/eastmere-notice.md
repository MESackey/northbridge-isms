# Notice to Eastmere County Council · INC-2026-001 · Approved by Priya Raman (subject to edits below)
To: Eastmere County Council · From: Northbridge Health Ltd · Date: Wed 30 Dec 2026

**What happened:** Between 21 and 26 December 2026, an attacker used a compromised support engineer account at our SMS sub-processor, **SignalPost** (used to send care visit reminders), to access parts of their messaging platform. On 30 December 2026 at 08:39 GMT, SignalPost confirmed that Northbridge's account was accessed and that contact lists and **30 days of message logs** were exported.

**When we found out:** SignalPost's breach notification email first arrived on **Sun 27 Dec 2026 at 16:10 GMT** in an unmonitored `support@` inbox over the holiday break. A member of our team read it on **Tue 29 Dec 2026 at 19:00 GMT**, and we confirmed our account was affected this morning (**Wed 30 Dec 2026 at 08:39 GMT**). We recognise the email reached our company inbox on 27 December, and we're sorry it was not seen sooner. We are putting monitoring in place for that inbox.

**What data:** Across the exported 30-day window, approximately **1,310 Eastmere-funded service users** are affected (out of ~6,900 distinct service users across 12 agencies). Message logs contain **first name, mobile number, agency name, and visit time**. Of the **1,310** Eastmere-funded service users, approximately **240** received a medication reminder template (`"Time for your 8pm insulin"`), which also reveals **health/medication information (Special Category Data under UK GDPR Article 9)**.

**Likely consequences:** Targeted phishing or scam texts impersonating care agencies are **likely**. One family member of a Brightwell Care service user has already received a scam text requesting £45 to rebook a cancelled visit. Where medication templates were exported, there is also a **likely** privacy impact involving sensitive health information.

**Media enquiry:** A local journalist has asked us about scam texts in Eastmere. Our CEO is responding with safety advice only, and no details of this incident.

**What we've done:**
- Declared incident **INC-2026-001**, issued a family scam-text warning through all 12 affected agencies, and sent formal breach notices to those agencies today (per-agency breakdowns sent at 11:02 GMT).
- Scheduled removal of medication/health wording from reminder templates by **13:30 today** and precautionary rotation of our SignalPost API key during today's quietest window (**14:00–15:00 GMT**, pausing ~120 reminders rather than ~1,800 this morning or ~2,300 tonight).
- Prepared a factual public holding statement with scam-text safety advice (never pay by text, do not click links, call the agency on the known number, forward to **7726**).

**What you should do:**
- Note the affected Eastmere-funded figures (~1,310 total; ~240 medication template) and coordinate with your commissioned agencies as needed regarding their controller notifications to the ICO and affected families.
- Advise anyone receiving suspicious texts not to click links, to call their agency on a known number, to forward scam texts free to **7726**, and to contact their bank immediately if money was sent.

**Next update:** by Mon 4 Jan 2027, or sooner if anything changes.

**Contact:** **Priya Raman**, Head of Security and Compliance, Northbridge Health Ltd *(Priya to insert preferred email address before sending)*.