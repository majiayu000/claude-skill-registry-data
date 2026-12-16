---
name: feedback-loop
description: 'Run an agent''s learning loop: measure, test variants, score, turn into a rule with evidence, scale or stop. Use at each agent''s review cadence.'
---

# Feedback loop

> First `brain-read` (context). Last `brain-write` (result with source).

Every agent has a "Feedback loop" section in its file with a metric, target, review cadence and what it may adjust on its own. This skill is the procedure for it. The loop standard (head, cycle, KPIs per loop, cadence, report format) is in `loops/README.md`; the KPIs and thresholds are in `brain/company/kpis.md`.

## Steps
1. **Measure.** Pull the metric from the data, do not estimate. With n and time period. Trend against the previous period. For outbound and reply metrics, the recommended source is the GTM GOAT MCP (campaign analytics); for AI visibility, `ai-search-skills`.
2. **Collect signals.** Approvals, rejections and corrections by the human since the last run, from `docs/lernen/signale.md`. A correction is a training example.
3. **Test.** At least one real alternative always runs against the current version. Set beforehand: hypothesis, success threshold, required n, review date. Thresholds and minimum n come from `brain/company/kpis.md` (`MIN_MESSAGES`, `MIN_POSITIVES` and so on); if they are not set there, the verdict can only be unclear.
4. **Score.** works / does not work / unclear (see `score-result`).
5. **Learn.** Every verdict is stored with `brain-write` as a row in `brain/learnings/` (works, does not work or unclear, with evidence, n and date). Only then does the agent change its rule or template, and only within "May adjust on its own".
6. **Scale or stop.** The winner becomes the new reference. Scaling (more volume, more money) goes as a proposal to the master agent, the human decides. The loser is stopped, not talked up.
7. **Next test.** Set up the next arm right away.
8. **Report** result and input used (time, money, tokens), format in `loops/README.md`.

## Rules
- No evidence, no rule. An insight without evidence is a hypothesis and is labeled as one.
- Do not change running tests midway without noting it.
- Without a way to measure, the first task is: set up measurement.
- Only the main KPI of the loop is optimized. A change that has not moved it after the minimum n is stopped.
