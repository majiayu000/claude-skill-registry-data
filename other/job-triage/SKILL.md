---
name: job-triage
description: Triage vacancies from every source — the onetap.work feed and LinkedIn — against the candidate's calibrated criteria. Collects new postings, reads each full description, and records SAVED or NOT_INTERESTED with a reason. Use whenever the user asks to check, filter, review or sort through job postings, to pull jobs from LinkedIn, or to re-check earlier decisions — including a one-off question about whether a single posting fits, and whenever the candidate corrects a verdict.
---

# Job triage

Sort vacancies into `SAVED` and `NOT_INTERESTED` the way the candidate would,
and record why.

Read `gates.md` in this skill directory and the candidate's `data/criteria.md`
before making any verdict. `gates.md` is how a vacancy is judged;
`criteria.md` holds the candidate's rules, the precedents, and the reasoning
behind both. `data/` at the repo root is the candidate's private data repo (a
clone or a symlink); when it is missing, run the `setup` skill. This
file is the procedure.

**One judgement, many sources.** `criteria.md` decides regardless of where a
posting came from. What differs per source is only how vacancies are fetched
and how a verdict is recorded, and `triage.mts` absorbs both so the middle of
the run — reading and judging — is identical.

| Source | Fetched with | "Already judged" is tracked by | Verdict written with |
|---|---|---|---|
| onetap.work | `search_vacancies` (MCP) | server-side application status | `bulk_update_applications` |
| LinkedIn | `lib/linkedin.mts` | `linkedin/ledger.json` | `sources/linkedin-actions.mts` + `create_custom_vacancy` + ledger |

A LinkedIn verdict lands in **three** places, and all three matter:

| Verdict | On LinkedIn | On onetap | In the ledger |
|---|---|---|---|
| `SAVED` | bookmarked | `create_custom_vacancy` | recorded |
| `NOT_INTERESTED` | nothing by default — **dismissed only if the candidate asks** | nothing | recorded |
| `UNDECIDED` | nothing | nothing | nothing — it resurfaces next run |
| `UNREADABLE` | nothing — the posting is already gone | nothing | recorded |

LinkedIn has no pipeline of its own, so survivors are written into onetap as
custom vacancies and live in the normal pipeline from then on.

Dismissing a rejection is what keeps the candidate's own LinkedIn feed usable —
the ledger only stops *this script* from re-reading it, not LinkedIn from
re-showing it. But dismissing is **off by default and never assumed**. A sweep
rejects thousands (2882 of 3039 on 2026-09-12), each dismissal is a write on
the real account sent one at a time with its pause, and the candidate decided
on 2026-09-12 that this is theirs to approve per run. Ask, and pass
`--dismiss-rejections` only on a yes.

## Running one source, or all of them

Sources are independent. Run whichever you want — the steps are the same, you
just pass fewer flags.

```bash
S=.claude/skills/job-triage
node $S/triage.mts sources          # what exists, its state, its filters
```

**LinkedIn only:**

```bash
node $S/triage.mts collect-status          # step 1: is a run there already?
node $S/triage.mts collect --source linkedin --workers 2   # returns at once
node $S/triage.mts batch --linkedin -o /tmp/batch.json      # once it is done
node lib/check.mts cluster --batch /tmp/batch.json -o /tmp/batch.clustered.json
# ... judge, then check the keepers against the pipeline ...
node $S/triage.mts route /tmp/verdicts.checked.json --batch /tmp/batch.clustered.json
```

**onetap only:** keep **every page** of the `search_vacancies` response (follow
`nextCursor` to the end — see step 1), then pass them all, each later page with
the cursor that fetched it:

```bash
node $S/triage.mts batch --onetap /path/page1.txt '<cursor>=/path/page2.txt' ... -o /tmp/batch.json
```

**Both:** pass both flags to `batch`. Prefer it for a full sweep — the two
feeds overlap heavily, and clustering only collapses copies that are in the
same batch.

`route` dispatches on each verdict's `ref`, so a mixed verdicts file needs no
flags. To write one source's verdicts at a time — say, the onetap updates now
and the LinkedIn creates after checking them — add `--only onetap` or
`--only linkedin`.

## How the filters differ

The two sources store their search in completely different places, and this
trips people up.

| | onetap.work | LinkedIn |
|---|---|---|
| Where the filter lives | server-side, on the account | `linkedin/filters.json`, in this repo |
| How it is applied | `search_vacancies` with `useSavedFilters: true` | params on each request |
| How to change it | `update_my_filters`, after confirmation | edit the file, or `sync-filters` |
| Shape | one structured query | a **matrix** of many queries |
| What it filters on | structured metadata onetap parsed | mostly full-text keyword search |

**onetap** has a real saved search: categories, keywords, three workplace groups
each with their own cities and countries, experience levels, employment types,
company size, date posted. Pass `useSavedFilters: true` rather than
transcribing it — a forgotten per-workplace `cities` silently returns worldwide
results.

**LinkedIn has no saved search at all** on the guest API. Job Alerts exist but
live behind a login. So `linkedin/filters.json` *is* the saved filter,
kept in the repo instead of on an account.

### Keep it in sync with onetap

onetap is the source of truth for what the candidate is looking for:

```bash
# save get_my_filters output to /tmp/onetap-filters.json first
node lib/linkedin.mts sync-filters /tmp/onetap-filters.json --dry-run
node lib/linkedin.mts sync-filters /tmp/onetap-filters.json
```

It copies over the keywords, the three workplace groups with their cities and
countries, and the date window. It deliberately does **not** copy categories
(LinkedIn has no equivalent), experience levels (its filter is unreliable), or
green/red words — those are judgement, and judgement lives in `criteria.md`.

It also leaves out every keyword listed under `exclude_keywords` in
`filters.json`, even while onetap still has it. onetap matches structured data
and LinkedIn only full text, so a keyword can earn its place in one and not the
other. Each entry records the measurement behind it: on 2026-09-10 `front-end`
(1 posting no other keyword found — a duplicate of `Frontend`) and `Tailwind`
(9 such postings, none kept, 58% not development at all) were dropped.
Re-measure before adding one — per keyword, count the postings no other
keyword found and how many of those were kept.

### Why it is a matrix

LinkedIn has one location box and one workplace toggle, so it cannot express
what onetap expresses in a single query:

> remote anywhere in one country **OR** hybrid/onsite in two named cities

So the search is a cross product — every keyword × every location group × every
time window — and each cell is fired as its own request. The union of their
results is the feed. 7 keywords × 3 location groups is 21 queries; check the
expansion before spending them:

```bash
node lib/linkedin.mts search --dry-run
```

Narrow a run with `--location remote-poland`, `--keyword React`, or
`--max-pages`, all repeatable.

### Pagination: every query runs to the end

The endpoint serves 10 cards a page and reports no total, so a result set is
finished only when it says so — with a 0-card page. Every page before that
comes back full. There is **no page cap**, and adding one back is a mistake
that hides most of the feed. Measured 2026-09-10, run to the end:

| Query | Postings | Pages | A 3-page cap saw |
|---|---|---|---|
| `React` / Warsaw / 14d | 68 | 9 | 28 |
| `Typescript` / Poland / 14d | 402 | 45 | 28 |

The old `maxPages: 3` default read like a page limit but was really a silent
93% truncation on the broad queries. `--max-pages` still exists for cheap
sampling while iterating; do not use it for a real sweep.

That made a full uncapped 14-day sweep of the original 27 queries roughly
**600–900 search requests** at ~1.75s each — on the order of 20–30 minutes before a single
description is fetched. Run `--dry-run` first, and prefer narrowing by
`--keyword` / `--location` over capping pages when a full sweep is too much.

Because the sample drifts between requests, a page can re-serve cards already
held without the set being exhausted. One such page is pushed through; two in
a row ends the query (`STALL_PAGES` in `linkedin.mts`).

### What actually works, measured 2026-09-10

The endpoint returns a **shifting sample**, not a stable list: the same query
twice, 50 cards each, shared only 27 of ~47 results. That drift is the control
any filter claim has to beat, so comparing result sets alone proves nothing.

- **`keywords` works** — the endpoint is search-driven. This is the main lever.
- **`geoId` works, precisely.** `105076658` returned 30/30 postings in Warsaw;
  `106191263` returned only Pomorskie. A plain `location` string is just as
  good where no geoId is known — `"Gdansk, Poland"` gave 20/20 in the tri-city.
- **`f_TPR` works.** With `r86400` every result was posted today or yesterday;
  with `r1209600` the oldest was 14 days out and nothing fell outside the
  window; without it the same pages reached back to 2025-06-30.
- **`f_WT` is ignored — proven, not assumed.** `f_WT=2` (remote) and `f_WT=1`
  (on-site) are mutually exclusive, yet over 50 cards each they shared 30
  results, *more* overlap than the control run.
- **`f_E` is unreliable** (`f_E=4` returns `Not Applicable` and `Associate`),
  and **`f_JT` is unproven**.

So the real levers are **keywords + geoId/location + `f_TPR`**. Everything else
stays wide and `criteria.md` filters from the description body.

`workplace` in the config is therefore **declared intent, not a filter**. It
records which onetap workplace group a location group came from and rides along
on every posting as `expected_workplace`, so the judge knows what the query was
aiming at. Because the guest backend ignores it, two location groups differing
*only* by workplace are collapsed into one request rather than fired twice —
and a `voyager` backend, which does honour it, would send them separately.

**`expected_workplace` is not evidence.** A posting found by the `remote-poland`
cell has not been confirmed remote by anyone; Gate 3 still reads the location
out of the body.

## Procedure

**The scripts are the only way a verdict is written, whatever the batch size.**
Five vacancies go through the same steps as five thousand: `triage.mts batch`,
`check.mts cluster`, judging, `check.mts match`, then `triage.mts route`, and the
writes are exactly the calls `route` prints. Never call
`bulk_update_applications`, `update_application_status` or
`create_custom_vacancy` with verdicts that did not come out of `route`, and
never check the pipeline by reading `get_my_applications` yourself instead of
running `match`. Judging stays yours; the scripts only carry what is around
it. `match` runs even when nothing was saved: it also checks the `UNDECIDED`
items, and expands the collapsed copies. A by-eye pipeline check compares titles, and a re-listed job comes back
under a new title, so only `match`, which compares descriptions, catches it.
`route` is also what refuses a non-final verdict or a placeholder note.

### 0. Ask the window and how hard to parallelise

Before collecting, run `triage.mts collect-status` (step 1, LinkedIn): a run
that is going, finished but not judged, or interrupted comes first, and asks
none of these questions. Otherwise ask the candidate — one `AskUserQuestion`
call, only the questions that apply to this run's sources:

0. **LinkedIn window.** Read it first: `node lib/linkedin.mts ledger`
   gives `last_judged_at` (the last run) and `default_window`. Offer
   **"since the last run (N days, from DD.MM)" (recommended)** — no flag, the
   default — then **7 days** (`--max-age-days 7`) and a number of their own.
   When the default is capped at the configured window (`origin` starts with
   `config:` and the last run is older than that window), say so: it does not
   reach back to the last run either. When the candidate's pick is shorter than
   the time since the last run, name the dates it leaves out in the question
   itself ("7 days skips 10.11–04.12; nothing from those dates will be
   collected"), so they choose with the full picture.
1. **Description fetches** (LinkedIn): 1, 2 (recommended) or 3 workers →
   `--workers` in step 1. Reads send no cookies, so the account is never
   exposed; but the IP is the one the candidate's browser uses, and LinkedIn
   throttles bursts. On a 429 every worker backs off together, and the code
   caps it at 4 whatever is asked. On 2026-09-10 one worker took 29 minutes
   for 463 descriptions, with one timeout and no 429s.
2. **Judging**: 5 agents on Sonnet (recommended), 3 agents on Sonnet, or
   sequentially yourself → "Judging in parallel" under step 5. Name the model in
   the options, so the answer settles it too. Read sequentially, 375 postings
   took 35 minutes on 2026-09-10. Agents cut the wall-clock; the extra cost is
   each one reading `criteria.md` on top of its share of the postings.
3. **Dismiss the rejections on LinkedIn at the end?** Default **no**, and say
   so when asking. A yes is one write per rejected posting — 2882 of them on
   2026-09-12 — each sent on its own with a pause. Declining loses nothing: the
   ledger already stops this script from re-reading them, and they can be
   dismissed in a later pass. Only a yes earns `--dismiss-rejections` in step 8.

If the candidate already said how in this request, use that and do not ask.

**Writes are never parallelised**, whatever the answers: save and dismiss on
LinkedIn stay one call at a time with their pause. That is the candidate's
decision (2026-09-10) — a burst of writes is what would put the account at
risk.

### 1. Collect

**onetap.** Call `get_my_filters`, then `search_vacancies` with
`useSavedFilters: true` and `applicationStatus: "NONE"`. Prefer
`useSavedFilters` over transcribing the fields by hand — a forgotten
per-workplace `cities` / `countries` silently returns worldwide results.
Keep each page's saved file for `batch`, along with the cursor that fetched it.

A small response comes back inline instead of as a saved file. Then write it
to a page file of its own with `Write` **verbatim**: every vacancy, every field,
the full `descriptionText`. Never shorten, summarise or drop the intro and
benefits paragraphs: `check.mts cluster` and `match` decide duplicates on the
description text, and a trimmed copy hides a re-listed job.

**Page to the end, and never trust `total`.** A response carries `total`,
`maxExactCount` and `nextCursor`. `total` is **capped** at `maxExactCount`
(100), so `total: 100` means "100 or more", not "100". On 2026-10-01 that was
read as the whole feed: page 1 was judged and reported as "100 new" while page 2
held 90 more, and the candidate had to catch it. The feed is finished only when
`nextCursor` is absent. Use `limit: 100`, pass each `nextCursor` back as
`cursor` unchanged, and stop only when a response has none. Responses this size
are saved by the harness to a `tool-results/*.txt` file. Never read them by eye
or merge them by hand: pass every page to step 2's `batch`, the first as a bare
path and every later one as `'<cursor>=<path>'`, the cursor copied verbatim from
the call that fetched that page:

```bash
node $S/triage.mts batch --onetap /path/page1.txt '<cursor>=/path/page2.txt' '<cursor>=/path/page3.txt' -o /tmp/batch.json
```

It reads them in any order, keeps a posting that moved between pages once, and
**refuses** unless they chain from the first page to one with no `nextCursor`,
naming the gap.

Report the real count it prints ("190 new over 2 pages"), never the `total`.

**LinkedIn.** No login, no cookies — `lib/linkedin.mts` uses LinkedIn's
public `jobs-guest` endpoints. (Only the *writes* in step 5 need a session.)

A collect runs an hour or more, so it lives on its own: it is a separate
process, not a task of this session, and its whole state sits in
`data/cache/linkedin-collect/` (git-ignored): the snapshot `linkedin.json`,
the checkpoint `state.json` + `jobs.jsonl`, `collect.log` and `status.json`.
Closing Claude or the terminal does not end it. **Always start with the
status**, before step 0's questions and before starting anything:

```bash
node $S/triage.mts collect-status          # --json for the same, as data
```

It says the state, how far the run got (query N of M, postings new and
fetched, how many are not judged yet), the time elapsed with a rough estimate
of what is left, the window and any gap, and ends with the commands to run
next. Go by the state:

- **`running`** — tell the candidate how far it is and roughly how long is
  left. Do not start another (`collect` would only print this status again).
  The snapshot is valid at any moment: `batch --linkedin` it and judge what is
  in while the rest comes in. Put a watcher on it (below) if this session has
  none yet.
- **`done`** with postings not yet judged — judge them first, however old the
  run is: `batch --linkedin`, then the usual steps. `collect` refuses to start
  over them (`--fresh` would throw them away — only on the candidate's say-so).
- **`done`** with nothing left to judge, or **`none`** — ask step 0's
  questions and start a new run. The new run clears the folder itself and
  keeps the last log once, as `collect.log.1`.
- **`stopped`** (by hand), **`no_network`**, **`crashed`** or **`vanished`**
  (the process is gone with no recorded end: a reboot, a `kill -9`) — carry it
  on: `collect --source linkedin` **with no flags** resumes it with the flags
  it was started with. For `crashed` the status shows the end of the log: read
  it before resuming. `--fresh` throws the run away and starts over.

Starting a run:

```bash
node $S/triage.mts collect --source linkedin --workers 2
```

It returns at once with `{"started": "new" | "resume", "pid": …}`; the run
goes on in the background, kept awake by `caffeinate -i` (macOS) or
`systemd-inhibit` (Linux) where there is one — the status says when there is
none. Then, in this session, **always set a watcher**: one background task
that waits for that pid to end and wakes you, for example

```bash
while kill -0 <pid> 2>/dev/null; do sleep 60; done; node $S/triage.mts collect-status
```

and go on with other work (onetap, judging the snapshot). When it fires, read
the status and carry on from the state it names. The candidate gets one
desktop notification when the run ends or stops (`osascript` /
`notify-send`); that is for the person only — you learn of the end through
the watcher, or in a new session through `collect-status`. Nothing restarts a
run by itself after a reboot or a stop: the next `collect` or the agent does.

Add `--max-age-days N` when the candidate picked N days in step 0; with no
flag the window runs since the last run. Either way the window is applied at
LinkedIn itself:

- **`--max-age-days N`** sends LinkedIn `f_TPR` of N+1 days and drops, on top,
  any card dated before midnight N days ago (LinkedIn occasionally slips an
  older one in). The extra day is because `f_TPR` counts seconds back from now
  and the cutoff counts from midnight; without it the boundary day is cut short.
- **No flag** is `--max-age-days` of the days since the latest `judged_at` in
  `linkedin/ledger.json`, but never wider than the window in
  `linkedin/filters.json` (`defaults.timePosted`, 30 days today, synced from
  onetap). An empty ledger, or a last run older than that, uses the configured
  window as it is. A run that stopped before anything was judged leaves no
  mark, so the next window is wider, not narrower.
- The window is settled when the run starts and kept in the checkpoint: a
  resumed run collects the same window, however much was judged in between.
- **A gap warning.** When the window starts after the last run — an explicit
  one shorter than the time since, or the default capped at the configured
  window — the log
  prints `WARNING: the window leaves a gap…` with the dates, the status shows
  it, and the snapshot carries `window_gap: {from, to}`. The run goes on — the
  choice was the candidate's — but the gap goes in the report (step 10).

`--dry-run` on `lib/linkedin.mts search` shows the `f_TPR` each query will
send before anything is spent.

That runs search and fetch **interleaved**: each query's new postings are
fetched as soon as that query is searched. `--workers` is the answer from
step 0 (default 1, capped at 4). It parallelises the description fetches only;
the search itself stays one request at a time.

**A run can be stopped at any point and loses nothing.** A full 14-day sweep
was 4283 postings, ~3800 new, on 2026-09-11 — an hour or more; a 30-day one
on 2026-12-12 ran over two hours — so this is built in, not an afterthought:

- The snapshot `linkedin.json` is rewritten after every query and every 25
  descriptions. At any moment it is a valid file of complete, judgeable
  records: `"complete"`, `queries_done`/`queries_total`, `queries_pending` and
  `not_yet_fetched` say how far it got. `batch --linkedin` takes it with no
  path.
- The checkpoint is `state.json` after every search page and `jobs.jsonl` a
  line per description.
- **`kill -INT <pid>`** (the status prints it) finishes the requests in
  flight, writes the snapshot with `"complete": false` and records `stopped`.
  A second one aborts at once; even a `kill -9` loses only the request in
  flight.
- **The network.** A failure below HTTP (DNS, refused, reset, timeout) does
  not end the run: the request is retried with growing pauses, ten minutes in
  all, and the run carries on from the same request. Past that it stops as if
  by hand and records `no_network`. HTTP answers are not network failures:
  429 and 5xx are retried four times as before.
- **`collect` again resumes**, with the flags the run started with: finished
  queries are not searched again, fetched postings are not fetched again.
  Other flags are refused, with the way out (no flags, or `--fresh`).
  `--since-days` is the exception — see "Cutting down a run under way" below.
- Postings judged into the ledger off an earlier snapshot are left out of the
  output on resume (`judged_since_snapshot` counts them), so nothing is judged
  twice.

Progress goes to `collect.log` — a line per page, a summary per query
(`[7/21] … done: 68 postings, 12 new | so far 340 seen, 120 new, 118 fetched |
9m14s | snapshot -> …`), and per description a percentage, the unreadable
count and an ETA. `collect-status` sums it up; read the log only for detail.
`--foreground` runs the collect in the current process instead, for debugging.

**Rare: a window to the hour.** For an ask like "published since Saturday
14:00", `--since-days X` sends LinkedIn an exact `f_TPR` of X days (fractional
ok) and applies no date cutoff. With `--max-age-days` as well, `f_TPR` comes
from `--since-days` and the cutoff from `--max-age-days`.

```bash
node $S/triage.mts collect --source linkedin --since-days 2.5 --workers 2
```

**Cutting down a run under way.** A run that is taking too long can be
narrowed without losing anything: stop it (`kill -INT <pid>`), wait for
`collect-status` to say `stopped`, then run `collect` with only a narrower
`--since-days`. The checkpoint is
accepted — `--since-days` is not part of its fingerprint — queries already
searched and descriptions already fetched are kept, the query that was cut off
carries on from its page in the new window, and the rest run with it. The cutoff stays the one
the run started with. Measured 2026-12-12: a 30-day window collected for a
7-day ask threw away 1035 of 1917 cards as too old; restarted with
`--since-days 7`, none were.

The two halves also exist separately, when you want to inspect the search
before spending the fetches. They are neither checkpointed nor resumable —
prefer `collect` for a real run:

```bash
node lib/linkedin.mts search --max-age-days 7 > /tmp/li-search.json
node lib/linkedin.mts fetch --from-search /tmp/li-search.json --workers 2 > /tmp/linkedin.json
```

`search` drops everything already in the ledger, and deduplicates across matrix
cells — a posting found by three queries is one record, with `found_by` naming
all three. Narrow a run with `--location`, `--keyword` or `--query`, and check
the cost first with `--dry-run`.

**One LinkedIn run is not complete coverage.** The guest endpoint serves a
shifting sample, not a stable ordered list: two runs of the same query seconds
apart returned 19 and 17 cards with 9 postings the first never showed. A
posting can surface days after it went up. Run daily rather than weekly, and
trust `posted_at` over position.

### 2. Batch

```bash
node $S/triage.mts batch --onetap /path/page1.txt '<cursor>=/path/page2.txt' --linkedin -o /tmp/batch.json
```

This normalises both shapes into one record type. Everything that came back is
judged, including postings that look like each other, with one exception:
**gateways**. A onetap vacancy whose apply destination (`applyTarget.url`, from
the MCP) is on a host listed in `gateways.json` (today `jobleads.com`, whose
Apply is behind a paid Premium paywall) is moved out of `items` into
`gateway_skipped` before judging and before the duplicate check, so the copy of
the same job that has a real form is the one that survives. Nothing is lost
silently: each skip keeps its ref, host and reason, `batch` prints the count,
and `route` writes them as `ARCHIVED` with the note `gateway: <host>, skipped by
policy (<reason>)`. **Report the count and hosts to the candidate** in the run
report. A vacancy with no `applyTarget` (an older MCP answer) is never
filtered. To add a gateway, add an entry to `gateways.json`; the URL is used
for the filter only and is never shown to the user.

**Duplicates are not resolved here** — step 3 does that, on the evidence of the
full descriptions this step has just assembled.

### 3. Cluster the duplicates

```bash
node lib/check.mts cluster --batch /tmp/batch.json -o /tmp/batch.clustered.json
```

Roughly 10% of a batch is the same job twice. The aggregators return one
posting from Just Join IT, from Indeed and from the employer's own feed, and
none of the copies is in the pipeline yet, so nothing later catches them.

Judge `items` from the **clustered** file from here on. Each is the copy of its
job that carries the most information — measured, not assumed: of the real Company D
pair, only the Just Join IT copy stated the rate, and it won on that. The
primary absorbs what the others knew, and anything they disagreed about is
attached as `duplicates_disagree_on` for Gates 3 and 4 to see.

Nothing is discarded. A collapsed copy inherits its primary's verdict in step 7
and is written back to its own source, which is what stops the feed serving it
again.

Two buckets are deliberately **not** merged, and both need you rather than the
script:

- `suspected_duplicates` — same company, close but not conclusive. Judge them
  all, read them as a set, and if the gates land differently on two of them say
  why in the notes.
- `same_job_different_company` — two agencies advertising one end client's role.
  **Ask the candidate** which to go through; applying via both can sink both.
  Judge them separately until they answer.

Both are computed **before** any verdict exists, since clustering has to run
before judging to save the reads the merge tier above collapses. Neither band
merges anything, though — every member is still read and judged individually —
so what `cluster` reports here is raw and pre-verdict. On a real batch ~95%
ends up `NOT_INTERESTED`, and most of these groups turn out to be entirely
that: asking which agency to apply through, or flagging a "read as a set" note,
is moot for a job nobody wants. Step 7's `match` re-filters both bands once
every member has a verdict — report `suspected_duplicates_live` and
`same_job_different_company_live` from there, not the raw counts from here.

The full method, the measured thresholds and the reporting duties are in the
`applications-check` skill.

### 4. Read every description

This is the single most important step, and the one every wrong verdict has
failed. Work through `items` in the clustered batch and read `description` in full.

**Never judge from the title — or from `keywords`, or from any source's tags.**
On the calibration day, two roles with perfect titles hid Angular and Java in
the body. All seven wrong verdicts in the 2026-09-04 re-audit failed this way.
See Gate 0 in `gates.md`.

Per-source traps, all the same trap:

- **onetap `keywords`** are populated by the aggregator and routinely overstate
  a technology the body demotes to "podstawy" or drops entirely.
- **LinkedIn workplace tags** are unreliable — the `f_WT=2` "remote" filter
  returns plenty of on-site roles. Gate 3 reads the location
  out of the body. A posting tagged with a city whose body opens "Location: Remote"
  is remote.
- **LinkedIn seniority tags** are unreliable — `Not Applicable` is common and
  genuine senior roles are tagged `Associate`. Gate 6 reads the stated years out
  of the body.
- **LinkedIn salary** is absent from the guest view, so `salary` is null and
  `salary_hints` carries the money-looking lines from the description instead —
  often a day rate (`400–500 EUR/day` ≈ 8.4–10.5k EUR/month at ~21 working days).
  Normalise per Gate 4. A posting with no salary is not rejected on that basis.

Items marked `unreadable` were pulled or closed between search and fetch. Give
them verdict `UNREADABLE` so they stop coming back; never guess from the card.

### 5. Apply the gates

Gates 1–6 from `gates.md`, with the candidate's numbers from `criteria.md`, in order. The first failure ends the evaluation
and names the reason. While reading, hold on to the specific line that decides
it — the note needs it.

When a gate genuinely cannot be settled from the posting — `criteria.md` names
places it cannot settle, in its Location section, as exactly this — use verdict `UNDECIDED` with a
`question`. Undecided items are written nowhere, so they resurface on the next
run once the candidate has answered. Do not guess and do not silently reject.

#### Judging in parallel

When step 0 chose agents, split the clustered batch and hand the files out:

```bash
node $S/triage.mts chunk --batch /tmp/batch.clustered.json --agents 5 -o /tmp/chunks
```

That writes `chunk_000.txt`… of 15 postings each, rendered the way a judge
should read them — description in full, no aggregator keywords — and
`manifest.json`, which assigns the files to the agents, biggest first to the
least loaded so they finish together.

Spawn every agent in **one** message (Agent tool, `triage-judge`; it is listed
as `job-search-agent:triage-judge` when this repo is loaded as a plugin), one
per entry of `manifest.json` → `agents`. Pass only that entry's chunk list and
the directory (`out_dir` as `chunk` printed it): the brief and the output shape
are in `.claude/agents/triage-judge.md`. Pass no `model` — the agent's
frontmatter sets it.

Then merge and check what came back:

```bash
node $S/triage.mts merge --batch /tmp/batch.clustered.json --dir /tmp/chunks -o /tmp/verdicts.json
```

It **refuses** to write on a structural gap — a posting with no verdict, one
judged twice, a ref not in the batch, a save or rejection without a reason, an
`UNDECIDED` without a question. Re-run the agent on that chunk. A run that
stops before the whole batch is judged (the candidate asked for a number of
saves, or the budget ran out) passes `--partial`: the postings with no verdict are
listed under `unjudged` and come back next run, and every other check still
runs. Never cut the batch or skip the merge to get past a gap. It **warns**,
under `recheck`, about every rejection with no quote or with a quote that is
not in the posting — diacritics, dashes and case are folded first, so
text typed without diacritics still matches. Such a reason was paraphrased or invented:
re-read each of those postings yourself.

Then, before step 7, read these in full yourself, whatever the agents said:
every `SAVED`, every `UNDECIDED`, and every `recheck`. The agents settle the
rejections; the keepers and the questions are what the candidate acts on, and
there are few of them.

### 6. Write the verdicts

One verdicts file for the whole batch, whatever the source. It is not routed as
it stands — step 6 checks the keepers first and produces the file that is:

```json
[
 {"ref": "onetap:cmtsy...", "verdict": "NOT_INTERESTED",
  "reason": "Gate 1 - Framework X is the frontend: 'quoted requirement'. Team is 3 Framework X devs."},
 {"ref": "linkedin:4438943404", "verdict": "SAVED",
  "reason": "Node.js/TS backend, fully remote, 4+ years. No salary posted - ask the rate.",
  "keywords": ["Node.js","TypeScript","AWS"], "workplaceType": ["REMOTE"],
  "experienceLevels": ["SENIOR"], "employmentTypes": ["FULL_TIME"]},
 {"ref": "linkedin:4464096634", "verdict": "UNDECIDED",
  "question": "Company H, City X, perfect stack. The Location section lists City X as unresolved — accept or reject?"}
]
```

### 7. Check the keepers against the pipeline

Before anything is written, every `SAVED` verdict is checked against onetap's
application pipeline: a job already saved, applied to, or rejected earlier must
not enter it a second time.

Use the **`applications-check` skill**.
It reads this verdicts file, asks `get_my_applications` one query per company,
flips whatever is already tracked to `NOT_INTERESTED` with a note naming what
it duplicates, and writes `/tmp/verdicts.checked.json`. The same pass expands
step 3's clusters, so every collapsed copy leaves with a verdict of its own.

It also re-filters step 3's `suspected_duplicates` and
`same_job_different_company`, now that every member has a final verdict:
`suspected_duplicates_live` and `same_job_different_company_live` keep only
the groups with a surviving member, dropping the ones that turned out
entirely `NOT_INTERESTED`. Report from these, not from step 3's raw counts.

The match reads descriptions, not just titles, because re-listed jobs come back
under new titles. If it stops and lists tracked records with no readable
description, fetch them with `get_vacancy` and re-run with `--descriptions`.
A keeper that looks like a tracked record without being provably the same comes
back `UNDECIDED` under `ask_candidate`. Ask the candidate before routing.

Report every flip to the candidate. A keeper dropped silently is
indistinguishable from a keeper that never existed.

### 8. Route the verdicts

Route the **checked** file, not the raw one:

```bash
node $S/triage.mts route /tmp/verdicts.checked.json --batch /tmp/batch.clustered.json
```

That prints the exact arguments for each call:

- `onetap_bulk_update_applications` → one `bulk_update_applications` call, up to
  50 items. Never loop `update_application_status` over a page. Pass each
  `notes` **exactly as printed**: never shorten, reword or translate one. A
  duplicate's note names the record, its status, its date and what it matched
  on, and an audit months later has nothing else to tell a duplicate from a
  rejection by.
  The same list also carries the batch's `gateway_skipped` entries as
  `ARCHIVED` (`counts.gateway_archived` says how many); `cluster` passes that
  key through, so route the clustered batch.
- `linkedin_create_custom_vacancy` → one `create_custom_vacancy` per entry.
- `linkedin_actions` → the save/dismiss calls to make on LinkedIn itself,
  sent by `--apply-linkedin` (next section).
- `undecided` → report these to the user as questions.
- `onetap_unreadable` → onetap postings judged `UNREADABLE`. onetap has no such
  status (one in a `bulk_update_applications` call fails the whole call), so
  they are written nowhere and resurface next run; list them in the report.
- `dropped` → verdicts that are not `SAVED`, `NOT_INTERESTED` or `UNREADABLE`.
  They are written nowhere; fix the verdict file and route again.
- `withheld` → only with `--saved-only`, below.

**When the candidate asked only for saves** ("save me 50 jobs", not "triage the
feed"), add `--saved-only`. The calls then carry the keepers alone, every other
final verdict lands in `withheld`, gateway `ARCHIVED` entries included, and the
report lists them as not written: a rejection, a duplicate or a gateway skip is
a status the candidate did not ask to change, and the feed serves it again next
run. Never filter `route`'s output by hand to get the same effect. The LinkedIn
ledger still records every verdict, which is a local file and not a dismissal.

`route` exits non-zero, writing nothing, when a verdict it would write has an
empty note or a placeholder one (`placeholder`, `tbd`, `todo`, `undecided`,
`not a verdict`). An open question is `UNDECIDED` with a `question`, never a
final status with a stand-in note.

For a LinkedIn save, add to the verdict whatever the posting states —
`keywords`, `workplaceType`, `experienceLevels`, `employmentTypes`, `salary`,
`publishedAt`, and `cityIds` / `countryIds` / `categoryIds` sourced from
`get_my_filters` or `list_cities`. **Never guess an id.** A bare record is not
worth keeping months later. Title, company, link and description are filled in
from the batch by `route` — into the JSON, not into the call. You carry each
entry into `create_custom_vacancy` yourself, so copy `description` **verbatim**:
never summarise, trim or paraphrase it. The onetap record is the only copy the
candidate keeps once the LinkedIn posting expires, and it is what a tailored CV
is written from. On 2026-09-19 all 19 keepers went in as ~700-character
summaries headed "Summary of the posting (full text at the source link)" and had
to be restored by hand. If the budget will not stretch to the full texts, stop
and say so — do not shorten them to fit.

`link` is unique per user. A repeat answers `VACANCY_LINK_ALREADY_EXISTS` with
`payload.existingVacancyId` — never retry the create, call
`update_custom_vacancy` on that id instead.

#### Act on LinkedIn itself

`--apply-linkedin` bookmarks every `SAVED` job on LinkedIn itself. It leaves
the rejections alone:

```bash
# see the calls first — these are writes on a real account
node $S/triage.mts route /tmp/verdicts.checked.json --batch /tmp/batch.clustered.json \
        --apply-linkedin --dry-run

# keepers bookmarked, rejections untouched
node $S/triage.mts route /tmp/verdicts.checked.json --batch /tmp/batch.clustered.json --apply-linkedin
```

A verdict that only lives in this repo leaves the candidate's own LinkedIn feed
full of jobs already rejected, and `--dismiss-rejections` is what closes that
loop. **Never pass it unasked** — it is one write per rejection, and step 0's
third question is where the candidate answers. `route` reports how many were
held back as `linkedin_dismissals_withheld`, so the offer stays visible:

```bash
# only on an explicit yes
node $S/triage.mts route /tmp/verdicts.checked.json --batch /tmp/batch.clustered.json \
        --apply-linkedin --dismiss-rejections
```

This is the one part of the LinkedIn source that needs a **login**. Set the
session up once:

```bash
node $S/sources/linkedin-actions.mts check     # says who you are, changes nothing
```

If that fails, write `linkedin/session.json` (gitignored) from DevTools →
Application → Cookies on `linkedin.com` while logged in:

```json
{"li_at": "<li_at cookie>", "jsessionid": "ajax:<digits>"}
```

Both cookies are needed — `JSESSIONID` *is* the csrf token, so a session with
only `li_at` gets a 403. `$LINKEDIN_COOKIE` holding a whole `Cookie:` header
works too and wins over the file. The file is a credential: never print it,
never commit it.

Single jobs, outside a triage run:

```bash
A=$S/sources/linkedin-actions.mts
node $A dismiss 4443605886 4455410901   # "not interested", hides them from search
node $A undo-dismiss 4443605886         # the undo, when a verdict was wrong
node $A save 4455784336
node $A unsave 4455784336
```

**`undo-dismiss` is the repair tool.** When the candidate corrects a rejection,
undo the dismissal as well as fixing `criteria.md` and the ledger — otherwise
the job stays hidden on LinkedIn and the correction is invisible where it
matters.

Failures do not stop the run: each call is reported and the ones LinkedIn
accepted are stamped onto the ledger record as `linkedin_action`, so a failed
dismiss stays visible instead of looking done.

#### Then the ledger

Once the writes have gone through, commit the LinkedIn verdicts to the ledger.
The ledger is written only by `route --write-ledger` or `linkedin.mts record`,
never by hand:

```bash
node $S/triage.mts route /tmp/verdicts.checked.json --batch /tmp/batch.clustered.json \
        --apply-linkedin --write-ledger
```

Do this last, and always — it is what makes the next run cheap. Rejections are
recorded in the ledger and deliberately **not** pushed to onetap: several
hundred rejections a week would cost a create call each and bury the real
applications. Unless the candidate asked for the dismissals, the ledger is
their **only** record, which is exactly why this step is not optional.

### 9. Notes discipline

Every status change gets a note in English naming the gate and quoting the
disqualifying line. Skipping this is expensive: 235 of the 245 September
rejections had no note, so all of them had to be re-read from scratch to audit
the batch.

```
Gate 1 — Angular is the frontend: "Współtworzenie frontendu w Angular,
w zależności od potrzeb projektu". Team is 3 Angular devs.
```

For a save that carries a caveat, say so — the caveat is what makes the
shortlist useful later:

```
Saved. TS/React/Node core, remote, 26.9-30.2k. Caveat: Kubernetes and Neo4j
in the stack, 12-month contract.
```

### 10. Report

Save the report with `triage.mts report`, then show it in the chat. The file is
the record a later run and `apply-method-triage` read; a report that lives only
in the chat is lost.

```bash
node $S/triage.mts report <<'EOF'
# Triage <date>
...
EOF
```

It picks `data/triage/<YYYY-MM-DD>-vacancies.md` (`-2`, `-3` for another run
that day), writes through the real path when `data/` is a symlink, and prints
`report written to <path>`. This Markdown file is the run's only output on
disk — nothing goes into `data/runs/`, which belongs to apply runs. Do not write the file with `Write` or `cat >`
yourself: a symlinked `data/` can refuse that. If the command fails, say so;
never report a file that was not written. The report covers:

- how many were seen, how many were new, saved, rejected, per source
- for LinkedIn, how many were bookmarked on the site itself, how many
  dismissals were sent or withheld (the default), and any call that failed
- how many copies were collapsed in the batch, and which copy was kept
- how many keepers were already in the pipeline, what each one duplicates, and
  the status it is tracked under — never drop one silently
- every cross-company pair still live after verdicts
  (`same_job_different_company_live` from step 7), as a question the
  candidate has to settle — most cross-company pairs turn out entirely
  rejected and are not worth asking about
- every suspected-duplicate group still live after verdicts
  (`suspected_duplicates_live` from step 7)
- the saved ones as a list, each with company, title, salary, work model, and
  the **onetap** link — never the original job board or LinkedIn URL
- every `UNDECIDED` item with the question you want answered
- anything unreadable, and any source that failed outright
- after `merge --partial`, how many postings are `unjudged` and come back next run
- after `route --saved-only`, the `withheld` verdicts, as not written
- the LinkedIn window that was collected, and any `window_gap` from the collect
  summary: the dates after the last run that were not collected

### When the candidate corrects a verdict

Update `criteria.md` so the correction survives the session. That file is the
memory of this whole system; a correction that lives only in the conversation
is lost.

For a LinkedIn job, undo the action too, or the correction never reaches the
site: `linkedin-actions.mts undo-dismiss <job_id>` for a wrongly rejected one,
`unsave` for a wrongly saved one. Then re-record the verdict so the ledger
agrees.

## Adding a source

`triage.mts` is the only place that knows about source shapes. A new source
needs a `normalise*` function producing the unified record, a branch in
`route` for its write call, and its own "already judged" mechanism. Nothing
about the judgement changes.

Keep reading and writing in separate modules the way LinkedIn does —
`linkedin.mts` needs no credentials and `linkedin-actions.mts` needs a live
session, and a collection run should never be able to fail on an expired
login.

## When LinkedIn breaks

Undocumented HTML endpoints, changed without notice.

- **`search` returns zero cards for every query** — the search HTML changed, or
  the IP is throttled. Check by hand:
  `curl -A "Mozilla/5.0" "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=React&location=Germany&start=0" | head -50`
- **`fetch` returns `ok: false` for everything** — the description selector
  changed (`show-more-less-html__markup`) or the guest view went behind an auth
  wall. Re-derive the selector from live HTML before touching anything else.
- **Sustained HTTP 429** — the script backs off and retries four times. Beyond
  that the run ends `crashed`; come back later and run `collect` again: it
  resumes from the checkpoint. Leave the ledger unwritten so nothing is lost.
- **`no_network`** — the network was gone for ten minutes. Once it is back,
  `collect` with no flags carries the run on. Leave the ledger unwritten so nothing is lost.
- **`--apply-linkedin` exits on 401/403/999** — the session died. `li_at`
  expires and `JSESSIONID` rotates on every logout, so re-copy both cookies.
  Judgements are unaffected: re-run `route` once the session is back.
- **A save or dismiss answers an unexpected status** — the Voyager endpoints are
  undocumented and versioned by nobody. Re-capture them from DevTools (filter on
  `voyagerJobsDashJobPostingRelevanceFeedback` and `voyagerFeedDashSaveStates`)
  rather than guessing at a new shape.

Report a breakage as a breakage, and carry on with onetap. Never fall back to
judging from search-card titles because the descriptions would not load.
