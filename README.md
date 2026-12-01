# Deacon Financial Services Analytics Challenge (MSBA Team 9)

Work from the Wake Forest MSBA Analytics Challenge (BAN 6036). Our team, presenting as Radiator Springs Consulting, analyzed fraud and application review at Deacon Financial Services (DFS), a fictional bank running a referral and creator-driven account growth campaign, and recommended an interim 30-day approve / review / decline policy.

## The question

DFS's New Member Bonus campaign brought in about 85,000 applications from July to September 2026. Fraud rose with it, and the review queue was backing up. The case asked how DFS should balance growth, fraud losses, and customer experience while a longer-term fix is built.

## What we found

- **Fraud is concentrated.** About 9% of campaign applications carry one of two simple flags (the 6th or later use of the same referral code, or a device seen with 4+ emails in 8 weeks). That group has an adjusted fraud rate near 51% and holds roughly half of expected campaign fraud, yet most of it scores low enough to be auto-approved today.
- **Review effort is pointed at the wrong applicants.** Most reviews are identity checks triggered by thin credit files, but thin-file applicants are no riskier than anyone else, and that path catches far less fraud than score-based manual review while driving abandonment and calls.
- **Capacity is not the bottleneck.** Delays come from the evidence-request loop with applicants, not reviewer headcount.
- Fraud rates on recent cohorts are maturity-adjusted, since confirmations arrive over 60 to 150 days.

Full write-up: [`analysis/case-b/case-b-findings.md`](analysis/case-b/case-b-findings.md).

## Repository contents

| Folder | What's in it |
| --- | --- |
| `analysis/case-b/` | Case B findings, hypothesis scorecard, and Python scripts (`econ.py` policy economics, `sim.py` queue simulation, `q.py` queries) |
| `presentation/` | Final presentation deck versions (v2 to v4) and the number sources and script for slides 1 to 7 |
| `notes/` | How Case B changed the team's Case A scope, and prep for the professional session |
| `ban6050-ga1/` | BAN 6050 Group Assignment I: influence diagrams for the net value decision |

### A note on the scripts

The scripts in `analysis/case-b/scripts/` are kept for reference, to show how the numbers in the findings were produced. They won't run as-is: they point to file paths from the original working environment, and `econ.py` and `sim.py` read intermediate tables (`segw`, `fl`, `rte`) that were built during the analysis and aren't recreated here. The Case B dataset they read is also not included.

## Not included

The case prompts, background readings and the Case B dataset (43 CSV tables, about 1.6 GB unzipped) were provided for the course and are not included here.

## Team

Emily Bradley, Ishaan Shah, Celina Seo, Andrew Wolf, Nathan Potisit.
