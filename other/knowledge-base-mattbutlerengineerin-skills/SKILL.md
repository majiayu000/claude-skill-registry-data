---
name: knowledge-base
description: Use to record or check project knowledge and notes — "write down the gotchas", "what this PR taught us", quirks every new session trips over, stale docs/kb pages, dated history of a run or issue. Not audit (find defects), deepen (redesign), doctor (install) or automate (hooks).
metadata:
  author: Matt Butler
---

# Knowledge Base

Keep the small set of facts about this project that an agent **cannot
cheaply get by reading the code**, in a place every session sees without
being asked. Everything else is noise that costs tokens on every turn.

The evidence behind every rule here is in this plugin's research notes
(ADR-0078). Its short form: context helps only when it carries
non-inferable information; agents skip on-demand discovery about half the
time, so the index is loaded passively; LLM-written, unverified knowledge
is the measured loser, so a human promotes every edit; and knowledge
bases die of staleness, so freshness is checked mechanically.

This is not a stage in the lifecycle pipeline and it owns no run
artifact. The run artifacts are the **knowledge plane**; this is the
**knowledge base** — durable project facts that outlive any one run.

| The ask | Flow |
|---|---|
| No `docs/kb/` yet | **Setup** — step 1 |
| "What do newcomers to this repo get wrong?", with `docs/kb/` already there | **Newcomer question** — step 1, item 3, alone |
| A merged PR, a retro, a research note, a hard-won lesson | **Ingest** — step 2 |
| "What did the last sessions keep tripping over?" | **Ingest from transcripts** — step 2a |
| "Is it still true?", or before trusting a page | **Lint and maintain** — step 3 |
| "Are CLAUDE.md / AGENTS.md / GEMINI.md / the rules still right?" | **Instruction-file drift** — step 4 |
| "What did we ask for, decide and hear back about X, and when?" | **Trace** — step 5 |

## The tool

Every fact about the knowledge base's state comes from the shipped tool,
two directories above this skill's directory in the same checkout:

    python3 <this skill's directory>/../../tools/kb.py index [repo root]
    python3 <this skill's directory>/../../tools/kb.py lint  [repo root]
    python3 <this skill's directory>/../../tools/kb.py stats [repo root]
    python3 <this skill's directory>/../../tools/kb.py drift [repo root]
    python3 <this skill's directory>/../../tools/kb.py harvest [repo root] [--days N] [--session ID] [--memory]

`index` writes one line per page — `- docs/kb/<slug>.md: <summary>` —
between managed markers in every always-loaded file present (`CLAUDE.md`,
`AGENTS.md`, `GEMINI.md`), idempotently, and refuses when a page has no summary or the
block would pass its ~2KB budget. `lint` prints problem strings and exits
nonzero when there are any. Never hand-edit the managed block and never
re-derive what the tool states.

## 1. Setup

1. Create `docs/kb/`.
2. Find candidate pages. Read `references/page-rubric.md` first. Run
   `python3 <this skill's directory>/../../tools/adr_status.py [repo root]`
   to list live and provisional ADRs cleanly. Good
   sources are the repo's own record of pain: ADRs with a "Context"
   section that names a failure, review findings, retros, commit messages
   that say "fix" twice for the same thing, and anything the always-loaded
   file warns about at length. Do **not** seed from the README, a
   directory listing or module docstrings — that is inferable.
3. Ask the human for what the record does not hold: "What mistake do
   people new to this repo make that the code would not warn them
   about?" Ask one question per turn, at most three, and give each a
   recommendation drawn from the strongest candidate item 2 found (its
   one line and its source), for the human to confirm, correct or
   replace. Answers are candidates like the others: they go into item
   4's list, inside the same five-page cap, and nothing is written
   until the user promotes it (`references/ingest.md` says how to judge
   one). When no human is present (an autonomous run), skip this item
   and say that you skipped it. A repo that already has `docs/kb/` runs
   this item alone from the flow table, its answers going through
   step 2.
4. Propose at most five pages to the user as a numbered list: slug,
   one-line summary, the cited sources, and the one sentence that makes
   the page non-inferable. Write only the ones the user approves.
5. Move "do not X" guardrails you found into the always-loaded file
   itself, not into pages — a guardrail must be in front of the agent
   at the moment it is about to act.
6. Run `kb.py index`, then `kb.py lint`.

Done when: `kb.py lint` prints `kb: 0 problem(s)` and the user has seen
the managed block in the always-loaded file.

## 2. Ingest — propose, the human promotes

Read `references/ingest.md`. For one source (a merged PR, a retro, a
research note, a lesson from this session):

1. Read the source and the pages its summary lines touch — the index is
   already in front of you.
2. Draft an itemised change list. Each item is one verb on one claim:
   **ADD** a claim, **UPDATE** a claim (the old one is kept and marked
   superseded, never silently overwritten), **DELETE** a claim that is no
   longer true (say what disproves it), **CONFLICT** (the source
   contradicts a claim and the code does not say which is right — the
   human rules), or **NOOP** (the source teaches nothing non-inferable —
   the most common correct answer). A source about a neighbouring
   subject is an ADD, never an UPDATE to the nearest page.
3. Every added or updated claim cites a source path (or
   `path/to/file.py#symbol` for a specific Python symbol to avoid
   whole-file staleness noise), and the page's `verified:` becomes the
   commit you checked it against.
4. Present the list and stop. Apply only the items the user promotes.
   Never rewrite a whole page, and never file an answer to a chat
   question as a page without that promotion.
5. Run `kb.py index` and `kb.py lint`.

Done when: every promoted item is applied, nothing unpromoted was
written, and lint is clean.

## 2a. Ingest from transcripts — harvest

Autonomous sessions rarely produce a human correction; their lessons
are discovered — a check fails, the agent edits, the check passes.
Interactive sessions do produce them. Run `kb.py harvest` (newest
session) or `kb.py harvest --days N`, then read `references/ingest.md`'s
harvest section. The tool prints candidate arcs, recurring errors and
`human_turns` (a human correcting the agent, or answering its question)
as JSON; `--summary` prints a ranked plain-text digest instead. Add `--memory` to also list entries from the harness's
auto-memory for this repo, where the harness keeps one, each beside the
page it may duplicate; entries scoped to the user are only counted.
Turning a candidate into a claim is judgement, and the step 2 rules
apply unchanged — every candidate is proposed, most are NOOP, and a
human promotes.

The target is the consumer's choice: `docs/kb/` by default, or the file
the user names (some repos keep gotchas in a rules file such as
`.claude/rules/gotchas.md` or `.agents/rules/gotchas.md`). Ask once when the always-loaded file does
not already say where gotchas go. Outside `docs/kb/`, propose bullets
for that file instead of pages, and skip `kb.py index`.

## 3. Lint and maintain

Run `kb.py lint`. For each problem:

- **stale** — a cited source changed since `verified`. Re-read the
  changed code, then propose UPDATE, DELETE or NOOP per claim (step 2's
  rules). A page that is still true gets its `verified:` moved to HEAD's sha (`git rev-parse HEAD`), never the word HEAD or a branch name.
- **orphan / out of date / no index** — run `kb.py index`.
- **broken source** — when the stale line says `renamed to X`, propose
  an UPDATE to `sources:` and re-verify against X. When the source is
  gone, triage per claim: a claim that rested only on it is a DELETE
  proposal; a claim another source still backs stays. Delete the page
  only when nothing on it survives.
- **summary over its cap** — rewrite it as the one fact the page holds.
- **past its declared age** — the page's outside check is due:
  re-run the page's check (the page says how). If the claim still
  holds, set `checked` to today's UTC date (what `kb.py lint` judges it
  against); if not, propose UPDATE or
  DELETE per claim. Never move `checked` without re-running the check.
- **a malformed outside-check declaration** — `missing field`: declare
  all three of `checked-against`, `checked` and `max-age`, or drop the
  pair; `empty 'checked-against'`: say what the claim was checked
  against; `not a YYYY-MM-DD date` or `after today`: write the real date
  of the check; `not a whole number of days`: write `max-age` like
  `30d`. `references/page-rubric.md` says when a page declares them.
- **missing frontmatter, broken related or link** — fix the page, or
  delete it if nothing on it survives.
- **over budget** — shorten summaries, merge pages, fold three or more
  pages that share a cause into one class page
  (`references/page-rubric.md`), or delete the page that pays least. `kb.py stats` shows page sizes. Past the budget, the
  answer is fewer pages, not a search engine.

Lint cannot see a note that is wrong about code nobody changed. When a
page is about to drive a decision, re-check its claim against the code
first; the oldest `verified:` goes first.

Done when: `kb.py lint` prints `kb: 0 problem(s)`.

## 4. Instruction-file drift

Instruction files rot the way pages do: nothing compiles them, and every
path, table row and slash command in them is a plain string. This skill
owns them because it already writes into them (the managed index) and
because their staleness is project knowledge going stale; doctor checks
the pipeline install, not what a repo tells its sessions.

Run `kb.py drift`. Each problem string is one false claim in CLAUDE.md,
AGENTS.md, GEMINI.md, .claude/CLAUDE.md or .claude/rules/**:

- **names path X, which does not exist** — the path moved or went.
  Propose the corrected path or removing the sentence. A path a session
  will *run* (in a command) is worse than one in prose; rank it first.
- **references /X, which resolves to no skill or command** — an
  instruction a checked-in file gives that a cloud session or worktree
  agent cannot follow. Before proposing a fix, check whether X moved to
  a plugin or a user-level install: the fix then is to say so (or to
  name the plugin-qualified `/plugin:X`), not to delete the line.
- **lists skill/agent X, which is not on disk**, or **is on disk but no
  table lists it** — propose the table row change, in both directions.
- **holds N entries but no instruction file mentions it** — a capability
  nobody is told about; propose one line naming the directory.

Present the findings ranked as above, each with its fix, and stop. Edit
only what the user promotes. A name a file means to mention although it
does not exist (a forbidden path, an output that appears later) is
excused in that file with `<!-- drift-ignore: <name> -->`, which is
itself a proposed edit. Never rewrite instruction prose for style.

Done when: `kb.py drift` prints `drift: 0 problem(s)`, or every
remaining finding was shown to the user and declined.

## 5. Trace — one dated view over time

Run the shipped trace tool, from the same directory as `kb.py`:

    python3 <this skill's directory>/../../tools/trace.py <key> [--since YYYY-MM-DD] [--budget BYTES] [--json] [--root DIR]

A key is a run ref (`feature:<slug>`, `maintenance:<slug>`), a typed
id, an issue number (`#N`) or a `docs/kb/<slug>.md` page. The tool
resolves it to one run and prints TICKETS, REQUIREMENTS, DECISIONS and
FEEDBACK as dated lists, then CHANGES SINCE. It is a derived view
(ADR-0092): never save or commit what it prints, and never add a
store, index or tracker to hold it.

Report only what the tool printed. When it says issue history was not
read (offline, gh unauthenticated, or CI set), say so; do not fill the
gap from memory or by guessing. When it prints a problem string, the
key did not resolve: pass the string on and ask for another key. When
the report ends with a cut marker, rerun with a larger `--budget` or a
later `--since` rather than summarising past the cut.

The citation rule (ADR-0092): feedback about a requirement or decision
(a retro note, a review finding, a feedback issue, a journal comment)
cites the run ref or typed id it concerns. That is what lets the trace
tie it to its run. When this skill writes or proposes such feedback, it
cites one. It is a convention, not a gate.

Done when: the user has the tool's output, or its problem string, and
nothing else was stated as a repo fact.

## Credit

The outside-check age, auto-memory and human corrections as harvest
sources, class pages, symptom-first gotcha summaries, the newcomer
question, the wrong/right pair and saying what a claim was checked
against all adapt practices from anthropics/knowledge-work-plugins
([github.com/anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins),
Apache-2.0). They are restated here in this pipeline's terms; none of
its text is copied.

## Graduation

This skill stays at draft until a paired ablation on a real repo — the
same tasks with the managed block present and absent — reports pass
rate, tokens and steps. The evidence predicts the win, if any, is
efficiency rather than correctness; report whichever it is.
