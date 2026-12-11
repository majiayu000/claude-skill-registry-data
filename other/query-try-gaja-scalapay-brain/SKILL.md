---
name: query
description: "Answer a question from the brain. Runs retrieve (compiled knowledge NAVIGATED from index.md through the door files, accumulated evidence SEARCHED across 09-sources, 06-learning, 07-memory and log.md), then synthesizes an answer that carries its paths, its freshness and its gaps. Also the PRE-FLIGHT before any write: classifies each concept NO GAP / PARTIAL / TRUE GAP so a truth is never created twice. Read-only, writes no knowledge. Not for: writing a page (ingest from a source, save from this chat), touching the web (research, through the search provider or the scraper), auditing repo health (brain-lint, which reports defects of the repo where query reports gaps of a question), processing a transcript (process-call), compacting a doc (fold)."
when_to_use: "'what do we know about X', 'have we written anything on X?', 'is there already a page on X?', 'check context for X', 'who owns this truth and where does it live?', 'cosa sappiamo di X?', 'abbiamo gia' scritto qualcosa su X?', 'esiste gia' una pagina su X?', '/query'. Fires as the mandatory pre-flight stop inside ingest, save and process-call, before their first write. Also: prepping a call over an entity page, checking whether a topic is covered, reconstructing what changed on an entity and on whose evidence."
goal: "Answer from what the brain holds, and say out loud what it does not hold."
outcome: "the answer in chat with the Answer, Trail and Gaps blocks (Coverage too in PRE-FLIGHT), zero knowledge writes, plus one sensor line in .claude/telemetry/queries.jsonl. On a persist request, a handoff to save, default home 12-workspace/06-sources/research/YYYY-MM-DD-{slug}.md. Or a STOP record in .claude/skills/query/memory.md"
inputs:
  required: [question]
  recommended: [scope, entity-slug, time-window]
tier: shared
validation: verifiable
status: active
mcps_used: []
feeds_into: [ingest, save, process-call]
version: 3
last_updated: 2026-11-22
model: sonnet
---

# query, ask the brain

`retrieve` lives inside this skill as an invariant: there is no way to answer without it, so it cannot be skipped. Read-only on knowledge: an answer becomes a page only by handing off to `save`.

Two regimes, and picking the wrong one costs the most. Compiled knowledge has an author, an index line and a door, so it is NAVIGATED. Accumulated evidence has none of that, only a date, so it is SEARCHED.

| Regime | Surface | Method |
|---|---|---|
| COMPILED, navigate | [[index.md]] · `01-foundations/` · `02-wiki/` · `03-entities/` · `.claude/rules/` · `.claude/sops/` · [[.claude/tools/routing.md]] | [[index.md]] first, then the folder's door file, then ONE variant. Never grep blind, never open a parent folder. Archives are out: `reindex.py` keeps them out of [[index.md]], so only a blind grep reaches them |
| ACCUMULATED, search | `09-sources/call-summaries/` · `09-sources/research/` · `09-sources/raw/` · `06-learning/` · `07-memory/decisions/` · `08-inbox/` · [[log.md]] · `12-workspace/04-memory/sessions/` · `02-wiki/*/02-docs/links.md` · `04-customers/*/links.md` | grep and glob by entity slug, term and date. Rank by recency, apply decay |

## How it works

### Stop 0, memory, then frame the question

Read [[.claude/skills/query/memory.md]] first: its learnings patch the stops below.

Restate the question in one line. Extract 1 to 5 concepts, each as 2 to 4 search terms. Declare the mode: ANSWER (a question) or PRE-FLIGHT (called before a write, classify coverage). Default when another skill calls: PRE-FLIGHT.

No question: `STOP: no question given`, ask what to verify, never guess. The request is a write: `STOP: a write, not a question`, routed to `ingest` or `save`. The scope sits outside this repo (the web, a market): `STOP: outside the brain`, routed to `research`. Missing `scope`, `entity-slug` or `time-window`: proceed over the whole repo and declare `[UNAVAILABLE]` for the narrowing not given.

### Stop 1, retrieve, regime COMPILED, navigate

1. Open [[index.md]]. Its catalog is one line per doc, and that line is the doc's own `description`. Pick candidates from it.
2. Open the door of the folder that owns them: the nested `CLAUDE.md` of a top folder, the `README.md` of a sub-folder.
3. Open ONE variant, never the family. `_overview.md` is the spine that says which variant when: read it to choose, then open the chosen leaf only.
4. Read the inline ground on every load-bearing claim used (`observed`, `status`, `weight`, `source`). A claim marked `status: superseded` is never quoted as current: report the supersede chain instead.
5. People pages under `03-entities/people/` open only when the question names that person.
6. **An archive is not opened, and `archive/legacy/` least of all.** A page carrying `status: superseded` is out of the working brief, and the material imported from an earlier era of the company, in `{family}/archive/legacy/` and `{area}/03-archive/legacy/`, carries that status on every file. A sentence lifted from it answers today's question with the previous era's answer, and nothing in the sentence says so.

There are two ways in, and neither is a default: the operator asks for it in words that name the era ("what did we say before the repositioning", "read the old ICP"), or the question is the history itself (resolving a contradiction, dating when a position moved, the supersede chain). Either way the material is quoted with its era in the same sentence, never as a live claim. Everything skipped for this reason is one `skipped:` line in `## Trail`, so the operator can check it and ask for it.

**A page that declares itself a skeleton answers nothing.** The subject is either not answered yet or answered by an artifact outside the repo, a Sheet, a Doc, a canvas. Search the `links.md` of the area or the customer that owns the subject, where such an artifact has its row, and say in `## Gaps` which of the two it was.

Search order, cheapest first, stopping at the first level that answers: file name, then `description`, then headings, then full text.

### Stop 2, retrieve, regime ACCUMULATED, search

Grep by entity slug, term and date across the accumulated surfaces of the table above. [[log.md]] answers "what happened to X over time", grepped by its `[kind/slug]` tag.

Decay: dated unpromoted evidence loses retrieval weight over about 30 days, [[.claude/rules/knowledge-format.md]] section 6. Older evidence still counts as history and stops counting as current state; promoted foundations never decay. When only decayed evidence exists, that is a finding for `## Gaps`, never an answer presented as fresh.

A surface that is absent, empty or unreadable is recorded as `[UNAVAILABLE]: path, reason` and the answer proceeds without it. A silent drop is what turns thin coverage into a confident wrong answer.

### Stop 3, compaction, mandatory at 3 or more sources

Distil everything opened into a brief scoped to this question: the claims that bear on it, each with its path and its `observed` date, contradictions kept side by side rather than resolved by preference. Check the brief before writing: every claim traces to a path, no claim appears that no source carries, contradictions survived.

### Stop 4, synthesize, with the gaps

Write the answer from the brief. Every load-bearing claim carries its path inline, and freshness is stated where it matters ("last touchpoint logged 2026-06-14").

Then declare what is not known. The block is mandatory and never empty: when nothing is missing, say what was checked to establish that. Gap kinds: no source at all, only decayed evidence, contradictory sources, compiled layer with no field evidence behind it, a surface `[UNAVAILABLE]`, a skeleton page.

### Stop 5, coverage, PRE-FLIGHT mode only

Classify each concept and hand the table to the calling skill:

- **NO GAP**: a dedicated doc or an H2 section owns it. Report the path: the caller links, it does not rewrite.
- **PARTIAL**: mentioned but undeveloped, `last-reviewed` older than 90 days, or the adjacent angle exists and this one does not. Report the path and what is missing.
- **TRUE GAP**: no file name, description, heading or content match. Report the recommended home per [[.claude/rules/naming-and-paths.md]], foundation or area wiki.

Bias toward finding existing coverage: a false TRUE GAP creates a duplicate truth, which costs more than a false NO GAP.

### Stop 6, deposit close

When the answer relied on a connection the markdown does not carry as an inline wiki-link, propose that link in one line and hand it to `ingest` or `save`. `query` never writes it.

### Stop 7, the sensor

Run whenever stop 0 framed a question, because only here is the outcome known:

    python3 .claude/skills/query/scripts/log-query.py \
      --question "<as it was asked>" --topic "<2 to 4 words>" \
      --answered full|partial|none [--mode pre-flight] [--path <path>]... [--gap "<one line>"]

- `answered` has three values and is never a boolean: `partial` is the commonest real case, a thin answer whose gap already has a home.
- `topic` is the recurrence key `scrutinize` counts on, a short normalised subject, never the sentence: a topic answered `none` or `partial` twice in a week is a page the brain lacks.
- `STOP: no question given` records nothing. `STOP: outside the brain` is a gap and logs `--answered none`.

`.claude/telemetry/` is git-ignored local exhaust, not knowledge, so the sensor line changes nothing the brain believes. A failed sensor write is reported in `## Trail`, never swallowed.

## Output

The chat. A run that ends without a page write is the normal case. Answer shape, always these blocks in this order:

```
## Answer
<synthesis, each load-bearing claim carrying its path inline>

## Trail
opened: <path> (compiled | accumulated)
skipped: <path>, <reason: legacy archive, not asked for | superseded page | out of scope>
[UNAVAILABLE]: <path>, <reason>

## Gaps
- <what is not known, and why>
```

PRE-FLIGHT inserts `## Coverage` before `## Gaps`:

| # | Concept | Status | Home | Missing |
|---|---|---|---|---|
| 1 | <concept> | NO GAP | <path> | none |
| 2 | <concept> | PARTIAL | <path> | <what is missing> |
| 3 | <concept> | TRUE GAP | <recommended home> | everything |

Only when the operator asks to persist the answer, offer a home and hand the write to `save`, which owns the final choice and ships the page, the [[log.md]] line and the [[index.md]] entry in one bundle:

| The answer is | Suggested home |
|---|---|
| a working note for one operator (default) | `12-workspace/06-sources/research/YYYY-MM-DD-{slug}.md` |
| a truth a second area will reuse | a proposal in `08-inbox/knowledge/` |
| a decision | `07-memory/decisions/{YYYY-MM}/` |

**STOP record**, in chat as `STOP: query, <reason>. Nothing opened.` and as a dated row `YYYY-MM-DD | question | reason` under `## STOP records` of [[.claude/skills/query/memory.md]]: `no question given` · `a write, not a question` · `outside the brain`.

## References

- Memory, learnings and STOP records: [[.claude/skills/query/memory.md]]
- The sensor script: [[.claude/skills/query/scripts/log-query.py]]
- The catalog, opened before any file: [[index.md]]
- Door of the foundations: [[01-foundations/CLAUDE.md]]
- Door of the wiki: [[02-wiki/CLAUDE.md]]
- Door of the entities: [[03-entities/CLAUDE.md]]
- Contract of the evidence, searched not navigated: [[09-sources/CLAUDE.md]]
- Decay and promotion of field lessons: [[06-learning/CLAUDE.md]]
- Company state, decisions, caps: [[07-memory/CLAUDE.md]]
- The human gate and its typed rows: [[08-inbox/CLAUDE.md]]
- Frontmatter, inline ground, decay, supersede: [[.claude/rules/knowledge-format.md]]
- Where a new page belongs: [[.claude/rules/naming-and-paths.md]]
- Intent to doer, when the pick is unclear: [[.claude/tools/routing.md]]
- The event timeline, grepped by tag: [[log.md]]
