# Team 9 HW3 hypotheses vs Case B evidence

Data: NMB campaign applications Jul 1 to Aug 31 2026 (n = 57,084), maturity-adjusted confirmed fraud (base 8.1%). "Lift" = segment adjusted fraud rate divided by the base. The drain test uses the 7,783 campaign accounts that were paid the $200 new-account bonus (base 5.6%). Small or immature segments are marked. Method notes are in [case-b-findings.md](/mnt/project-files/analysis/case-b/case-b-findings.md), section 9.

## Scorecard

| # | Hypothesis (owner) | Verdict | Case B evidence |
| --- | --- | --- | --- |
| 1 | Heavily reused referral codes signal reward farming (Emily H1, Ishaan H3, Celina H4) | **Stands, strongest** | 6th+ use of a code: 49% fraud, 6.0x. Apps with no code 0.63x. Becomes rule flag 1 in the memo |
| 2 | A device or DOB tied to many emails signals a ring (Nathan H3, Ishaan H2, Celina H1) | **Stands, strongest** | Device with 4+ emails in 8 weeks: 56%, 6.9x. DOB with 7+ emails: 2.2x. Becomes rule flag 2 |
| 3 | Bonus collected then balance drained (Emily H2) | **Stands, post-open only** | Bonus accounts that withdraw 80%+ of funds within 7 days of payout: 54% fraud, 9.8x (n = 294). 50 to 80%: 31%, 5.6x. Together about half of bonus-account fraud. Not visible at application, so it supports a bonus-hold control, not a band |
| 4 | Emulated or abnormal devices (Ishaan H1) | **Partly stands** | Emulator 2.9x (n = 621). But brand-new devices are *less* risky (0.62x) and devices known 30+ days are riskier (7.3x, the shared-device ring again). Velocity spike could not be tested: every row falls in one bucket |
| 5 | Contact details that don't hold together (Nathan H1, Celina H2) | **Partly stands** | 2 invalid phones 2.0x, email domain with no valid MX record 2.0x, name-email similarity under 0.2: 1.7x. Short bank history, short address history and new email domains show no signal (0.8 to 1.0x) |
| 6 | Very fast or bursty applications (Nathan H2) | **Partly stands** | Sessions under 2 minutes 1.9x. Velocity spike untestable (see 4). Modest on its own |
| 7 | Referral and paid/affiliate paths are riskier (Nathan H4) | **Split** | Referral path 3.0x. Paid search, social, display and affiliate without a code are all about 0.6x, i.e. safer than average |
| 8 | Referrer and applicant share details, self-referral (Celina H4) | **Not supported as stated** | No referral app matched its referrer's customer, device or address. The abuse is many new identities on one code, not one person on both sides |
| 9 | Thin file / little footprint signals synthetic ID (Celina H1) | **Rejected** | Thin file 1.01x. This is the key finding: it is what triggers 58% of today's reviews |
| 10 | Foreign request or non-US IP signals stolen ID (Celina H2) | **Rejected** | 0.92x and 1.13x |
| 11 | Home zip doesn't match branch (Emily H3) | **Rejected** | Branch apps are low risk overall (3.0% fraud), and almost all branch apps "mismatch" (only 13 match), so the feature can't separate anything. Mismatch 0.35x |
| 12 | Requested limit high vs income signals first-party fraud (Celina H3) | **Rejected** | No signal across limit-to-salary bands. First-party is only 9% of campaign fraud |
| 13 | Quick reuse of a newly created code (code age) | **Reversed** | Codes under 1 day old 0.99x; codes over 7 days old 3.6x. Long-lived codes accumulate the abuse |
| 14 | New referrers (tenure under 90 days) are riskier | **Not supported** | 3.2x vs 3.0x for older referrers (n = 98 new) |

## What this means for the memo

- The two hypotheses that held up best (code reuse and device/DOB email linkage) are the two rule flags in the recommended review band. Together they flag about 9% of campaign apps holding about 54% of expected fraud.
- The hypothesis behind today's main review trigger (thin file = synthetic) is the clearest rejection, which is the evidence for dropping the thin-file identity check.
- Emily's drain hypothesis holds but only after the account opens. It argues for holding the bonus payout until a short no-drain period passes, and for adding "share drained within 7 days of payout" to the dashboard.
- Several location and history hypotheses (zip vs branch, foreign IP, bank and address tenure, limit vs income) should be dropped from the Case C feature list, freeing effort for linkage and post-open features.
- Partial signals (emulator, invalid phones, MX-invalid email, low name-email similarity, sub-2-minute sessions) are worth keeping as model features but are too weak to drive routing on their own.
