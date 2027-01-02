---
name: d4-rag-review
description: "Read-only review of a PR, branch, commit range, or local changes using detect_changes, impact, and optional PDG explain. Never edits, commits, or posts."
---

# d4-rag-review — graph-backed change review

Review a change surface without editing source, committing, pushing, or posting.
Use d4-ai-rag-intel for structural evidence and source inspection for proof.

```
/d4-rag-review                     # open PR for branch, else local
/d4-rag-review 42                  # PR number
/d4-rag-review owner/repo#42
/d4-rag-review local|staged|unstaged
/d4-rag-review main...HEAD
```

Follow `AGENTS.md`. Prefer MCP over CLI.

## Resolve the target

| Input | Surface |
|-------|---------|
| PR URL / `#N` / number | GitHub PR (`gh`) |
| `base...head` / `base..head` | Range |
| Branch / tag / commit | Against default branch |
| `local` / `staged` / `unstaged` | Working tree |
| (none) | Open PR for current branch, else local |

Record base SHA, head SHA, merge-base when applicable, and repo default branch
(from remote HEAD; fall back to `main`/`master` and say so).

## Align index

If the index is stale for the review head, run `d4-ai-rag-intel analyze`
(include `--pdg` when the diff touches trust/data-flow boundaries). Prefer a
temporary worktree at the exact head SHA over switching the user’s branch.

## Evidence pass

1. `detect_changes` for the surface (`staged` / `unstaged` / `all` / `compare`).
2. For each high-risk or hub symbol: `impact` upstream (and `context` as needed).
3. Trust-boundary / input-handling diffs: `explain` and/or `pdg_query` when PDG
   tables exist; if missing, note the limitation (do not invent taint).
4. Read the actual diff and critical call sites; source beats graph.

## Optional persona lenses (same evidence, separate findings)

When the change is large or the user asks for a thorough review, report under:

- **blast-radius** — callers, processes, risk levels  
- **security** — trust boundaries, PDG/taint, secret/path handling  
- **coverage** — tests vs changed symbols  
- **correctness** — contract mismatches, missing error paths  

Do not spawn parallel agents unless the host supports them; sequential is fine.

## Output

- Verdict: approve / approve-with-nits / request-changes  
- Findings with evidence (tool result or file:line)  
- Provenance: SHAs, scopes, whether PDG was available  
- Never auto-fix; list suggested follow-ups for `d4-rag-work` if asked
