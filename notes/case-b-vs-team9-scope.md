# How Case B changes Team 9's scope of work

Sources: Team 9 Scope of Work (Google Doc), DFS Stakeholder Map - Team 9 (Google Sheet), Case A, Case B. Read 2026-10-01.

Case B explicitly asks the memo to "explain how the new evidence affects the original scope of work," so this can feed that section directly.

## Section by section

| Scope section | What you have now | What Case B changes |
|---|---|---|
| 1. Problem | Volume growth, 12% vs confirmed-fraud dispute, no false-positive cost, limited capacity, no backfill | Capacity is no longer a risk, it is an observed failure: the review queue is over its daily max, decision times are longer, verification calls near 3x baseline. The channel mix also changed (Double Referral at $100, three creators), so the population is not the one you scoped. |
| 2. Objectives | One fraud-rate definition, a false-positive dollar value, a tiered policy, ownership and review cadence | The core deliverable becomes a **30-day interim** approve/review/decline policy. Add a second objective: **campaign actions** (continue, pause Double Referral, limit sources, change the "open in minutes" copy, keep a holdout). A single agreed fraud rate gives way to maturity-adjusted rates with uncertainty ranges, since recent cohorts can't be settled in time. |
| 3. Success measures | Agreement on definition, accepted FP range, lower total cost within capacity, compliance sign-off | Add operating measures: review arrivals at or below capacity, 24-hour service level, abandonment, complaint volume. Add a defined dashboard, an escalation trigger, and an evidence-still-needed list (all required by Case B). |
| 4. Boundaries | Will not decide whether to shut down the campaign | Shutdown is still off the table, but Case B puts **partial** campaign changes in scope (pause a treatment, limit a source, change creative, holdout). Your "will not" line should be narrowed to "will not recommend ending the campaign outright." Time horizon is now 30 days. |
| 5. Assumptions | Sept 7 snapshot (~65K apps) is the dataset; the ~85K and Sept 28 figures are informal | The Oct 1 release (B1) supersedes the Sept 7 snapshot, so the ~85K figure and later cohorts are likely now official data. Re-baseline and label every number by snapshot. B5 adds investigation events for earlier cohorts, so July and early-August maturity can now be checked rather than assumed. State the review-capacity assumption explicitly (your 400 to 500/day from Amir) and test it against B2. |
| 6. Risks | No backfill, Marketing won't pause, call-center workload and 1 to 2 weeks notice, compliance documentation, no FP cost | Carlos's 1 to 2 weeks of notice now eats up to half of the 30-day window, so phase the rollout. New risk: **mix effects** (creator and referral traffic can make aggregate conversion and fraud comparisons misleading). New risk: attributed conversions overstate incremental value without a holdout. |
| 7. Data needs | Application, investigation, post-funding activity, operational capacity, model performance | Most are now covered: B1 applications and touches, B2 daily queue data, B3 call notes and complaints, B4 creator, referral and cost details, B5 maturing labels. Still missing: mature labels for September cohorts and any true incrementality measure. |
| 8. Work plan | Interviews, fraud definition and timelines, FP cost, test tiers against capacity, write-up | Add: queue and latency modeling (arrivals vs completions vs backlog), segmentation by channel, creator and referral code, complaint theme analysis tied to process events (B3), and an incrementality or holdout design. Step 3 (FP cost) can now use observed abandonment and repeat-contact data instead of only the $165 proxy. |
| 9. Decision audience | Rebecca decides, Patricia signs off, four must agree, three confirm workability | Audience is now formally the **Growth and Risk Steering Committee**. Carlos, Tom and Amir move from "confirm it's workable" toward the center, since capacity and communication are now explicit memo requirements. |

## Stakeholder map: what Case B confirms or challenges

- **Rebecca:** her metrics (net unit economics by tier, maturity-adjusted fraud, queue latency) are almost exactly what Case B asks for. Her framing holds up.
- **Jess:** her CPA metric is now the "metric that looked better before it looked worse." Creator and referral traffic looks efficient on CPA but doesn't include the $100 referral reward, review cost or fraud. Her stated willingness to compromise on channels, creative and targets matches the campaign levers Case B opens.
- **Erin:** she now has concrete evidence (clusters by referral code and device, payout-timing and deposit-then-drain patterns), but many cases are still open, so it is suggestive, not confirmed.
- **Tom:** his prediction that a few days in the queue would turn customers away is now observed. Complaints center on "open in minutes" versus document requests, which supports changing the creative promise.
- **Martin:** his tiered-policy recommendation is now the required format. His point that the model wasn't built for synthetic ID or bonus abuse matters more with referral abuse patterns emerging.
- **Carlos:** "one delayed application creates 2 to 3 calls" lines up with calls nearing 3x. His needs (reason codes, scripts, status visibility) feed the customer-communication section directly.
- **Patricia:** Case B allows different treatment by segment only with a defensible business reason. That is her consistency concern made explicit, so any channel-specific band needs written justification.
- **James:** his claim that branch applicants are low-risk could justify a channel-specific band, but it is an interview claim. Check it in B1 before using it, and weigh it against Patricia's consistency concern.
- **Amir:** his "queue is a rigid bottleneck" warning is now the central constraint. B2 lets you test his 400 to 500/day ceiling.

## Most important updates to make first

1. Re-baseline from the Sept 7 snapshot to the Oct 1 data, and label every number by snapshot and maturity.
2. Reframe the objective as a 30-day interim policy plus campaign actions, sized to review capacity.
3. Narrow the "won't decide on shutdown" boundary so partial campaign changes are in scope.
4. Add queue modeling, segmentation and complaint analysis to the work plan.
5. Add the required dashboard, escalation trigger and evidence-still-needed list to success measures.
