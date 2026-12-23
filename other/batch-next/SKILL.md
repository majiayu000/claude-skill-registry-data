---
name: batch-next
description: Judge a list of open rows for one fix-loop run — each is `in`, `ruling`, `fixed` or `out`, with a one-line reason — and answer as a JSON list, changing nothing. Run by `scripts/batch-prep.mjs`; use when asked to prep the next batch.
disable-model-invocation: true
---

# Batch next

Each row marked `in` becomes one unattended session that costs over a dollar and lands its fix in the working tree. The job is to keep out the rows that session would hand back. The arguments are the rows, each with its register text and what it cites. **You read and answer; nothing is edited, closed or filed.** With no rows in the arguments, say that `bun scripts/batch-prep.mjs` runs this, and stop.

## 1. Read each row against the code

Three questions, in this order, and the first that settles the row ends its reading:

1. **Is the defect still in the code?** Open what the row names, by function rather than whole file. The register drifts: a row can be fixed by a commit that never closed it. `git log -S'<identifier>' --oneline -- <path>` finds that commit.
2. **Does the fix need a choice nobody has made?** An option to add, a noun to coin, two designs the row itself lists, behavior another package would have to follow. A ruling it cites may have made the choice already: `rg -F 'id="fjs-d123"' DECISIONS.md`.
3. **Does the fix sit in this repository, and can a session prove it?** A device, a paid account, a vendor's console or another repo is not reachable from a lane.

A few calls per row is enough. You are deciding whether to spend a session on it, not writing the fix.

## 2. Give the verdict

| Verdict | When | Also carries |
| ------- | ---- | ------------ |
| `in` | the defect is in the code and the fix has one shape | |
| `ruling` | question 2 found a choice | `question`: the open `FJS-D###` holding it, or the question itself in one sentence |
| `fixed` | the code already does what the row asks | `evidence`: what fixed it, with `file:line` and the commit or test. It becomes the closed row's How column, so write it to be read there |
| `out` | question 3 said no, or the row is too large for one session | |

`why` is one plain sentence about this row, for an owner scanning thirty of them: what is broken and where, or what stops it. "Still present" alone says nothing.

`fixed` needs lines you read. Where you only suspect it, the row is `in`: its session reproduces the defect first, and closes it when it cannot.

## 3. Answer

End with one fenced block and nothing after it, a verdict for every row given:

```json
[
  { "id": "FJS-1", "verdict": "in", "why": "…" },
  { "id": "FJS-2", "verdict": "ruling", "why": "…", "question": "FJS-D9" },
  { "id": "FJS-3", "verdict": "fixed", "why": "…", "evidence": "…" }
]
```
