---
name: flake-dashboard-author
description: "Use for any question or task about tracking flaky-test rates or test reliability over time, including a weekly or monthly test-health report for management: a flake-rate metric from CI history (JUnit XML or JSON), a Grafana panel or Datadog CI Visibility view, the quarantine-candidate query, trend alerts and the report for Slack or a wiki."
metadata:
  keywords: "flakiness, dashboard, grafana, datadog, ci-visibility, junit, test-observability"
  version: "1.2.9"
---

# flake-dashboard-author

> **Terminology note:** "flaky test" is a practitioner-emergent term used
> in the industry engineering tradition (Google Testing Blog,
> [google-flaky][gtb-flaky]). "Defect," "failure," and "test run" follow
> ISTQB Glossary v4.7.1 definitions. "Test suite" and "test case" are used
> per ISTQB as well.

[gtb-flaky]: https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html

A weekly markdown snapshot report gives a comparable point-in-time view. This
skill builds the persistent infrastructure layer: a live dashboard that
accumulates run history and surfaces the flake-rate metric continuously,
rather than on demand.

## Step 1 - Define the flake-rate metric

The canonical flake-rate formula for a single test `T` over a window of `N`
runs is:

```
flake_rate(T, window) = (failed_runs(T, window) + retried_passed_runs(T, window))
                        -------------------------------------------------------
                                      total_runs(T, window)
```

A run counts as "retried-passed" when the test framework reports it as
`flaky` (passed only after at least one retry). In Playwright,
`reporter.onTestEnd(test, result)` receives one `result` per attempt, so
`result.status` is never `'flaky'`; the verdict is
`test.outcome() === 'flaky'` ("Test that passes on a second retry is
'flaky'", [TestCase.outcome()][pw-testcase]; [Playwright reporter
API][pw-reporter]). In JUnit XML, Maven Surefire and Failsafe with
`rerunFailingTestsCount` write `<flakyFailure>` / `<flakyError>` inside a
passing `<testcase>` for a test that passed on a rerun; `<rerunFailure>` /
`<rerunError>` follow the `<failure>` of a test that failed every rerun
([Surefire, Rerun Failing Tests][surefire-rerun]).

Choose your window at ingestion time. Recommended defaults:

| Team cadence | Window | Minimum runs before showing rate |
|---|---|---|
| Multiple deploys per day | 7 days | 20 |
| One deploy per day | 14 days | 10 |
| Weekly releases | 30 days | 5 |

[pw-reporter]: https://playwright.dev/docs/api/class-reporter#reporter-on-test-end
[pw-testcase]: https://playwright.dev/docs/api/class-testcase
[surefire-rerun]: https://maven.apache.org/surefire/maven-surefire-plugin/examples/rerun-failing-tests.html

## Step 2 - Build the data model

Persist one row per test-case execution. Minimum schema:

```sql
CREATE TABLE test_runs (
  run_id        TEXT        NOT NULL,
  suite_name    TEXT        NOT NULL,
  test_name     TEXT        NOT NULL,
  status        TEXT        NOT NULL,  -- 'passed' | 'failed' | 'flaky' | 'skipped'
  duration_ms   INTEGER     NOT NULL,
  branch        TEXT,
  commit_sha    TEXT,
  worker_index  INTEGER,
  started_at    TIMESTAMPTZ NOT NULL,
  PRIMARY KEY (run_id, suite_name, test_name)
);

CREATE INDEX idx_test_runs_name_time ON test_runs (test_name, started_at);
```

`status = 'flaky'` is the retried-passed value: Playwright reports such a
test as flaky ([Playwright retries][pw-retries]), and Surefire marks it with
`<flakyFailure>` / `<flakyError>` inside a passing `<testcase>`
([Surefire, Rerun Failing Tests][surefire-rerun]). For raw JUnit XML
without retry markup, derive `flaky` by joining two rows with the same
`run_id + test_name` where one is `failed` and the next is `passed` within
the same CI run.

Populate from JUnit XML using `xmllint --xpath`:

```bash
# Extract per-testcase rows from a JUnit XML report
xmllint --xpath '//testcase' report.xml \
  | python3 scripts/parse_junit.py --output jsonl >> test_runs.jsonl
```

Populate from Playwright JSON reporter output (`--reporter=json`) by
walking `suites[]` (recursing into nested `suites[]`), then
`specs[].tests[]`. Each test's `status` is `expected`, `unexpected`,
`flaky` or `skipped`, and its `results[]` holds one entry per attempt
([Playwright JSON report types][pw-json-types]).

[pw-retries]: https://playwright.dev/docs/test-retries
[pw-json-types]: https://github.com/microsoft/playwright/blob/main/packages/playwright/types/testReporter.d.ts

## Step 3 - Author the Grafana panel JSON

The following panel JSON renders a time-series of per-test flake rate over
a 14-day rolling window. Paste it into **Dashboard JSON model** (toolbar
Export > Copy JSON) or POST it to the Grafana Dashboard HTTP API
([Grafana Dashboard API][grafana-dash-api]).

```json
{
  "type": "timeseries",
  "title": "Flake rate per test (14-day rolling)",
  "datasource": { "type": "postgres", "uid": "${DS_POSTGRES}" },
  "gridPos": { "h": 8, "w": 24, "x": 0, "y": 0 },
  "id": 1,
  "targets": [
    {
      "refId": "A",
      "datasource": { "type": "postgres", "uid": "${DS_POSTGRES}" },
      "rawSql": "SELECT date_trunc('day', started_at) AS time, test_name, ROUND(100.0 * SUM(CASE WHEN status IN ('failed','flaky') THEN 1 ELSE 0 END) / COUNT(*), 2) AS flake_rate FROM test_runs WHERE started_at >= NOW() - INTERVAL '14 days' GROUP BY 1, 2 ORDER BY 1",
      "format": "time_series"
    }
  ],
  "fieldConfig": {
    "defaults": {
      "color": { "mode": "palette-classic" },
      "unit": "percent",
      "thresholds": {
        "mode": "absolute",
        "steps": [
          { "color": "green", "value": null },
          { "color": "yellow", "value": 2 },
          { "color": "red", "value": 5 }
        ]
      },
      "custom": {
        "lineWidth": 2,
        "fillOpacity": 10,
        "pointSize": 5,
        "showPoints": "auto",
        "spanNulls": false
      }
    },
    "overrides": []
  },
  "options": {
    "legend": { "displayMode": "table", "placement": "bottom", "calcs": ["lastNotNull", "max"] },
    "tooltip": { "mode": "multi", "sort": "desc" }
  }
}
```

Key fields per the [Grafana time-series panel docs][grafana-ts]:

- `fieldConfig.defaults.thresholds.steps` - color bands at 2% (yellow) and
  5% (red) correspond to the quarantine-candidate thresholds in Step 5.
- `fieldConfig.defaults.unit` set to `"percent"` so Grafana formats values
  as `2.4%` rather than raw decimals.
- `options.legend.calcs` includes `"max"` so the legend table shows the
  peak flake rate for each test over the window at a glance.
- `datasource.uid` uses the `${DS_POSTGRES}` dashboard variable so the JSON
  is portable across Grafana instances. Replace with your actual datasource
  UID when importing into a specific instance.

[grafana-ts]: https://grafana.com/docs/grafana/latest/panels-visualizations/visualizations/time-series/
[grafana-dash-api]: https://grafana.com/docs/grafana/latest/developers/http_api/dashboard/

## Step 4 - Configure Datadog CI Visibility (alternative)

If your team uses Datadog, CI Visibility ingests test results natively via
the `datadog-ci` CLI or SDK reporters. The built-in
[CI Visibility - Tests dashboard][dd-ci-dash] tracks `Total Flaky Tests`
(updated every 30 minutes per [Datadog flaky test docs][dd-flaky]).

Datadog applies three tags automatically ([Datadog flaky test docs][dd-flaky]):

- `is_flaky` - test is currently passing and failing across runs on the same
  commit.
- `is_new_flaky` - flaky behavior first appeared on this branch.
- `is_known_flaky` - flaky on the current or default branch previously.

**Quarantine view in the Test Runs explorer:** search `@test.status:fail`,
then check `true` under the **Flaky** facet (`is_flaky`) in the Test
section of the facet list ([Datadog flaky test docs][dd-flaky]).

**Trend alert** using a Datadog CI/CD & Test monitor (**Monitors > New
Monitor > CI/CD & Tests**, **Tests** tab; [Datadog CI/CD & Test
monitors][dd-ci-monitor]):

1. Query `a`: test runs with the Flaky facet `true`; query `b`: all test
   runs. Formula: `a / b * 100` (a formula takes at most two queries).
2. Group by `@test.full_name`, so each test alerts on its own.
3. Alert threshold: `5` (5% flake rate) for quarantine candidates.
4. Warning threshold: `2` (2%) for early watch.
5. Evaluation window: these monitors evaluate over at most 2 days (custom
   range 1 minute to 2 days), so this is a spike alert; the 14-day rate
   stays on the dashboard.

[dd-ci-dash]: https://app.datadoghq.com/dash/integration/ci_app_tests
[dd-flaky]: https://docs.datadoghq.com/tests/flaky_tests/
[dd-ci-monitor]: https://docs.datadoghq.com/monitors/types/ci/?tab=tests

## Step 5 - Quarantine-candidate query

A test becomes a quarantine candidate when its flake rate exceeds the team
threshold over the window AND it has enough samples to be statistically
meaningful. Recommended SQL query for the data model in Step 2:

```sql
SELECT
  test_name,
  suite_name,
  COUNT(*)                                                        AS total_runs,
  SUM(CASE WHEN status IN ('failed', 'flaky') THEN 1 ELSE 0 END) AS flaky_runs,
  ROUND(
    100.0 * SUM(CASE WHEN status IN ('failed', 'flaky') THEN 1 ELSE 0 END)
    / NULLIF(COUNT(*), 0), 2
  )                                                               AS flake_rate_pct,
  MAX(started_at)                                                 AS last_seen
FROM test_runs
WHERE started_at >= NOW() - INTERVAL '14 days'
GROUP BY test_name, suite_name
HAVING
  COUNT(*) >= 10
  AND ROUND(
    100.0 * SUM(CASE WHEN status IN ('failed', 'flaky') THEN 1 ELSE 0 END)
    / NULLIF(COUNT(*), 0), 2
  ) >= 5
ORDER BY flake_rate_pct DESC;
```

The `HAVING COUNT(*) >= 10` guard prevents a test with 1 run and 1 failure
from appearing as 100% flaky. Adjust the minimum run count per your window
size using the table in Step 1.

Hand quarantine candidates to the
`flaky-test-quarantine` skill, which
enforces the two-week TTL and renewal cap.

## Step 6 - Wire trend alerting in Grafana

Grafana managed alert rules evaluate expressions against your datasource on
a configurable schedule ([Grafana alert rules][grafana-alerts]).

Steps to create a flake-rate spike alert:

1. Navigate to **Alerts & IRM** > **Alert rules** > **+ New alert rule**.
2. Add query `A`: the same SQL from the Grafana panel in Step 3.
3. Add a **Reduce** expression `B`: set Function to `Last`, Input to `A`.
4. Add a **Threshold** expression `C`: set Input to `B`, threshold to
   `IS ABOVE 5` (5% flake rate).
5. Set the **Pending period** to `15m` so transient spikes don't fire pages.
6. In **Configure labels and notifications**, link the rule to the panel
   created in Step 3 via **Link alert rule to panel** so timeline annotations
   appear directly on the chart.
7. Set a **Recovery threshold** of `2` so the alert resolves only when the
   flake rate drops back below the warning level.

The `fieldConfig.defaults.thresholds.steps` bands in the panel JSON
(green/yellow/red at null/2/5) visually mirror the alert thresholds so
on-call engineers see the same boundary lines in the chart that trigger the
alert ([Grafana time-series thresholds][grafana-ts]).

[grafana-alerts]: https://grafana.com/docs/grafana/latest/alerting/alerting-rules/create-grafana-managed-rule/

## Worked example: bootstrap from a Playwright JSON report

Given `pw-results.json` (Playwright `--reporter=json` output):

```bash
# 1. Parse into the test_runs table
node scripts/ingest_playwright_json.js pw-results.json \
  --db postgres://localhost/qa_metrics \
  --branch "$CI_BRANCH" \
  --commit "$CI_COMMIT_SHA" \
  --run-id "$CI_RUN_ID"

# 2. Run the quarantine-candidate query and emit a CSV
psql postgres://localhost/qa_metrics \
  -f scripts/quarantine_candidates.sql \
  --csv > candidates-$(date +%F).csv

# 3. Import the Grafana dashboard JSON
curl -s -X POST http://grafana:3000/api/dashboards/import \
  -H 'Content-Type: application/json' \
  -u "$GRAFANA_USER:$GRAFANA_PASS" \
  -d @dashboards/flakiness-overview.json
```

After the first ingestion, the Grafana panel populates immediately for the
last 14 days of history that was just loaded. The trend alert begins
evaluating on the next 1-minute evaluation cycle.

## Periodic trend report

The dashboard is the live surface; a scheduled markdown report gives the
team a stable, comparable point-in-time view on top of the same data.

1. **Define the window.** Default: last 7 days vs. the prior 7 days
   (week-over-week). For monthly cadence, last 30 days vs. prior 30.
2. **Ingest CI history** for both windows - JUnit XML, vendor JSON, or the
   `test_runs` table from Step 2.
3. **Compute the metrics** (table below).
4. **Compute deltas** vs. the prior window.
5. **Emit the report.**

| Metric                          | Definition                                                                |
|---------------------------------|---------------------------------------------------------------------------|
| **Total runs**                  | Count of test executions in the window.                                   |
| **Total suite duration (CI)**   | Sum of `time` attributes across all `<testcase>` elements.                |
| **Suite duration mean per run** | Total duration / number of CI runs.                                       |
| **Pass rate**                   | (passed + flaky-passed) / total runs.                                     |
| **Flakiness rate**              | (`flaky` runs per [pw-retries][pw-retries]) / total.                      |
| **Top failing tests**           | Top 5 by failure count.                                                   |
| **Top slowest tests**           | Top 5 by mean duration.                                                   |
| **Time-to-green per PR**        | Mean wall-clock from first PR push to first all-green CI.                 |
| **Quarantine count**            | Tests under `test.fixme()` / `it.skip()` annotations.                     |

Report shape:

```markdown
# Test Suite Trend Report - week of <YYYY-MM-DD>

**Reporting window:** YYYY-MM-DD to YYYY-MM-DD · **Comparison window:** prior 7 days

## Health summary

| Metric                       | This week  | Last week | Δ        |
|------------------------------|-----------:|----------:|---------:|
| Total CI runs                |       820  |      795  |    +3.1% |
| Suite mean duration          |    11m 42s |   10m 58s |    +6.7% |
| Pass rate                    |      96.3% |     97.1% |    -0.8% |
| Flakiness rate               |       2.4% |      1.7% |    +0.7% |
| Time-to-green per PR (mean)  |    23 min  |   18 min  |   +5 min |
| Quarantined tests            |        14  |       12  |       +2 |

## Top failing tests

| Test                              | Failures |  Runs | Failure rate | Trend |
|-----------------------------------|---------:|------:|-------------:|-------|
| tests/checkout.spec.ts:42         |       18 |   820 |        2.2%  |  ↑↑   |
| tests/auth.spec.ts:88             |       12 |   820 |        1.5%  |   ↑   |

## Notes

- **Flakiness up 0.7 pp** - `checkout.spec.ts:42` started flaking on tablet-768 viewport.
- **Suite duration up 6.7%** - accounted for by 3 new `dashboard.spec.ts` tests.

## Suggested follow-ups

1. Hand `tests/checkout.spec.ts:42` to the `e2e-flake-bisector` agent - flakiness trend (↑↑) is the strongest signal of the week.
2. Review the 14 quarantined tests against the two-renewal cap from `flaky-test-quarantine`.
```

Trend arrows: `↑↑` >50% WoW increase, `↑` 10-50%, `→` ±10%, `↓` 10-50%
decrease, `↓↓` >50% decrease.

When pass rate drops 5 pp and flakiness doubles in one week with two
specific tests accounting for most of the drop, flag them as "regression,
not flake" (a jump from <0.5% to >2% in one week is unlikely to be
variance) and recommend the `regression-bisector` agent. For improving
weeks, Notes surfaces the cleanup pattern (e.g. "6 quarantined tests
resolved - 3 fixed, 3 deleted; avg TTL 22 days") - the report's value is
the comparable history, not an alert.

Cadence and caveats: weekly for daily-CI teams; monthly for slow-cadence
projects (sparse 7-day data); on-demand for incident triage (window=2
days). The report surfaces what changed, not why - hand off to a bisector
for root cause. It is sensitive to CI volume changes (adding 10 tests
trivially raises suite duration; note it in Notes), and quarantine count
alone isn't a quality metric - read it alongside the pass rate.

## Limitations

- **Minimum history requirement:** the 14-day rolling window needs at least
  10 runs per test to produce a meaningful flake rate. New tests show no data
  until they accumulate runs.
- **JUnit XML retry markup is non-standard:** `<flakyFailure>` /
  `<flakyError>` are written by Maven Surefire and Failsafe when
  `rerunFailingTestsCount` is set ([Surefire, Rerun Failing
  Tests][surefire-rerun]). They are a Surefire extension, so other JUnit XML
  producers may not emit them. Treat `status = 'flaky'` as an enrichment
  step rather than a baseline guarantee.
- **Datadog evaluation window:** CI/CD & Test monitors evaluate over at
  most 2 days ([Datadog CI/CD & Test monitors][dd-ci-monitor]), so the
  Datadog alert catches spikes; read the 14-day rate from the dashboard,
  not from the monitor.
- **Grafana datasource portability:** the `${DS_POSTGRES}` variable requires
  a matching datasource name (or UID override) in every Grafana instance
  where the JSON is imported.

## References

- [Playwright retries][pw-retries] - `flaky` status definition; source of the
  retried-passed run classification used in the flake-rate formula.
- [Playwright reporter API][pw-reporter] - `onTestEnd(test, result)`;
  `result` is one attempt, so its `status` is never `'flaky'`.
- [Playwright TestCase.outcome()][pw-testcase] - returns `'flaky'` for a
  test that passed on retry; used in Step 1.
- [Playwright JSON report types][pw-json-types] - the `suites` / `specs` /
  `tests` / `results` shape and test `status` values used in Step 2.
- [Maven Surefire, Rerun Failing Tests][surefire-rerun] - `<flakyFailure>` /
  `<flakyError>` versus `<rerunFailure>` / `<rerunError>`; used in Steps 1-2.
- [Grafana time-series panel][grafana-ts] - `fieldConfig.defaults.thresholds`
  structure and `unit` options; basis for the panel JSON in Step 3.
- [Grafana Dashboard HTTP API][grafana-dash-api] - import endpoint used in
  the worked example.
- [Grafana alert rules][grafana-alerts] - Reduce + Threshold expression
  pattern; pending period and recovery threshold; panel-linking annotation
  behavior used in Step 6.
- [Datadog flaky test docs][dd-flaky] - `is_flaky`, `is_new_flaky`,
  `is_known_flaky` tag definitions; 30-minute metric refresh cadence.
- [Datadog CI Visibility - Tests dashboard][dd-ci-dash] - built-in
  `Total Flaky Tests` widget.
- [Datadog CI/CD & Test monitors][dd-ci-monitor] - test-event queries,
  two-query rate formulas, group by `@test.full_name`, 2-day maximum
  evaluation window; basis for the alert in Step 4.
- [Google Testing Blog - flaky tests][gtb-flaky] - industry-engineering
  source for the "flaky test" term used throughout this skill.
- `flaky-test-quarantine` - downstream
  consumer of the quarantine-candidate query in Step 5.
- `flake-pattern-reference` - pattern
  catalog used to interpret spikes surfaced by this dashboard.
