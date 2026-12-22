# Phishing simulation results · December 2026
Prepared by: Junior GRC Analyst · For: Priya Raman · Simulation run by: Tom Adeyemi · Lure: "Updated holiday rota" · Staff: 92
Frameworks: ISO 27001 A.6.3 (awareness, education and training) · NIST CSF 2.0 PR.AT-01

The December "Updated holiday rota" lure achieved a 6.5% credential-entry rate (6 of 92 staff), alongside an 18.5% click rate and a 9.8% report rate.

## Headline rates
| Measure | Count | Rate (of 92) |
| --- | --- | --- |
| Opened | 41 | 44.6% |
| Clicked the link | 17 | 18.5% |
| Entered credentials | 6 | 6.5% |
| Reported it | 9 | 9.8% |
| Entered credentials, of those who clicked | 6 of 17 | 35.3% |
| Median time to first report | 47 minutes | |

## Results by team (credential entries)
Teams under 10 people are grouped, so that no individual can be identified.
| Team | Staff | Entered credentials | Rate |
| --- | --- | --- | --- |
| Customer Success | 18 | 3 | 16.7% |
| Southampton Support | 11 | 2 | 18.2% |
| Other teams (under 10 people each) | 33 | 1 | 3.0% |
| All other teams (10 or more people) | 30 | 0 | 0.0% |

## What this means
- **Credential rate matters most:** In a real campaign, 6.5% credential entry (35.3% of those who clicked) represents accounts an attacker could attempt to use; the simulation logs that a password was typed, not the password itself.
- **Clicks outpaced reports:** More staff clicked the link (17) than reported it (9), meaning our early-warning signal is still weaker than lure engagement.
- **47-minute detection window:** A 47-minute median time to first report gives an attacker a substantial window before defenders are alerted.
- **MFA is a safety net, not a reason to relax:** Enforced MFA across Microsoft 365 accounts would help block a typed password alone in a real attack, but defence-in-depth still requires reducing clicks and increasing reporting.

## Q1 2027 actions
1. Run short, blame-free refresher sessions for Customer Success and Southampton Support (Tom, by 14 Feb 2027 (proposed)).
2. Deploy a one-click "Report phishing" button in Outlook with an immediate thank-you message to reporters (Kwame, by 28 Feb 2027 (proposed)).
3. Send a concise monthly phishing-awareness tip covering rota/credential lures and reporting steps (Tom, by 31 Jan 2027 (proposed)).

## Targets for the next simulation (week of Mon 15 Mar 2027)
- **Credential rate:** ≤ 3.3% by week of 15 Mar 2027
- **Click rate:** ≤ 9.3% by week of 15 Mar 2027
- **Report rate:** ≥ 20.0% by week of 15 Mar 2027
- **Median time to first report:** ≤ 25 minutes by week of 15 Mar 2027

Targets were set by roughly halving the current credential and click rates, more than doubling reporting, and cutting time to first report nearly in half.