# Notice to agencies · INC-2026-001 · Draft for Priya Raman's sign-off
To: <agency> · From: Northbridge Health Ltd (processor) · Date: Wed 30 Dec 2026

**What happened:** Between 21 and 26 December 2026, an attacker used a compromised support engineer account at our SMS sub-processor, **SignalPost** (used to send care visit reminders), to access parts of their messaging platform. On 30 December 2026 at 08:39 GMT, SignalPost confirmed that Northbridge's account was accessed and that contact lists and **30 days of message logs** were exported.

**When we found out:** SignalPost's breach notification email arrived on **Sun 27 Dec 2026 at 16:10 GMT** in an unmonitored `support@` inbox over the holiday break. A member of our team read it on **Tue 29 Dec 2026 at 19:00 GMT**, and we escalated and confirmed the account impact this morning (**Wed 30 Dec 2026 at 08:39 GMT**).

**What data:** Contact lists and 30 days of visit-reminder SMS logs containing **first name, mobile number, agency name, and visit time**. Where a medication reminder template (`"Time for your 8pm insulin"`) was used, affected messages also reveal **health/medication information (Special Category Data under UK GDPR Article 9)**. Your agency's exact counts (messages, distinct service users, and medication-template messages/service users in the exported 30-day window): *to follow from Tom Adeyemi by Wed 30 Dec 2026 09:30*.

**Likely consequences:** Because names, mobile numbers, agency names, and visit times were exported, targeted phishing or scam texts impersonating care agencies are **likely**. One family member of a Brightwell Care service user has already received a scam text requesting £45 to rebook a cancelled visit. Where medication templates were exported, there is also a **likely** privacy impact involving sensitive health information.

**What we've done:**
- Declared incident **INC-2026-001**, escalated internally, and sent an immediate scam-text warning heads-up (`agency-heads-up.md`) for all agencies to share with families.
- Confirmed the compromise vector was a vendor-side SignalPost support account rather than our API key (so rotating our API key immediately would not address the root cause and could disrupt live reminders); held API key rotation pending SignalPost eradication confirmation.
- Instructed our team to replace the medication reminder template today (before tonight's 8pm reminders) with generic wording that removes health/medication details.

**What you should do:**
- Share the family scam-text warning immediately (never pay by text, do not click links, call the agency on your known number, forward scam texts to **7726**, and contact your bank immediately if anyone has paid).
- As the **data controller**, assess your own **UK GDPR Article 33** reporting obligations: you have **72 hours** from becoming aware of this breach to decide whether to notify the **Information Commissioner's Office (ICO)** (and, where appropriate, affected individuals under Article 34). We will send your agency-specific 30-day counts as soon as Tom Adeyemi provides them.

**Contact:** **Priya Raman**, Head of Security and Compliance (acting Incident Lead / notification sign-off) — *contact email/phone to be inserted before sending*.