---
name: assistant-observability
description: "Designs, audits and checks observability for services and offline products such as desktop and mobile apps, games, scheduled jobs and devices: user-facing signals, SLOs, logs, crash reporting, performance budgets, alert rules, dashboards and runbooks. Use when adding monitoring or crash reporting, choosing what to alert on, fixing noisy or missing alerts, or preparing a product for production. Not for diagnosing a specific failure (assistant-debugging), users hurt now (assistant-incident) or one release's watch (assistant-release)."
---

# Observability

## Shared operating guidance

Load [the common outcome guidance and shared stagnation policy](references/operating-guidance.md) for this activity. Keep specialist methods, authority and completion evidence below; single-pass work needs no progress artifact.


Decide what to measure and when to wake someone, so problems are found by a
signal before a user reports them. The person may never have set up
monitoring: you bring the method, read what the session can reach, propose
numbers with a plain reason, and ask only for what the person must decide.

Three modes:

- **Design**: choose signals, targets, alerts, instrumentation and runbooks for
  a product or a new part of one.
- **Audit**: sort an existing alert set into keep, ticket, dashboard, delete or
  merge, and name what nothing watches.
- **Check-up**: read the signals the project already has and report what
  moved, what went silent and what has no signal.

Diagnosing one failure is assistant-debugging's job, including adding a
temporary log to find a cause; running a live outage is assistant-incident's;
watching one release is assistant-release's; auditing a test suite is
assistant-ci-audit's; exploring a running UI is assistant-ui-qa's. This skill
designs the signals those skills read.

## Design mode

### 1. Classify the product first

Name the product's shape or shapes, say how you know (the code, the project
files, the person's words), and use only the matching rows. A product with
several shapes, such as a single-player game with an online leaderboard, gets
each shape's signals, named per part. If no row fits (a CLI tool, a static
site, a browser extension), say so, use the closest row and name what
differs, or ask the person.

| Shape | Signals | What "alert" means |
|---|---|---|
| Online service or API | Per user journey, the four golden signals: latency, traffic, errors, saturation; an SLO | A burn-rate page or ticket (step 5) |
| Connected client (mobile, desktop or web app with a network) | Crash-free users or sessions, crash and hang rate by version, startup time; usage events, opt-in by default, queued until online | A new version's crash rate clearly above the previous version's during a phased rollout; a crash reporter's velocity or regression alert |
| Fully offline desktop app | Rotating local logs, an "export logs" action for support, crash dumps the user can attach, the version in every log and report | A support report or store review; no automatic alert. The automated part is before release: tests that fail when logging or crash capture breaks |
| Offline single-player game | Frame time, load time, memory and crash rate in QA and playtest builds; crash reports when online, opt-in by default | A performance budget broken in a test build (CI fails), a crash spike in reports, or reviews |
| Scheduled job or pipeline | A heartbeat on each successful run, run duration, items processed and failed | No heartbeat within the expected interval plus a grace period; failed items above zero for a job that must be complete |
| Library or package | Nothing leaves the host process: clear errors returned or raised to the caller, an optional logging hook the host app wires up, documented diagnostic flags | Nothing in the library; the host app's signals catch it. Issue reports and download-by-version counts are the feedback |
| Device or firmware | Health beacons, reboot and watchdog counts, OTA success rate, battery or memory where relevant | Fleet error or reboot rate above the previous firmware's |

Example tools, only when the project has none: OpenTelemetry, Prometheus and
Grafana or Application Insights for services; Firebase Crashlytics, Sentry and
the store consoles for clients; Windows Error Reporting and local log files for
offline desktop apps; the engine's profiler and a crash reporter such as
Backtrace for games; a ping service or a metric-absence rule for jobs; vendor
IoT dashboards or an MQTT topic for devices. Hardware with no firmware gets
prose only: field-failure reports go to assistant-issue-triage.

### 2. Inventory what exists

Read what the session can reach: logging and metrics setup in code,
crash-reporter configuration, alert rules and dashboards kept in the
repository, a monitoring connector, CI jobs. List each with how you know it.
Name every source you could not read and never assume it is empty. Extend
what the project already runs before proposing a new tool.

### 3. Start from what users feel, and start small

Name the most important user journeys, at most three to start ("sign in",
"save the game", "checkout"), and for each the signal that shows a user
succeeding or failing: the service level indicator (SLI). A first plan has
about three signals and one SLO, whose two page tiers count as one page,
not fifty dashboards.

Alert on symptoms, what is broken for users. Causes (CPU, memory, queue
depth, disk) go to dashboards for diagnosis. Keep a cause alert only when it
predicts user harm with time to act, such as a disk that will be full within
hours.

### 4. Agree an SLO with the person (online services only)

Propose a target from the stakes and state its error budget in plain time:
"99.9% of checkouts succeed over 30 days allows about 43 minutes of total
failure a month." Never propose a target above what the journey's
dependencies give. The person confirms or changes the target before any
alert rule built on it is handed on; until then mark it "proposed". Pages
built on a proposed target are listed as proposed, are not counted as ready,
and the plan's next step is the confirmation question.

### 5. Pages and tickets

Only a page (wakes someone now) or a ticket (handled within days, not now) gets a
human to act; everything else is a dashboard. For an SLO, start from these
three tiers, shown for 99.9% over a 30-day period and scaled to the
confirmed target (a different period changes the burn rates):

| Budget used | Long window | Short window | Burn rate | Action |
|---|---|---|---|---|
| 2% | 1 hour | 5 minutes | 14.4 | Page |
| 5% | 6 hours | 30 minutes | 6 | Page |
| 10% | 3 days | 6 hours | 1 | Ticket |

Burn rate is how many times faster than allowed the budget is being spent.
Each rule fires only when both windows are over the rate, so it stops soon
after the problem stops. When the fast page fires, suppress the slower page
for the same SLO, so one outage pages once. Below about a 93% target the 14.4
page can never fire (it would need more than 100% errors); use the 6x page
and the ticket tier instead.

**Low traffic.** Before choosing burn-rate pages, get a rough
requests-per-hour figure for the journey from its metrics or logs, or ask the
person; with no data, treat it as low traffic. When one failed request would
push both windows of the fast-burn rule over its rate (for 99.9%, 69 or fewer
requests in the 1-hour window, since 1 in 69 is 1.45%, above 14.4 x 0.1%),
burn-rate pages fire on single failures. Then use, in this order and saying
which: a synthetic probe of the journey, grouping small services that fail
together, longer windows, or tickets only.

For the other shapes, the "alert" is the step 1 row. Store thresholds, such as
Android vitals' bad-behaviour bar of a 1.09% user-perceived crash rate and a
0.47% user-perceived ANR rate (checked 2026-12-13; recheck the store's page before quoting
them), are an outside bar the store applies, not the project's target. Say where each page goes and in which hours; one person on call is
normal.

### 6. Test every page

Each page, proposed or existing, must pass all five questions (the passing
answer is in brackets):

1. Does it detect an otherwise undetected condition that is urgent,
   actionable and user-visible now or soon? (yes)
2. Could it ever be ignored as benign? (no)
3. Does it definitely mean users are hurt? (yes; a cause alert kept under
   step 3 passes when it predicts that harm)
4. Can someone act on it? (yes)
5. Is someone else already paged for the same issue? (no)

A page that fails becomes a ticket or a dashboard, or is deleted. Say which
and why.

### 7. One runbook per page

Each page has a runbook: what it means for users, the first three checks, the
safe mitigations (a rollback planned with assistant-release, a feature flag, a
restart), when it becomes an incident (hand to assistant-incident), and who to
escalate to. A page without a runbook is incomplete, never done.

### 8. Instrumentation

Name what to add and where, in the project's stack: OpenTelemetry where the
stack has a supported SDK, otherwise the library the project already uses.

- Logs are structured, carry a request or interaction id (never the session
  token; hash it if sessions must be linked) and the app
  version, and record validation failures, sign-in successes and failures,
  permission and session failures,
  application errors, and start-ups and shut-downs where they apply.
- Metric labels never carry unbounded values such as user ids or URLs with
  ids; each new value creates a new series and the cost grows without limit.
- Offline apps: rotating local logs with a size cap, an export action, crash
  capture with symbols kept for every shipped build.
- Games: frame-time, load-time and memory budgets checked by automated tests
  on a named test build and target hardware class, so CI fails when a budget
  breaks.
- Scheduled jobs: a heartbeat after each successful run.
- Libraries: errors and a logging hook, never telemetry.

### 9. Keep signals safe and private

Logs and telemetry never record passwords, session identifiers, access
tokens, connection strings, keys, payment data or sensitive personal data;
say how each is masked or left out. Data that leaves an offline or client
product is opt-in by default; the person may choose otherwise where the
product's stores and jurisdiction allow it. It is disclosed as the stores
require (store privacy labels cover crash, performance and diagnostic data
collected on an ongoing basis) and limited to what the signal needs. Name the
disclosure the stores ask for; give no legal advice.
Hand a plan that would send personal data off the device, or logs that may
already contain secrets, to assistant-security.

### 10. Prove each alert and budget

Before calling a page, ticket or CI budget ready, make it fire once: a
deliberate fault in a test environment, a replay of past data against the
rule, or a test build that breaks the budget. assistant-verification chooses
the proof; a proof kept as a repository test goes through assistant-workflow.
A fault injected into any deployed environment, shared test environments
included, and a test that would notify a real person or touch production go
on the card (step 13). Report an alert that never fired as
"not proven", never as working.

## Audit mode

Given an existing alert set (rule files, a monitoring connector, or a pasted
list with its history), give each alert one verdict: `keep page`,
`to ticket`, `to dashboard`, `delete`, or `merge` with a named alert. Use the
five questions (step 6) and the history you can read: how often it fired and
how often someone acted. Report the load against a common on-call bar of at
most two paging events per 12-hour shift and one alert per incident (this
assumes a rotation; for one person on call, aim lower). List
the user journeys with no page at all: a missing alert matters as much as a
noisy one. Name each source you could not read (alert history, a tool, a
connector); its counts are unknown, never zero. The changes are a plan,
handed on as steps 12 and 13 say.

## Check-up mode

For "how are we doing" or a scheduled pass, read what the session can reach:
crash-free rate by version, error-budget burn, alert history, CI budget
results, heartbeat gaps, store reviews that mention crashes or slowness.
Report what moved since the last stated baseline, which signals went silent,
and which journeys have no signal. Name each source you could not read: its
values are unknown, never zero, and the line says so. With no baseline, a
first run records one in the report (its values and date) for the person or
the scheduled task to supply next time, says "no baseline" in the one-line
state, and reports nothing as moved; a
baseline kept as a tracked file goes through assistant-workflow. A trend that
shows users hurt now goes to assistant-incident first: its line comes above
the check-up line, before the rest of the report. Set up no schedule
yourself; a scheduled pass where the host supports one is one run of this
mode.

## Authority

### 11. Reading needs no approval

Reading code, configuration, dashboards, alert history and crash reports
through the session's access needs no approval.

### 12. Repository changes go through assistant-workflow

Every tracked file change (instrumentation, alert rules or dashboards kept as
code, runbooks, CI budget tests) goes to assistant-workflow with the drafted
text, so it gets a plan, verification and review. Do not edit those files
from this skill.

### 13. Live tool changes need one card per plan

Every change in a live monitoring or crash-reporting tool (an alert, a
threshold, a notification route, a dashboard), every change to who gets
notified, every fault injected into a deployed environment, and every test
that notifies a real person or touches production stops for the person with the shared decision card
([Decision stops](references/operating-guidance.md#decision-stops)). One card
per plan lists each change, its threshold and where it notifies, and each
such test with who or what it reaches. A change
not on the card, or a changed threshold, needs a new card. Without write
access, the card's options become the steps the person takes, and the
configuration is given ready to paste.

## Output shape

When a decision card is pending, the card's ask comes first, as the shared
decision-stop rule requires. When a check-up finds users hurt now, the
hand-off to assistant-incident comes first, then the check-up line.
Otherwise open with one line:

- Design: `Observability plan: <product> (<shapes>). Pages: <n>, tickets: <m>, CI budgets: <b>, proven: <k> of <n+m+b>. Next: <one step>.`
- Audit: `Alert audit: <n> alerts. Keep <a>, to ticket <t>, to dashboard <d>, delete <x>, merge <g>. Uncovered journeys: <u>.`
- Check-up: `Check-up <date>: <one-line state>. Moved: <n> signals. Silent: <s>. Unknown: <u> sources. Next: <one step>.`

For design, then: the shapes and how you know them; the journeys and their
signals; the SLO and its budget in plain time, or "proposed"; each page and
ticket with its threshold explained in one line and whether it is proven; the
runbooks; instrumentation; privacy; what you could not read. Give each term
(SLI, SLO, error budget, burn rate, page, ticket, heartbeat, performance
budget) a one-line explanation at its first use.

## Handoffs

- In: a request to add monitoring, logging, crash reporting or alerts, or to
  fix noisy or missing ones; from assistant-release when a watch has nothing
  to watch; from assistant-incident for detect actions; from
  assistant-issue-triage when a serious bug was found by a user rather than by
  any signal; from the signal sentinel in assistant-workflow.
- Out: assistant-workflow for every repository change; assistant-verification
  to prove alerts and budgets fire; assistant-release for canary signals,
  watch thresholds and runbook mitigations; assistant-incident through
  runbooks and for users hurt now; assistant-security for personal data or
  secrets in signals; assistant-issue-triage for hardware field-failure
  reports.
