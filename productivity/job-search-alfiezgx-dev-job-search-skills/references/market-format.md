# Plan and audit public vacancy searches

Use these optional, offline helpers with private JSON files. The host performs the searches and checks pages. Keep the candidate's documents, employer correspondence, signed links and form data out of both queries and files. Only share public vacancy links and useful conclusions with the candidate.

## 1. Plan before searching

Choose brief, common descriptions of work supported by the candidate's evidence. Omit names, rare identifying details, exact target titles, requisition numbers and held-out examples. Review all terms for privacy before searching. The helper cannot identify names reliably.

```json
{"capabilities":["bread production","pastry decoration"],"sectors":["hospitality"],"geographies":["Brookmere"]}
```

```sh
python3 scripts/market.py plan lenses.json > trace.json
```

Use at least one capability. Sectors and geographies are optional. Each capability gets a broad search and one per sector in each area. A missing area leaves location unresolved. Adapt the wording for local hiring language. Preserve each query's actual wording, unique ID and lens. Record additional paths, such as a public employer search prompted by a result, as separate queries. Freeze the plan before opening evaluation labels.

## 2. Record the results

Capture every returned link in rank order, including irrelevant pages, repeats and unassessed links. Add a `hits` array to each executed query. Use `hits: []` for a completed empty search. For a truncated result use `status: partial` with the hits seen so far, even an empty array. For a failed search set `status: failed` and omit hits. Omit both fields for unrun searches. Inspect `completion` and `unfinished` alongside counts. Only complete empty queries count toward `zero`. For imported pages and optional public duty excerpts, follow [the search plan](reach.md). Keep an access failure visible in the search summary. A fictional example follows.

```json
{"queries":[
  {"id":"q1","lens":"capability","query":"bread production Brookmere jobs","hits":[
    {"url":"https://board.example.org/loaf-9","source":"board","candidate":true,
     "employer_url":"https://jobs.example.org/bakery?id=17","disposition":"verify"},
    {"url":"https://example.org/courses","source":"other","candidate":false}
  ]}
]}
```

- Require a public HTTPS `url` per hit. Retain job IDs in query strings and hash routes. Replace sensitive links with their public listing equivalents before intake. Report any results that cannot be recorded safely.
- Set `source` to `employer`, `ats`, `board`, `other` or `unknown` (default). Use `candidate: true` for a plausible individual vacancy and `false` for a non-job. Leave undecided hits unclassified.
- Add `employer_url` only after checking the exact employer or authorized recruiting page, even when it equals the hit URL. This confirms identity only. Check opening status, date, constraints and evidence separately using [the search format](format.md).
- Add `aliases` as an array of other verified URLs for the same vacancy. Never alias a general careers page, company or shared title. Links merge transitively. Supply a single consistent assessment per group.
- Record an existing screening decision as `shortlist`, `verify`, `skip` or `tracked` in `disposition`. Default to `not_assessed`. A confirmed page or a shortlist, verify or tracked decision implies a candidate. Shortlisting requires a confirmed page.

```sh
python3 scripts/market.py audit trace.json
```

Read `counts` alongside `queries` and `groups`. Raw counts include all occurrences. Unique groups include non-jobs. Candidate and confirmed counts refer to groups. Dispositions cover all groups. Each path retains query ID, one-based rank, source and normalized URL. Link back to the query for its wording and lens. Report scope and missed checks. Counts describe only the observed result set.

## 3. Check discovery against independent labels

Freeze the trace first. In a separate private file, supply opaque role IDs, public URLs and optional verified aliases. Use `positive` for an independently established target, `control` for a known counterexample and `unknown` for unresolved cases. A submission alone is `unknown`. The helper maps `submitted` to that category.

```json
{"roles":[
  {"id":"r1","label":"positive","url":"https://jobs.example.org/bakery?id=17"},
  {"id":"r2","label":"control","url":"https://jobs.example.org/bakery?id=18"},
  {"id":"r3","label":"submitted","url":"https://board.example.org/morning-shift"}
]}
```

```sh
python3 scripts/market.py audit trace.json --labels labels.json
```

Inspect totals, matched groups, candidates, confirmations and shortlists separately for each label. A hit matches a known URL or alias. A control found during discovery becomes a selection error only if shortlisted. A missing group means the trace did not recover that identity. Keep misses in the denominator. If a target informed the queries, disclose that overlap and exclude it from independent evaluation.

## Review a batch

Save one [assessment](assessment-format.md) per distinct reviewed role in a JSON array, using one candidate and one snapshot. Include previously contacted roles. Preserve unresolved leads in the trace and leave unreviewed roles out of the array. For each confirmed open posting, record the exact original employer URL as `employer_url` on at least one hit. Check the group in the trace before attaching a mirror. Keep watchlist-only additions in a separate trace.

```sh
python3 scripts/review_pool.py trace.json assessments.json --labels labels.json
```

Omit `--labels` when you have no independent reference set. The optional totals distinguish a URL being found, a private assessment, support for every core outcome, a screen ignoring only contact history, and a current review after history. Use `screen` and `screen_priority` only to see how a new posting would fare. Use `action` and `priority` for current decisions. The `priorities` totals count only jobs open for review. A secondary job can pass with a documented gap, so report fully supported jobs separately. Even `review` still needs judgment. Every control that passes the screen deserves an explanation, including possible mistakes in the old label. A submitted role without an independent judgment goes under unknown. The unassessed group count includes noise.

Read eligibility and work evidence independently. A closed posting can have good work evidence and a failed listing check. A new role can be worth investigating with a missing qualification. Confirm every recommendation against its employer page. Reconcile all known applications again before any submission.

## Find leads dropped before review

Keep a public listing heading as optional `title` on each hit. Strip names of people, tracking details and contact data before recording. Use generic work terms from the capability profile, chosen before opening any history. For example, a baker might look for waste reduction or quality checks under unfamiliar titles.

```sh
python3 scripts/market.py sweep trace.json --focus quality --focus waste --limit 20
```

- **Skim every heading in `skim`.** One row per unresolved group with a case-insensitive substring match in any recorded heading. The review limit does not truncate this list. Ignore word collisions after reading the heading. Headings without a match and links without headings stay eligible for inspection.
- **Open the suggested `review` links.** Rotate through lenses in trace order, alternating matches with other results inside each lens. Within each lane favor leads already flagged as candidates, then employer or recruiting links, appearances across lenses and better ranks. Recorded source types are hints, never proof. A small budget can miss a lens. Record decisions and rerun before the next pass.
- **Read the counts separately.** Both lists draw from `pending`, which excludes explicit non-candidates and all prior dispositions. Lists can overlap. `remaining` is the pending count outside this review batch. `untitled` counts pending groups with no heading. Coverage totals by lens overlap when a link surfaced through multiple routes. Distinguish an empty search from one that never ran. Neither pending links nor headings are verified jobs.
- **Inspect missed references after freezing.** With audit labels, every reference has a `checkpoint`. Separate `not-found`, `not-reviewed`, `screened-out`, `unconfirmed`, `review`, `tracked`, `skip` and `shortlist`. These reflect recorded evidence only. A candidate marked for verification can still lack employer confirmation. Never mark a missed role as a hit in the frozen run.

Optional planner fields `outcomes` and `adjacent` add separate queries for each geography. Use a cost or consequence in ordinary language and a neighboring kind of work. For example:

```json
{"capabilities":["bread production"],"outcomes":["reduce food waste"],"adjacent":["quality supervisor"],"geographies":["Brookmere"]}
```

The planner tries each phrase on its own. It removes case-insensitive duplicates. Sweep accepts neither labels nor application history files. Keep this check private.

## Split a limited search across regions and sites

Short searches can miss common jobs when every query describes the work in unusual language. Derive a few conventional `families` from the CV and public terminology. Keep these searches independent of past applications. Use `hosts` for public recruiting domains and an optional `context` for the target sector. Use broad terms without personal details.

```json
{"capabilities":["bread production"],"families":["shift lead","head baker"],"hosts":["kitchens.example.org","bakery.example.org"],"geographies":["East","West"],"context":"food","outcomes":["reduce waste"],"adjacent":["quality supervisor"]}
```

```sh
python3 scripts/market.py plan lenses.json --budget 12
```

The example hosts are fictional. Choose real public sites for a live search. A budget limits the total number of planned queries. It rotates areas and varies the site used for each family. While both streams have entries, two family searches alternate with one exploratory search. Exploratory searches rotate among outcomes, adjacent work and capabilities. The context term stays out of these exploratory routes. With no hosts the family searches run across sites. The planner never fetches pages.

The ratio is a starting point. With few queries, verify that each target area has a useful route. Without a budget the planner lists the full set in its original order, followed by any family searches. Keep query counts, available results per query and follow-up checks alongside comparisons.
