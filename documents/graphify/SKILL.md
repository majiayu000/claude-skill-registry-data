---
name: graphify
description: "Decide whether a derived graph view of the markdown earns its cost, scope it, build it with the graphify CLI, and land it on the desk marked disposable, with the findings in chat: god nodes, communities, orphan clusters, an HTML view and a crawlable MOC. The graph is DERIVED and never a source of truth: canonical links live in the markdown, and every finding worth keeping goes back as a proposed wiki-link. Not for: answering a question (query), repo defects such as orphans, drift, contradictions or missing provenance (brain-lint, the single auditor), navigation (index.md), compacting a doc (fold), writing pages (ingest, save)."
when_to_use: "'show me the graph', 'graph view of the repo', 'what shape is this folder?', 'god node', 'community detection', 'MOC', 'fammi il grafo di questa cartella', 'come si raggruppano i documenti?', 'cosa si rompe se sposto questa cartella?', '/graphify'. Before a restructure, to see what a folder move would break; onboarding someone to an area with one picture; checking whether an area composes from the foundations or sits beside them. Not when a single fact is wanted: that is query, always cheaper."
goal: "Buy a view of the shape of the brain, only when the shape is the question."
outcome: "the derived view at 12-workspace/06-sources/research/graph/YYYY-MM-DD-{scope-slug}/, git-ignored with the desk, plus the findings in chat. Or a STOP record in .claude/skills/graphify/memory.md"
inputs:
  required: [scope-path, question]
  recommended: [prior-view, exclusions]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: []
feeds_into: [save]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# graphify, the graph view

The graph is derived and disposable. Delete the whole view and nothing is lost: it rebuilds from the pages. If that test would fail, a relation leaked into the graph and the fix belongs in the markdown, never in the builder. This skill decides the when, the scope and the where; the `graphify` CLI does the building, and none of its logic is copied here.

## How it works

### Stop 0, memory, then earn the cost

Read [[.claude/skills/graphify/memory.md]] first: its learnings patch the stops below.

Answer in one line: what will this view show that [[index.md]] plus `query` cannot? The default is no:

- one fact, about an account, a page or a number: `STOP: answerable by query`;
- a repo defect to find or fix, orphans, drift, missing provenance: `STOP: a repo defect`, routed to `brain-lint`;
- a scope too small for clustering to say anything, under about thirty docs: `STOP: corpus too small`.

### Stop 1, declare the scope

One view per question, over the folder the question names: a graph over `02-wiki/` answers a different question than one over the whole tree. `12-workspace/` and `09-sources/raw/` stay out unless the question names them. No folder named and none implied: propose one and wait; no answer is `STOP: scope not declared`. The scope in and out goes in the view's header, because a view without its scope is unreadable a week later.

### Stop 2, build with the CLI

Run the `graphify` CLI directly over the declared scope, with `--wiki` when a crawlable MOC is asked for. It produces the extraction, the communities, the god nodes, an EXTRACTED, INFERRED and AMBIGUOUS audit trail, HTML, JSON and `GRAPH_REPORT.md`. Calling the CLI rather than a skill of the same name means the run never depends on which `/graphify` a session resolves. The CLI is not installed: `STOP: builder not installed`, naming it, nothing built. The first build that succeeds fills the Graph builder row of [[.claude/tools/connections.md]]: graphify, its CLI run locally, telemetry checked and off, `connected`.

On demand only, never on a schedule: a view nobody asked for is a view nobody reads. When a view of the same scope already exists, rebuild it with `--update` instead of a second full build.

### Stop 3, land it and mark it derived

Move the output from the builder's default folder to `12-workspace/06-sources/research/graph/YYYY-MM-DD-{scope-slug}/`. It stays on the desk, git-ignored, because a derived view is bench material. Write the disposability header on what lands: scope in and out, the date and commit it was built from, the flags used, and one line stating the view is rebuildable and authoritative for nothing. An unmarked graph in a repo is read as truth within a week.

### Stop 4, read the view

- **God nodes**: what everything leans on. Check each one is a foundation and grounded, [[.claude/rules/knowledge-format.md]] section 4. A god node that is a desk note is a finding.
- **Communities**: candidate boundaries, compared with the areas of [[02-wiki/CLAUDE.md]]. A community crossing two areas is a question about the split, not an answer.
- **Orphans**: counted and handed to `brain-lint`, never fixed here.
- **INFERRED edges**: the builder guesses. An inferred edge is a hypothesis until a person writes it into the markdown.

### Stop 5, back into the markdown

This skill writes no page. Each finding worth keeping is one line, the relation and the page and claim where its wiki-link belongs, handed to [[.claude/skills/save/SKILL.md]], which routes it: a free-write page gets the link, a foundation or wiki page gets a proposal. A relation that lives only in the view does not exist: the next rebuild can drop it.

## Output

The view at `12-workspace/06-sources/research/graph/YYYY-MM-DD-{scope-slug}/`, and in chat, always these blocks:

```
## View
scope in: <paths>   scope out: <paths>   built from: <date or commit>   flags: <flags>
home: <path>        status: DERIVED, disposable, authoritative for nothing

## Findings
- god nodes: <nodes>, and whether each is a grounded foundation
- communities: <count>, and where they disagree with the 02-wiki areas
- orphans: <count>, handed to brain-lint

## Back into the markdown
- <relation> -> <the page and claim where the wiki-link belongs>
```

**STOP record**, in chat as `STOP: graphify, <reason>. No graph built.` and as a dated row `YYYY-MM-DD | scope | reason` under `## STOP records` of [[.claude/skills/graphify/memory.md]]: `answerable by query` · `a repo defect` · `corpus too small` · `scope not declared` · `builder not installed`.

## References

- Memory, learnings and STOP records: [[.claude/skills/graphify/memory.md]]
- The catalog, the map the graph does not replace: [[index.md]]
- The areas a community is compared with: [[02-wiki/CLAUDE.md]]
- Ground, and why a derived graph holds no truth: [[.claude/rules/knowledge-format.md]]
- The desk, where the view lands: the door of `12-workspace/`
- The router of a finding back into the markdown: [[.claude/skills/save/SKILL.md]]
