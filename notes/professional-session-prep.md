# DFS Analytics Challenge: prep for the professional session

Team 9 working notes, Nov 6 2026. Built from our Case B analysis ([case-b-findings.md](/mnt/project-files/analysis/case-b/case-b-findings.md)), the [hypothesis scorecard](/mnt/project-files/analysis/case-b/hypothesis-scorecard.md), and the [Case B vs scope notes](/mnt/project-files/notes/case-b-vs-team9-scope.md). Not a presentation; this is what to have in your head and on the laptop.

## 1. What we think is happening

1. **The fraud is concentrated, and the current review process is pointed at the wrong people.** Two simple flags (6th or later use of the same referral code, or a device used with 4+ emails in 8 weeks) cover about 9% of campaign applications but about 54% of expected campaign fraud, at roughly 51% adjusted fraud. Most of those applications score below 0.50, so the model auto-approves them.
2. **The thin-file identity check is creating friction without catching fraud.** It drives 58% of reviews (about 130 a day), yet thin-file applicants have the same fraud rate as everyone else (8.4% vs 8.4%). That path loses 22% of applicants to abandonment, catches about 21% of the fraud it sees (vs 83% for score-based review), and generates almost 3x the calls per application.
3. **This is mostly bonus and referral abuse, not classic identity theft.** Bonus abuse is about half of confirmed campaign fraud, roughly 4x its pre-campaign rate. Standard referral traffic runs about 25% fraud, Double Referral about 28%, while non-referral campaign traffic sits near the 4 to 5% baseline. Branch traffic is low risk (3%).
4. **The "queue overflow" is a latency and evidence-loop problem more than a headcount problem.** Arrivals are about 230 a day against scheduled capacity near 1,300. The 24-hour completion rate held around 77% before and during the campaign. Delays come from waiting on applicant documents, and abandonment climbs steeply with wait time (5% under 4 hours, 36% at 1 to 3 days for ID verification).
5. **Referral segments look cheap on CPA but destroy value once fraud, rewards and review cost are included.** All-in cost per good funded account is about $500 to $700 for paid non-referral traffic vs $850 to $3,300 for referral traffic, against roughly $300 of account value over 24 months.

Our working recommendation: decline at 0.84+ (unchanged), review at 0.45 to 0.84 **or** either rule flag, approve everything else, and drop the thin-file check. That cuts modeled 30-day cost from about $2.96M to $1.79M with fewer reviews (about 188 a day vs 224), and it wins in every sensitivity we ran.

## 2. Assumptions we are making

- **Loss per fraud = $1,200** (the Case A planning figure). The data has no investigation financials. If loss only lands on funded accounts (about $240 per fraud), totals shrink a lot, although the ranking holds.
- **Cost of losing a legitimate applicant = $50** (about $300 24-month value times an ~18% funded rate, less onboarding).
- **Review capacity = 400 a day**, the low end of Amir's 400 to 500, deliberately below scheduled capacity to leave room for investigations and peaks.
- **Fraud labels mature like 2025 H1 cohorts did.** We use a chain-ladder maturity curve (53% of confirmations by day 30, 83% by day 60). Recent cohorts are scaled up on that basis, and we show a "30% slower" high case.
- **An open investigation is not a fraud signal.** 27,650 investigations stay "opened", even in 8-month-old cohorts, so we do not count them either way.
- **Review catch rates stay at observed levels** (83% manual, 21% ID verification) when routing changes.
- **Most campaign volume is new demand**, because non-campaign volume held steady. There is no holdout, so this is an inference.

## 3. What we are still unsure about

- **How big the loss really is.** Bonus abuse might cost the $200 bonus plus referral reward, not $1,200. That choice drives the dollar headline more than anything else.
- **September and Double Referral cohorts.** They are under 30 days old, so their fraud rates (7% to 41% depending on segment) are directional.
- **Whether fraudsters adapt.** Rule flags based on code reuse and device linkage are easy to game (spread codes, rotate devices). We do not know how fast that happens in practice.
- **The decline band.** Applications at 0.84+ are never labeled, so we cannot tell whether that cutoff is too aggressive.
- **Fair treatment by channel.** Flagging on referral-code reuse means referral applicants are reviewed more often. We think that is a defensible business reason, but Patricia's consistency concern is real.
- **Incrementality.** The experiment and pilot tables are empty, so we cannot say how many customers would have opened anyway, especially from paid search.
- **The right post-open control.** Accounts that withdraw 80%+ within 7 days of the bonus payout are 54% fraud. A bonus hold looks promising, but we do not know the customer and compliance cost of holding it.

## 4. Questions for the professional

1. **How should we price bonus and referral abuse compared with identity fraud?** Do banks book it as a fraud loss, a marketing cost, or something else, and what loss figure would you use for a policy decision? Our recommendation's dollar impact swings by about 3x depending on this.
2. **When the newest labels are incomplete, what do practitioners actually trust to make a 30-day call?** Is a maturity-adjusted (chain-ladder) rate credible to a steering committee, or would you lean on early proxies like code reuse and deposit-then-drain behavior? And how do you explain the uncertainty range without it looking like we are hedging?
3. **How would you defend a rule-based review band to compliance and marketing?** Routing referral-heavy and shared-device applicants to review, and pausing Double Referral, treats segments differently. What makes a business reason "defensible", and how quickly do abusers adapt once rules like these go live?

**Backups if time allows**

- What does a realistic mid-campaign holdout look like at a bank this size?
- Why would thousands of investigations stay "opened" for months, and should we read that as unresolved or as quietly closed?
- Is holding the new-account bonus for a short period a common control, and how do customers react?

## 5. What to have open on the laptop

- [case-b-findings.md](/mnt/project-files/analysis/case-b/case-b-findings.md), sections 4 (where the fraud is), 6 (review paths) and 7 (policy scenarios).
- [hypothesis-scorecard.md](/mnt/project-files/analysis/case-b/hypothesis-scorecard.md), to show which team hypotheses held up and which (thin file, foreign IP, zip mismatch) did not.
- The Case B memo draft, for the recommended policy wording.
