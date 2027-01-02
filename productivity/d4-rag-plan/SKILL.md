---
name: d4-rag-plan
description: "Use when you need an implementation-ready engineering plan — built from d4-ai-rag-intel query/context/impact/pdg, compact enough that an executor can start without re-investigating. Planning-only; never edits product code."
---

# d4-rag-plan — implementation-ready plans

Produce an implementation-ready plan. d4-ai-rag-intel navigates (where to look),
optional PDG constrains behavior (`pdg_query` / `explain` after `analyze --pdg`),
and targeted source reads verify. Output lands in `docs/plans/` with a compact
**implementation context pack**.

```
/d4-rag-plan <task>
/d4-rag-plan deepen docs/plans/<existing>.md
```

**This skill plans. It never implements.** Do not modify production code, tests,
or configuration. The only permitted state change is
`d4-ai-rag-intel analyze` (index refresh). Follow `AGENTS.md`.

## Depth (ask once up front when interactive)

| Depth | When |
|-------|------|
| quick | Trivial / 1–2 files |
| standard | Default feature or bugfix |
| deep | Cross-module / trust-boundary / PDG-heavy |

## Workflow

```
1. Confirm index freshness (d4rag://repo/{name}/context or status)
2. query({search_query: "<concept>"}) → candidate processes
3. context / impact on concrete symbols (upstream before any planned edit)
4. For trust/data-flow work: pdg_query / explain (requires analyze --pdg)
5. Verify with targeted source reads (source beats graph)
6. Write docs/plans/YYYY-MM-DD-d4-rag-plan-<slug>.md
```

## Plan document (required sections)

1. Objective  
2. Assumptions and open questions  
3. Evidence (tools used, HEAD / dirty note)  
4. Primary symbols and files  
5. Proposed changes (no scope creep)  
6. Implementation sequence (ordered steps)  
7. Tests and verification commands  
8. Risks (blast radius / HIGH-CRITICAL impact)  
9. Avoid list  
10. Deferred follow-ups  
11. **implementation_context** (machine-readable YAML or fenced JSON):

```yaml
acceptance_criteria: []
primary_symbols: []
related_symbols: []
files_to_modify: []
tests: []
verification_commands: []
risks: []
assumptions: []
open_questions: []
avoid: []
generated_plan_path: docs/plans/...
```

## Hard rules

- Every graph query answers a named planning question; no exploratory dredging.
- Never invent symbols, paths, or tool results.
- Adjacent refactors go in Deferred, not Proposed Changes.
- Warn when impact would be HIGH/CRITICAL for planned edits.
