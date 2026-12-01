# DFS Case B: analysis findings for the interim memo

Team 9 working notes. Data: Case B export (Archive.zip, 43 tables). Applications run Jan 1 2025 to Sep 29 2026, and fraud and queue events are ingested through Sep 30 2026. Every rate below is labeled **Observed**, **Mature**, **Assumption** or **Inference**. "Adjusted" means maturity-adjusted (method in section 9).

## 1. Headline

The fraud problem is concentrated, and the current review process is pointed at the wrong applicants.

- About 9% of campaign applications carry one of two simple flags. Either the application is the **6th or later use of the same referral code**, or the **device was used with 4 or more different emails in 8 weeks**. That 9% has an adjusted fraud rate of **51%** and holds about **54% of expected campaign fraud**. Today 83% of those flagged applications score below 0.50, so the model auto-approves them. (Observed + Inference)
- **58% of today's reviews (about 130 a day)** are identity-verification checks triggered by a thin credit file. Thin-file applicants are no riskier: adjusted fraud is 8.4% with a thin file and 8.4% without. That review path catches about 21% of the fraud it sees, against 83% in score-based manual review. It loses 22% of applicants to abandonment, and it generates 0.33 calls per application, against 0.12 for manual review. (Observed)
- Reviewer capacity is not the binding constraint in this data. Arrivals average about 230 a day against about 1,300 scheduled case capacity (roughly 90 FTE). The 24-hour completion rate sat at about 77% before and during the campaign. The delays come from the evidence-request loop with applicants, not from reviewer headcount. (Observed)

## 2. Volume and mix (Observed)

| Month | All apps | NMB campaign apps | Apps with a referral code |
| --- | --- | --- | --- |
| Jun 2026 | 7,616 | 0 | 149 |
| Jul 2026 | 35,583 | 27,246 | 3,958 |
| Aug 2026 | 37,544 | 29,838 | 5,094 |
| Sep 2026 | 35,119 | 28,064 | 5,172 |

- Campaign total, Jul 1 to Sep 29: **85,148 applications**. This matches the ~85K that Erin and others quoted in interviews.
- Double Referral ($100 referrer reward) ran **Sep 8 to Sep 21**. The reward went back to $50 on Sep 22 (offer_versions NMB_REFERRAL_V2 and V3). It has already ended.
- The three new creators (CR029 to CR031) started Sep 7, on flat fees of $20K to $22.5K plus $130 to $180 CPA bounties.
- Pre-campaign, non-campaign volume was about 7,600 applications a month. It stayed at about 7,100 to 8,300 during the campaign.

## 3. Fraud rates and maturity

Maturity curve (Mature, 2025 H1 cohorts): 53% of eventual confirmations arrive by day 30, 83% by day 60, 95% by day 90 and 99% by day 150. Synthetic ID is the slowest: 32% by day 30 and 69% by day 60. Stolen ID is the fastest: 68% by day 30.

Confirmed fraud per application:

| Cohort | Age at Sep 30 | Observed | Adjusted (central) | Label |
| --- | --- | --- | --- | --- |
| Non-campaign, Jan to Jun 2026 | 107 to 257 days | 3.4% to 5.7% | same | Mature |
| Campaign, Jul 2026 | ~76 days | 6.1% | 6.8% | Mostly mature |
| Campaign, Aug 2026 | ~45 days | 6.6% | 9.4% | Adjusted |
| Campaign, Sep 2026 | ~15 days | 1.9% | 7.1% | Highly uncertain |

- Range for August campaign fraud: **6.6% (observed floor) to 9.4% (central) to about 12% (high, if the campaign matures 30% slower than history)**. Case A's 12% sits at the top of that range. (Assumption for the high case)
- Mix of confirmed campaign fraud (Jul to Aug): bonus abuse 52%, synthetic 21%, stolen ID 19%, first-party 9% (Observed). The bonus-abuse rate per application is about 4 times the pre-campaign level (0.7% before, 2.5% to 3.1% during).
- 27,650 investigations are still "opened" across all cohorts. Many stay open even in cohorts 8 months old, so an open investigation is not a good predictor of an eventual confirmation. We use the maturity curve instead.

## 4. Where the fraud is (campaign apps at least 14 days old, adjusted)

| Segment | Apps | Adjusted fraud | Note |
| --- | --- | --- | --- |
| Non-referral campaign traffic | 60,681 | 5.1% | Close to the 4 to 5% baseline |
| Standard referral (Jul to Sep) | 10,208 | 24.9% | Observed 18.4% |
| Double Referral window | 1,618 | 28% | Very immature (~18 days old) |
| Creator traffic, no referral code | 2,847 | 4.5% | Fine |
| Creator referral codes during Double Referral | 519 | ~41% | Small and immature, so an Inference |
| Referral code, 1st to 3rd use | 5,759 | 7.6% | |
| Referral code, 4th to 5th use | 1,335 | 15.8% | |
| Referral code, 6th to 10th use | 1,151 | 31.5% | |
| Referral code, 11th or later use | 3,581 | 55.7% | 152 codes account for 5,886 apps |
| Device with 4+ emails in 8 weeks | 4,481 | 57% | |
| Branch channel | 12,612 | 3.0% | Supports James's view. App channel is 11.2% |
| Thin file vs not | 26,566 vs 45,941 | 8.4% vs 8.4% | Thin file is not a risk signal |

Creative theme makes little difference: bonus, speed, mobile and trust all sit between 5.0% and 5.5% fraud and 3.2% to 3.5% abandonment.

## 5. Model score (July campaign, Observed)

Confirmed fraud rises only gently with score: 3.8% at scores below 0.05, 7 to 9% at 0.20 to 0.40, and 12 to 17% at 0.45 to 0.85. Apps scoring 0.85 or higher are declined, so they have no labels. Most fraud sits in the low-score bands because that is where most of the volume is. The score alone cannot separate it, which matches Martin's point that the model wasn't built for bonus abuse or synthetic ID.

## 6. Review paths, capacity and customer effects (Jul to Sep, Observed)

| Path | Apps per day | Declined | Abandoned | Fraud caught | Calls per app | Complaints per 1,000 |
| --- | --- | --- | --- | --- | --- | --- |
| Identity verification (thin-file trigger) | ~130 | 0.3% | 22% | ~21% | 0.33 | 21 |
| Manual review (score 0.52 to 0.84) | ~100 | 27% | 11% | ~83% | 0.12 | 8 |
| Auto-approve | ~900 | n/a | n/a | n/a | 0.00 | 0.1 |

- Abandonment rises with wait time. For identity verification it is 5% under 4 hours, 19% at 4 to 24 hours and 36% at 1 to 3 days. For manual review it is 2%, 11% and 20%.
- Abandoners are mostly legitimate: 4 to 6% of identity-verification abandoners are confirmed fraud.
- Verification-related calls (identity verification, document request, review delay) went from 553 in June to 1,659 to 1,889 a month, about 3.2 times. That matches the case narrative. Calls per application actually fell, because volume grew 4.6 times.
- Queue: about 230 arrivals a day against about 1,300 scheduled capacity a day. A few holiday days had less capacity than arrivals (for example, Labor Day weekend, Sep 5 to 7). Average decision time is about 19 hours, and the 24-hour completion rate stayed at about 77%.
- **Capacity assumption for the memo: 400 reviews a day**, the low end of Amir's 400 to 500. That is deliberately below scheduled capacity, to leave room for investigations and peaks. (Assumption)

## 7. Policy scenarios (all applications, Jul 1 to Aug 31 base, scaled to 30 days)

Assumptions: $1,200 loss per fraud on an approved application (Case A planning figure), $48 per review (finance parameter), $50 per legitimate applicant lost (24-month account value of about $300 times a funded rate of about 18%, less onboarding costs). Review catch rates are 83% for manual review and 21% for identity verification, both observed.

| Scenario | Reviews per day | Fraud approved (30 days) | Good applicants sent to review | Good applicants lost | Total cost (30 days) |
| --- | --- | --- | --- | --- | --- |
| Current (POL008 plus thin-file verification) | 224 | 2,158 | 5,937 | 1,048 | $2.96M |
| Drop thin-file verification only | 93 | 2,222 | 2,327 | 247 | $2.81M |
| **Recommended** | **188** | **1,248** | **3,980** | **422** | **$1.79M** |
| Recommended, keeping thin-file verification | 306 | 1,219 | 7,412 | 1,184 | $1.96M |
| Stricter (review from 0.30, keep verification) | 365 | 1,106 | 9,041 | 1,327 | $1.92M |
| Recommended plus auto-decline the worst flags | 160 | 1,162 | 3,649 | 718 | $1.66M |

The recommended policy has three bands:

- **Decline:** score 0.84 or higher (unchanged).
- **Manual review:** score 0.45 to 0.84, **or** a rule flag (6th or later use of a referral code, or a device with 4+ emails in 8 weeks).
- **Approve:** everything else, with no thin-file verification step.

How robust the recommendation is (cost per 30 days, current vs recommended):

| Sensitivity | Current | Recommended |
| --- | --- | --- |
| Observed labels only | $2.39M | $1.47M |
| Fraud 30% higher than central | $3.74M | $2.24M |
| Loss counted only on funded accounts ($240 per fraud) | $0.89M | $0.59M |
| Review catch only 50% | $3.15M | $2.44M |

The recommended policy wins in every case. Auto-declining the worst flags (11th+ code use plus shared device) saves a little more, but declines about 330 legitimate applicants a month. We keep it as an escalation option.

## 8. Campaign economics (Jul 1 to Sep 15 apps; Observed costs plus Assumptions)

Cost per good funded account includes media, a $200 bonus at a 90% qualification rate, referral rewards, $15.75 KYC and ID checks per application, $48 per review, $35 onboarding and expected fraud. It is shown under two loss conventions: all approved applications, and funded accounts only.

| Segment | Approved fraud | Paid-media cost per funded account | All-in cost per good funded account |
| --- | --- | --- | --- |
| Paid, no referral | 4.3% | $100 | $513 to $726 |
| Creator, no referral | 3.8% | ~$233 | $634 to $815 |
| Standard referral | 24.5% | n/a | $845 to $2,512 |
| Double Referral | 28.8% | n/a | $1,143 to $3,320 |

- Paid-media cost per funded account comes out at about $100. Case A's $165 used a different denominator.
- A good account is worth about $300 in margin over 24 months (finance parameters plus observed balances, interchange and fees). So the referral segments destroy value under either loss convention. (Inference)
- **Incrementality:** the experiment and triage-pilot tables are empty, so DFS has no holdout. Non-campaign volume held at about 7,100 to 8,300 a month, which suggests most campaign applications are new demand. But attribution can't show how many people would have opened anyway, especially through paid search. (Inference)

## 9. Methods

- Fraud label = the latest investigation status as of Sep 30. "Confirmed" counts as fraud. A record with no label is not treated as legitimate.
- Maturity adjustment uses chain-ladder completion factors by fraud type, from the lag between application and confirmation in Jan to Jun 2025 cohorts. Each confirmation is weighted by 1/F(type, age), with F floored at 0.10. Applications under 14 days old are excluded from segment rates.
- Rule flags use only information available at application time: the running count of a code's uses since Jul 1, and device_distinct_emails_8w from application_decision_features.
- Scripts are in [analysis/case-b/scripts](/mnt/project-files/analysis/case-b/scripts).

## 10. Caveats

- Applications scoring 0.84 or higher are declined and never labeled, so the decline band can't be evaluated.
- The dataset has no investigation financials, so the $1,200 loss is the Case A planning figure.
- Fraud is confirmed on many approved applications that never funded. That is why we show the funded-only loss sensitivity.
- September and Double Referral cohorts are under 30 days old. Treat their rates as directional.
