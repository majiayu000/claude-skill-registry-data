---
name: ingest
description: "Write the brain from a source: extract the atoms, route each one to its home, ground every load-bearing fact, ship index.md and log.md in the same bundle. Works on one source pasted in conversation, or in batch over a folder of dropped files (text, PDF, image), where it reports and waits for approval before writing anything. Covers articles, notes, internal docs, chat and email threads, screenshots, research dumps, pasted meeting notes. Not for: call transcripts (process-call), persisting what this chat just produced (save), compressing a doc already in the brain (fold), reading the brain (query), auditing what is written (brain-lint)."
when_to_use: "Content pasted in chat plus 'ingest this', 'process this', 'add this to the brain', 'where does this go', 'metti questo nel brain', 'processa questo', 'dove va questa cosa'. Files sitting in 09-sources/raw/ or 12-workspace/06-sources/raw/ plus 'process the raw folder', 'empty the raw folder', 'batch ingest', 'svuota la raw', 'guarda in raw'. Not a trigger: a transcript with speaker labels and timestamps (process-call)."
goal: "Turn a source into pages that are routed, grounded and indexed, or into a recorded STOP."
outcome: "one bundle: the routed pages, an index.md catalog line per new page and a log.md event line. The org layer proposes into 08-inbox/knowledge/{YYYY-MM-DD}-{slug}.md; free-write lands in 03-entities/ through sync, 06-learning/{group}/{kind}/, 07-memory/ through update, 09-sources/research/ and 12-workspace/. Router in ## Output. No page: a STOP record in .claude/skills/ingest/memory.md"
inputs:
  required: [source]
  recommended: [source-origin, observed-date, related-entity]
tier: shared
validation: verifiable
status: active
mcps_used: []
feeds_into: []
version: 2
last_updated: 2026-11-22
model: sonnet
---

# ingest, source in, pages out

The write operation of the brain from an outside source. Three invariants ride inside it and are never invoked alone: **ground** (provenance at write time), **log-append** and **index-update** (same bundle as the page, so the catalog never lags). Stops run in order, each opening one file, never a parent folder, and the cheap gates come first.

## How it works

**0. Memory.** Read [[.claude/skills/ingest/memory.md]] first: its learnings patch the stops below.

**1. Gate the input.** No source in hand: `STOP: no source`, naming the missing input. A source carrying speaker labels and timestamps is a call: `STOP: it is a call`, handed to `process-call`, nothing extracted. Batch mode: list the eligible files at the root of `09-sources/raw/` or `12-workspace/06-sources/raw/`, skipping `README.md`, `.gitkeep`, dotfiles and `processed/`. Zero eligible files: `STOP: raw folder empty`. Above 10 files, warn and offer a smaller batch. Strip personal contact details, ID numbers and financial data before anything lands, [[.claude/rules/security-baseline.md]] section 3: the business identity of a counterpart is fine, the rest never enters the repo.

**2. Pre-flight with `query`.** Pull the 3 to 5 concepts this source carries and hand them to [[.claude/skills/query/SKILL.md]] in PRE-FLIGHT mode: it navigates from [[index.md]] through the door files, searches the evidence folders, and returns NO GAP, PARTIAL or TRUE GAP per concept. Never a blind grep: the cheapest page is the one already written and the most expensive is a second copy of a truth. Record what was opened and what was skipped.

**3. Turn each verdict into an action.** TRUE GAP creates a page. PARTIAL enriches the page that owns the truth, in place. NO GAP adds nothing, unless the source contradicts the live claim: then it supersedes in place per [[.claude/rules/knowledge-format.md]] section 7, the old claim marked `status: superseded`, the new one beside it. A supersede on the org layer is a proposal, [[08-inbox/CLAUDE.md]]. Every concept NO GAP and nothing new: `STOP: already covered`.

**4. Extract the atoms.** One truth, one file, split only along a variation axis, [[.claude/rules/knowledge-format.md]] section 1. Keep verbatim quotes with attribution and never paraphrase a sourced claim. Mark an inference `[HYPOTHESIS]`, never as an observation.

**5. Notability gate on entities.** A name mentioned is not a page. It earns a home when a decision, a deal or a relationship depends on it; in doubt, the mention goes on the page that already exists. Before a new page, search every anchor in the order of [[03-entities/CLAUDE.md]]. A new org page follows [[03-entities/org/_TEMPLATE/README.md]], a new person page [[03-entities/people/_TEMPLATE/README.md]].

**6. Compact, mandatory above 3 sources.** Distil the run into a brief, one row per concept: concept, evidence line, proposed home, action. The writer works from the brief, never from the raw pile, and the brief is checked before anything is written, because wrong compaction degrades silently.

**7. Route each atom** by the table in `## Output`. The path says the regime: the org layer proposes, the rest writes. A source untrusted by construction (scraped web, inbound email, a social reply) always produces a proposal, even where the path would be free-write, [[.claude/rules/security-baseline.md]] section 6.

**8. Ground every load-bearing fact.** An inline comment above the claim, the five mandatory fields of [[.claude/rules/knowledge-format.md]] section 4, or one `ground-default` above the first heading when the page comes from this one source at one moment:

    <!-- observed: 2026-08-13 | status: active | trust: candidate | weight: 0.9 | source: 09-sources/research/2026-08-13-acme-expansion.md -->
    - Acme opened a fourth warehouse, in Verona.

The operator never types these, this skill writes them. Not on `09-sources/`: those pages are the source. The weight bands live in that section and are never copied here.

**9. Batch mode: report, then wait.** One row per file, then wait for an explicit answer. Nothing is written before it arrives.

    | # | file | kind | concepts | home | action | index | log |

Answers: `approve all` · `approve 1,3` · `show draft N` · `reject N because ...`. A rejection carries its reason. A raw original is never edited or deleted: its row goes in the folder's processing log, [[09-sources/raw/processing-log.md]] or the desk's own, and the move into `raw/processed/` follows [[09-sources/CLAUDE.md]].

**10. Write the bundle.** Pages or proposals, [[index.md]] lines, [[log.md]] line, one transaction. Frontmatter per [[.claude/rules/knowledge-format.md]] section 3, tags from [[taxonomy.yaml]] only, new content born `status: emergent`.

**11. Deposit close.** Reinforce the edges of the nodes touched: an inline wiki-link inside the sentence that motivates it, a flow pointing at a truth and never back. Leave `related:` alone, lint derives it.

## Output

Classify the atom, then apply the regime its path carries.

| Atom kind | Home | Regime |
|---|---|---|
| Cross-department truth a second department already reuses | `01-foundations/{NN-family}/{slug}.md` | propose, [[01-foundations/CLAUDE.md]] |
| Departmental strategy composed from atoms | `02-wiki/{NN-area}/01-context/{NN-group}/{slug}.md` | propose, [[02-wiki/CLAUDE.md]] |
| What a competitor says, sells or charges | its page, `02-wiki/01-product-marketing/01-context/04-competitive/{slug}.md`. A competitor is never an entity | propose |
| Fact about an org or a person | `03-entities/org/{slug}/`, `03-entities/people/{cluster}/{slug}.md` | handed to `sync`, variant `entity`, after stop 5 |
| Field lesson about a counterpart: objection, buyer language, competitor named, buying trigger, win-loss read, feature request | the month file of its kind, `06-learning/{group}/{kind}/` | write, `status: emergent`, per [[06-learning/CLAUDE.md]] |
| A reading of our own output's performance | one operator's reading in `12-workspace/03-learning/content-performance/`, a pattern across operators in `06-learning/performance/content/` | write. The numbers stay in `10-data/kpis/`, machine-fed |
| Company decision, only when the operator asks for the file | `07-memory/decisions/{YYYY-MM}/YYYY-MM-DD-{slug}.md` | handed to `update`, variant `memory` |
| A memory row, company or operator | [[07-memory/MEMORY.md]] or `12-workspace/04-memory/MEMORY.md` | handed to `update`, variant `memory`, which resolves the level and the cap |
| The source itself, kept as evidence | `09-sources/research/YYYY-MM-DD-{slug}.md` plus its row in [[09-sources/research/register.md]] | write, no inline ground |
| A rule, skill or structure change | `08-inbox/{policy,skills,structural}/{YYYY-MM-DD}-{slug}.md` | propose |
| Personal draft, workbench note | `12-workspace/` | free-write |

**Propose** = one typed row in `08-inbox/knowledge/{YYYY-MM-DD}-{slug}.md`, marked `[PROPOSED]`, fields `target · what · why · suggested action · source · gaps`, one sentence each, per [[08-inbox/CLAUDE.md]]. The canonical file stays untouched until a person applies it. Then `.claude/hooks/inbox-pr.sh {the file}` opens the pull request carrying that file alone.

Every run also ships, in the same bundle:

- [[index.md]]: one catalog line per new page, and that line is the page's own `description`.
- [[log.md]]: `YYYY-MM-DD | [area or kind/slug] one sentence, what changed -> [[pointer]]`, newest first, at most 320 characters. An enrichment with no state change earns no line.
- [[changelog.md]] only when the write moved the FORM of the system. An ordinary page write owes none.

**Integration bar.** One source typically touches 10 to 15 pages. A bundle that touches one page is a thin source or a lazy integration, and the run record says which.

**Run record**, in chat every time: opened and skipped, pages written, proposals filed, index and log lines, pages touched against the integration bar, STOPs with their reasons.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | source | reason` under `## STOP records` of [[.claude/skills/ingest/memory.md]]. A source with nothing durable in it is a legitimate result, never a silent empty run: `no source` · `it is a call` · `raw folder empty` · `already covered` · `no load-bearing fact` · `evidence too thin to ground` · `PDF text extraction failed`.

## References

- Memory, learnings and STOP records: [[.claude/skills/ingest/memory.md]]
- The pre-flight: [[.claude/skills/query/SKILL.md]]
- Write contract for a page, ground, supersede, lifecycle: [[.claude/rules/knowledge-format.md]]
- PII, input trust, change control by geography: [[.claude/rules/security-baseline.md]]
- The catalog to read before opening anything: [[index.md]]
- Event timeline and its line shape: [[log.md]]
- Closed set of allowed tags: [[taxonomy.yaml]]
- The proposal gate and the typed row: [[08-inbox/CLAUDE.md]]
- Foundation status is earned: [[01-foundations/CLAUDE.md]]
- The wiki composes and never redefines: [[02-wiki/CLAUDE.md]]
- Notability, anchors, entity homes: [[03-entities/CLAUDE.md]]
- Shape of an org page: [[03-entities/org/_TEMPLATE/README.md]]
- Shape of a person page: [[03-entities/people/_TEMPLATE/README.md]]
- The entity writer: [[.claude/skills/sync/SKILL.md]]
- Field lessons, their kinds and month files: [[06-learning/CLAUDE.md]]
- Memory and decisions writer: [[.claude/skills/update/SKILL.md]]
- Evidence regimes, raw is read-only: [[09-sources/CLAUDE.md]]
- The receipt of what was read out of raw: [[09-sources/raw/processing-log.md]]
- One row per source kept: [[09-sources/research/register.md]]
