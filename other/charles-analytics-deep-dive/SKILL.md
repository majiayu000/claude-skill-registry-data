---
name: charles-analytics-deep-dive
description: "Runs an hours-long, read-only deep dive into a subscription app's analytics: funnel, paywall, free trials, cancellations, billing, revenue, ratings and price tests, each set against current benchmarks, then second- and third-order insights and ranked, dollar-sized recommendations. Use when someone asks to analyze their app's analytics deeply, find where revenue leaks, or call a price test."
compatibility: "Read access to the app's event data (a SQL store or exports). Uses the subscription platform's CLI or API (Superwall, RevenueCat, Adapty), App Store Connect and Google Play when reachable, web search for benchmarks, Python 3 for scripts/stats.py, and subagents when available."
---

# Analytics deep dive

The result is a report that answers the person's own questions in its first table, then finds what they didn't ask:
where money leaks, which lever is worth the most, which numbers are artifacts of the data, and what to do in what
order. Every number carries its denominator, an interval and a benchmark from the same kind of app. Depth comes from
three things done on purpose: one frozen data cut, many angles worked in parallel, and a skeptic pass on every
finding before it leads.

Plan for hours when the person gives you hours. Split the time: inventory 15%, core metrics 25%, the fan-out 35%,
the skeptic pass and write-up 25%.

## Rules that hold the whole way

- **Read-only.** Never write to production data, settings, campaigns, paywalls or store consoles during the analysis.
  Why: an analysis that changes what it measures can't be trusted, and a wrong write costs real money. Turn every
  change into a recommendation; make it only when the person asks, afterwards. Run SQL in a read-only session (open
  each one with `set session characteristics as transaction read only;`), so even a stray write fails.
- **One data cut.** Choose a cut time in UTC before the first query, bound every query by it
  (`occurred_at < '<cut>'`), and set "now" to the cut in every script. Why: a trial that started two days before
  "now" reads as unpaid once "now" drifts past the pull, and numbers from two cuts never add up on the page. Put the
  cut in the report's first line.
- **Person ids only.** Extracts hold ids, never names, emails or typed text. Summarise free text into themes, and
  quote at most a few words that identify no one. Keep extracts in a git-ignored folder and say where, or delete them.
- **Read the past first.** Before recommending, read the project's notes, decision logs and docs for calls the owner
  already made. Don't argue a settled call again unless new data contradicts it, and then say so once. Why: a report
  that re-argues decisions gets ignored wholesale.

## 1. Frame the questions (first 10 minutes)

1. Copy the person's questions word for word. Each one gets a row in the answers table at the top of the report.
2. Add the standard questions they didn't ask, because a deep dive that stops at the asked questions misses the
   biggest lever half the time: install → paywall, paywall → trial or purchase per viewer, trial → paid, when people
   cancel, revenue gross and after fees, money per install and per paywall viewer, ratings, every running test,
   billing settings, and how far each step sits from its benchmark.
3. Write the cut time, the time budget and the list of breaks (step 2) at the top of a `FINDINGS.md` you keep for
   the whole run.

## 2. Inventory the sources before computing anything

Walk this for every number you will report:

```
Where does the number come from?
├── Money (revenue, trials, conversions, renewals, refunds)
│   └── Server-side store notifications or the subscription platform's API only.
│       Never app events: they carry local prices and miss renewals, refunds and billing retries.
├── A product step (onboarding, paywall, a workout, a lesson)
│   └── Open the code that sends the event. Write one line: when it really fires, and who it misses.
│       Names lie: "Onboarding Completed" can fire only once the paywall is closed; "Paywall Viewed" can fire once
│       per page; a "purchase" event can fire when the store sheet opens, not when money moves.
└── A store fact (ratings, settings, prices, offers)
    └── Read it from the source itself: the store's public lookup, its API or console. Never from memory or docs.
```

Then list, in `FINDINGS.md`:

- **Breaks**: releases, paywall changes, price changes, tests starting and stopping, and gaps in collection (a day
  with zero store notifications on one platform is a gap, not a bad day). Every comparison stays on one side of a
  break or names the break.
- **Exclusions**: staff, test and sandbox accounts, the store reviewers' accounts, internal builds. Use the project's
  own rule for who's excluded. Why: a guessed rule shifts every rate by an amount no one can see.
- **Settings that move money**, read from the live source: Apple's billing grace period, Google's grace period and
  account hold per base plan, the App Store retention message on the cancel sheet, Google Play retention offers, the
  introductory offer on each plan, which plans are on sale, which test audiences and variants are live. The traps
  are in [references/stores.md](references/stores.md).

## 3. Build one row per person

Pull a single table: one row per person, every funnel step's first time, and every attribute you'll segment by.
The columns and query shape are in [references/metrics.md](references/metrics.md). Every later analysis reads this
table. Why: one table keeps every definition the same across thirty analyses, and ad-hoc queries drift apart.

## 4. Core metrics

Definitions, formulas and maturity rules are in [references/metrics.md](references/metrics.md). Strict rules:

- Count per person unless you label it per showing. Use the subscription platform's per-showing count when you
  compare against its benchmarks.
- Compute trial → paid only on finished trials: started before the cut minus (trial length + 2 hours). Report
  "stuck in billing retry" as its own share, never as paid or cancelled.
- Split by platform first, always. Then the top countries, then each side of every break.
- Measure money per install and per paywall viewer only on cohorts older than the trial plus two days.
- Bucket cancellations by hours since the trial started: first hour, 1–24 h, days 1–2, days 3–4, the reminder day,
  the last days, after the trial.
- Ratings: count public ratings per country and store, their pace since launch, ratings per 100 installs, and the
  ask funnel (asked → yes / no / dismissed → sent to the store's prompt). The app usually can't tell whether the
  store's card appeared, so the public count is the truth.

Set each metric beside a benchmark from the same category, price tier, platform and region, with source and date
([references/benchmarks.md](references/benchmarks.md)). No benchmark in the same segment: say so.

## 5. Read any running test

1. Check the arms are balanced on platform, country and the two segments that matter most for money. Imbalanced:
   also compare within the largest segment.
2. Decide on money per viewer: proceeds per paywall viewer, trial → paid included. Never on trial starts alone. Why:
   a cheaper plan often wins starts and loses money.
3. Project the trials still running with each arm's observed trial → paid, and show how much the answer depends on it.
4. Value whatever isn't known yet (months a monthly subscriber stays, renewals) at 1, 3 and 6 months. A result that
   holds under all three is decided.
5. Run `python3 -I scripts/stats.py pricetest` for the ratio of money per viewer, its 95% interval and the chance the
   challenger is better.
6. Find the tie point: the conversion the losing arm would need to draw level. Far outside its interval: decided.
7. Say plainly what is decided and what isn't, with the sample each open question needs
   (`scripts/stats.py samplesize`).
8. Ending a test: stop showing the losing arm in the paywall. Never remove an App Store subscription from sale to end
   a test: Apple stops its renewals, trial conversions included, for everyone already on it. Paywall platforms keep
   people in the arm they were given: disable the test audience so everyone falls through, rather than moving the
   weights to 100%.

## 6. Drivers and segments

- Money per paywall viewer by every onboarding answer, acquisition source, country, age band, experience, and
  notification permission. Mix-adjust (`scripts/stats.py mix`) before saying one source, platform or country beats
  another. Why: a channel that brings older, richer users looks better for reasons the channel doesn't control.
- Find the activation moment: the first action that separates payers from the rest (a first workout, a first lesson,
  a first export). Measure the share of trial users who reach it by day 1, 3 and 7, the paid rate with and without it
  within one plan and platform, and the dose: 0, 1, 2, 3+ times. Call it correlation and name the experiment that
  would prove it.
- Share of viewers against share of money, per segment. The gap between them tells content and ads whom to reach.

## 7. Fan out the deep angles

Work six angles, in parallel with subagents when they're available, in this order otherwise (money first):
activation and engagement; the paywall step by step, pricing and countries; trials, cancellations, billing and the
forecast with its lever-value table; acquisition, content and the voice of the customer; trends, cohorts and data
quality; benchmarks and competitors. The questions for each, and the brief every subagent gets, are in
[references/angles.md](references/angles.md). Give each subagent the cut, the read-only rule, the rigour bar and the
output format word for word. Why: a subagent knows only its brief, and each missing rule comes back as a confident
mistake.

### While time remains, go down this ladder

Each rung goes deeper than the last; stop only when the time budget ends, never because the first answers look good.

1. Cross-check every headline number against a second source: the store's console, the subscription platform's
   dashboard, a payment processor. Write down each difference and its cause.
2. Cut each top finding by platform × country × period. A finding that reverses in a large segment is a different
   finding.
3. Test whether the top two drivers stack or overlap (activation × notification permission, source × country).
4. Draw time-to-event curves: trial start → cancel, install → activation, first paywall → purchase.
5. Size the top three recommendations from the closest natural experiment in the data (a release, a country, a
   placement that already does it) before borrowing a benchmark's effect size.
6. Write each proposed test as a spec: hypothesis, arms, decision metric, sample size, weeks to run, guardrail
   metrics, and the rule for stopping it.

## 8. Skeptic pass on every finding that will lead

For each finding headed for the top of the report, write its strongest other explanation and run the check that
rules it out:

| Other explanation | Check |
| --- | --- |
| The event means something else | Read its call site again; count it against a second source |
| Mix shift (country, platform, source) | Compare within one segment; mix-adjust |
| The cohort is too young | Restrict to cohorts past the trial plus two days |
| Selection: the people who did X were already keen | Compare at equal intent (same plan, same first-hour behaviour) |
| One outlier day or one big account | Drop the top day and the top 1% of spenders; does it hold? |
| Double counting or merged people | Count distinct ids at each step; reconcile with the store's count |
| Time zones | Recompute with local dates |

A finding that fails its check drops to "directional" or out of the report. Why: the confident wrong finding is the
one that gets acted on.

## 9. Second- and third-order implications

For each top finding, write the chain: what you saw → why it happens (checked with data) → what it changes next →
what that changes after. Example: payers who never used the core feature → they're the ones likeliest to cancel at
first renewal → this month's trial → paid gain overstates next quarter's revenue → measure month-two retention by
activation before scaling ads. Then connect findings across angles (a segment that pays more × the channel that
brings it × the price it tolerates) and write each connection as a decision.

## 10. Value and rank

1. Build the lever-value table: dollars a month for one more point on each lever at today's traffic
   (`scripts/stats.py lever`, formula in [references/metrics.md](references/metrics.md)).
2. Write each recommendation with: the evidence (n, interval), the expected effect, its dollars a month, confidence,
   cost to build, whether it can be undone, how to measure it, and who decides.
3. Rank in three groups: do now (cheap, reversible, the data decides it), test next (with sample size and weeks to
   run), build later.
4. Before recommending anything that touches a store or customers, check what it really does in the platform's own
   documentation, and quote it. Why: a store setting that sounds harmless can end renewals for every subscriber on it.

## 11. Deliver

- **The reply**: the answers table to their questions, then what matters most (at most six points), one section per
  question, the test's verdict with "is there enough data?", what to do in order with the owner's calls marked, and
  the gaps in the data. Shape and writing rules: [references/report.md](references/report.md).
- **Saved**: `FINDINGS.md` (every number with its cut, n and the file that computed it), the SQL and scripts, and a
  README with the dates to look again (when running trials finish, when first renewals land, when a test reaches its
  sample).
- **A page for someone else** (a partner, a team, an investor), when asked: written for that reader, with no file
  names or internal jargon, every chart labelled in plain words. See [references/report.md](references/report.md).

Before you deliver, every line of the coverage list in [references/report.md](references/report.md) is either
answered or marked "not measurable here" with the reason.
