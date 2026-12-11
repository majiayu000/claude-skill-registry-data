---
name: signal-scan
description: "Scan a set of accounts for buying signals and return them ranked: take the accounts from a CRM view, a list file or the qualified list, search each one for the signals the signal library, the signal taxonomy and the buying triggers define (job posts, funding, leadership change, expansion, tool adoption, news) through the Search provider and the Scraper, keep every signal dated and sourced with its URL, score it by heat and pattern, rank the accounts with combinations first, and hand each fired signal to research (variant signal) and outreach (variant signal-led) and its timeline row to sync (variant entity). Not for: weighing one known signal on one account, which is research variant signal; past champions who changed company (champion-job-change); sourcing new companies (list-build); the gate verdict and the Account Score (icp-qualifier); the message itself (outreach)."
when_to_use: "'signal scan', 'fai un signal scan', 'vai a cercare i segnali', 'cerca i segnali su questi account', 'scansiona la lista per segnali di acquisto', 'chi si e' mosso questa settimana fra i miei account?', 'ci sono segnali sugli account qualificati?', 'trova funding, assunzioni e cambi di leadership su questa lista', '/signal-scan'. Fires on a CRM view, on a list file in 12-workspace/01-workstreams/gtm/02-prospecting/lists/, or on the qualified list."
goal: "A set of accounts in, the buying signals that fired on them out, each dated, sourced and ranked."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-signals.md beside its evidence {YYYY-MM-DD}-signals.csv, plus the timeline rows handed to sync (variant entity), or a STOP record in .claude/skills/signal-scan/memory.md"
inputs:
  required: [accounts]
  recommended: [window-days, segment]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, search, scraper]
feeds_into: [research/signal, outreach/signal-led, sync/entity]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# signal-scan, the buying signals across a set of accounts

Many accounts in, one ranked list of what fired on them out. Each signal carries the day it happened and the page that says so; a signal with neither is not reported.

## How it works

### Stop 0, memory and the account set

- Read [[.claude/skills/signal-scan/memory.md]] first: its learnings patch the stops below.
- Resolve the set, one source per run:

| Source | How it is read |
|---|---|
| a CRM view | the CRM, the view the operator names: name and domain of each company |
| a list file | `12-workspace/01-workstreams/gtm/02-prospecting/lists/{slug}.md`, the Company and Website columns |
| the qualified list | the list file `icp-qualifier` enriched in place, the rows with verdict `in` only |

- No source named, or a source holding no company: `STOP: no accounts`. A name that matches two list files or two views: `STOP: ambiguous source`, both named, nothing scanned.
- A row with no domain is set aside and counted: the domain is the key every later stop matches on.
- At most 50 accounts per run, in the order of the source. The rest are named in the report as not scanned.
- Today's file already holds a run on the same source: `STOP: already scanned`, with the path. A different source on the same day is a new section of the same file.

### Stop 1, the watchlist, compacted

Open one page at a time:

1. [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]]: the families, the kind and the heat of each row. Rows of kind `fit` are dropped, because they qualify an account and that is `icp-qualifier`.
2. [[02-wiki/02-demand-generation/01-context/02-signals/signal-taxonomy.md]]: the pattern of each signal, the section of the segment in this run, the proprietary combinations.
3. [[02-wiki/02-demand-generation/01-context/02-signals/buying-triggers.md]]: the events that open the window and are detectable from outside, and the events that close it.

Compact the three into a watchlist of at most 12 lines before any tool is called: the signal, its family, its heat, its pattern, where it is read, the query that finds it, and the page it came from. Every later stop works from the watchlist, never from the three pages.

A page still a skeleton (its guidance block, its placeholder rows) is skipped and logged. With the taxonomy empty, the watchlist is the six default families read from the library alone: job posts, funding, leadership change, expansion, tool adoption, news. The run goes on, and the report closes on one line naming the page that would sharpen it.

### Stop 2, what we already hold

Per account, before any search: `03-entities/org/{slug}/history.md` when the page exists. Note the `[signal]` rows already written and the date of the last `[action]`, the last touch. A signal whose URL is already a row is not reported again. No page: the account is scanned from zero.

### Stop 3, search

- Read which vendor fills the Search provider and the Scraper in [[.claude/tools/connections.md]], and the web contract in [[.claude/tools/routing.md]]. The Search provider not answering: a plain web search, and the report names the tool that answered. Nothing answering: `STOP: no search tool`.
- Print the number of queries before the first one: accounts times watchlist lines.
- One query per account per watchlist line, through the Search provider, limited to the window: 30 days by default, `window-days` overrides it. Job posts: the Search provider on job boards and on the account's careers page, then the Scraper on the careers page when search found nothing, by the site-reading rules of [[.claude/tools/connections.md]].
- A hit is kept only with three things: the event date (the day it happened, never the day the page was crawled), the URL, and one line of what happened in the source's words. A hit missing one of them is dropped and counted.
- Each kept hit is one row of `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-signals.csv` with the columns `account, domain, signal, family, pattern, heat, event_date, url, system, closes`. `system` is where it was read (press, job board, the account's site, LinkedIn, the CRM). `closes` is `yes` for an event the buying triggers page lists as closing the window.

### Stop 4, score and rank, by script

```bash
python3 .claude/skills/signal-scan/scripts/rank.py 12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-signals.csv --window 30
```

- The script drops what has no date, no URL, a future date or a date outside the window, and repeated URLs, and counts each.
- Per account: `combination` when two kept signals were read in two different systems, `single` with one system, `window closing` when a closing event is among them.
- Rank: closing accounts last, combinations first, then the heat points (hot 3, warm 2, discovery 1), then the newest event date.
- Its two tables go into the report as printed. The ranking is never redone by hand.

### Stop 5, write the report

Write the file in the shape under Output, then show the ranked table and the Sharpen line in chat.

### Stop 6, hand off

- **Timeline rows.** One `- YYYY-MM-DD [signal] what happened. | src: <URL>` per kept signal, handed to `sync` variant `entity` for each account that has a page. Accounts with no page: offer the birth in chat with the count, because a matched signal is the first birth condition of [[03-entities/CLAUDE.md]]; on the operator's yes, the same handoff.
- **No CRM write.** A signal moves no field until `research` has weighed it.
- **Next moves**, one line per fired account in the report: `research` variant `signal` with the signal and its URL, which looks for the second data point on a `single` and passes a `combination` to `pre-outreach`; then `outreach` variant `signal-led`. A signal older than the last touch is marked stale, because `signal-led` refuses it.
- Ask which accounts to open next, and start `research` on the operator's pick, one account per run.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-signals.md`, dated because scans accumulate, beside the evidence `{YYYY-MM-DD}-signals.csv` that the script read.

    ---
    status: emergent
    scope: personal
    description: "Signal scan of YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [signals, gtm]
    related: []
    ---

    # Signals, YYYY-MM-DD

    ## {source}

    Source, accounts scanned of the total, window, the tool that answered, pages opened and skipped.

    ### Ranked
    ### Signals
    ### No signal
    ### Next
    ### Not scanned

    Sharpen with: one line per skeleton page, its wiki-link.

A scan that finds nothing is a result, not a STOP: the file is written with every account under No signal.

**STOP record**, printed in chat and appended as a dated row `YYYY-MM-DD | source | reason` under `## STOP records` of [[.claude/skills/signal-scan/memory.md]]:

- `STOP: no accounts`: no source named, or the source holds no company with a domain.
- `STOP: ambiguous source`: the name matches two list files or two views, both named.
- `STOP: already scanned`: today's file holds a run on the same source, its path named.
- `STOP: no search tool`: neither the Search provider, the Scraper nor a web search answered.

## References

- Memory, learnings and STOP records: [[.claude/skills/signal-scan/memory.md]]
- The families, their kind and heat: [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]]
- The patterns, the segment signals, the combinations: [[02-wiki/02-demand-generation/01-context/02-signals/signal-taxonomy.md]]
- The events that open and close the window: [[02-wiki/02-demand-generation/01-context/02-signals/buying-triggers.md]]
- The timeline, the anchors and the birth conditions: [[03-entities/CLAUDE.md]]
- The row shape and the six types: [[02-wiki/04-revenue-operations/01-context/01-data-model/entity-record.md]]
- The vendors and the site-reading rules: [[.claude/tools/connections.md]]
- The web contract: [[.claude/tools/routing.md]]
- The ranking: `.claude/skills/signal-scan/scripts/rank.py`
- The qualified list's writer: [[.claude/skills/icp-qualifier/SKILL.md]]
- Where one signal is weighed: [[.claude/skills/research/variants/signal.md]]
- Where the message opens on it: [[.claude/skills/outreach/variants/signal-led.md]]
- The single writer of the entity pages: [[.claude/skills/sync/SKILL.md]]
