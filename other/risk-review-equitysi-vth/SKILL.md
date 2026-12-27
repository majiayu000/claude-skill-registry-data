---
name: risk-review
description: Review drawdown, exposure and risk settings of a run or profile and list findings by size.
---

# Risk review

1. Name the subject: a run id, an alpha or a profile. Read it: `vth runs show <id> --json` or
   `vth profiles show <profile> --json`.
2. Drawdown: the maximum drawdown, how long the longest one lasted and when it began. Use
   `vth runs series <id> --json` for the curve.
3. Exposure: gross and net exposure, the largest position and how much of the book sits in one symbol or
   sector. Say when a few symbols carry most of the risk.
4. Trading: turnover, number of trades and the cost the profile charges for them. High turnover with
   thin costs is a finding.
5. Settings: compare the profile's risk limits with what the run reached. A limit that was never close,
   or one that is missing, belongs in the review.
6. Write the review: findings first, largest first, each with the source, the number and the limit.
   End with changes you suggest, as commands or edits for the person to make. Make none yourself.
