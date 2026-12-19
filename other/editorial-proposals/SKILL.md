---
name: editorial-proposals
description: Walk a user through a multi-item editorial change set (essay edits, copy reviews, configuration changes) with per-item BEFORE/AFTER previews via AskUserQuestion, applying only approved items. Use when you have 5+ discrete edits and the user's voice or judgment matters per item.
---

# Editorial Proposals with Batched Approval

## When to use

You have 5+ discrete proposed changes — not a single atomic refactor — where:

- The user's voice, judgment, or domain expertise determines whether each individual change is right
- The cost of a wrong edit applied unilaterally is higher than the friction of asking
- Changes are independent enough that you can apply some and skip others

Real examples:

- Multi-essay editorial edits (H2 conversions, in-body links, structural inserts) — 16 items across 5 blog posts
- Per-section copy review on a sales page rewrite
- Multi-file refactor proposals where each file has independent tradeoffs
- Consulting-engagement scoping where each provision is a separate decision

## When NOT to use

- Single atomic change — just do it, or use ExitPlanMode
- Mechanical refactors where every site is the same (rename, type fix)
- Bug fixes — just fix it
- Things where the user has already said "just do it"

## How to use

### 1. Draft all proposals to a workspace file FIRST

Write a single Markdown file (e.g., `.seo-audit/EDITORIAL-PROPOSALS.md`, or a `PROPOSALS.md` beside the material it reviews). For each item:

- **BEFORE** — exact current code/copy, in a code block
- **AFTER** — exact proposed change, in a code block
- **WHY** — 1-2 sentences on the rationale
- **Approval checkbox**: `[ ] APPROVE   [ ] REJECT   [ ] EDIT BELOW`

Number items so they can be referenced later (`E1/H7-1`, `Item 4`, etc.).

### 2. Walk the user through with AskUserQuestion previews

`AskUserQuestion` supports up to 4 questions per call. Batch items into rounds of 3-4. For each item:

- `question`: short description of the change
- `header`: ≤12 chars, e.g., `"E1 / H7-1"`
- `options`: `[{label: "Approve", preview: BEFORE-AFTER-WHY block}, {label: "Reject"}]`
- `multiSelect: false`

The `preview` field renders monospace markdown — users see the diff visually before clicking. **Always put the diff in the Approve option's preview, not in the question text** — the question text isn't shown alongside the option list.

### 3. Apply only approved items in a single script

Don't make 16 separate Edit tool calls — too noisy, too easy to drift. Instead, write a Python (or Elixir) script that:

```python
RENAMES = [
    ("<exact-before>", "<exact-after>"),
    ...
]

def must_replace(html, old, new, label):
    n = html.count(old)
    if n != 1:
        raise SystemExit(f"[{label}] expected 1 occurrence of {old!r}, found {n}")
    return html.replace(old, new, 1)
```

The `n != 1` assertion is critical — silent multi-match or zero-match is how diffs go wrong.

### 4. Run tests and verify

Always run the project's test suite after applying. For voice / content edits, also browser-verify on at least one rendered page (use the project's browser-verify pattern if it has one).

## Anti-patterns

- ❌ Apply changes before asking ("I'll just do them and you can revert")
- ❌ One giant `AskUserQuestion` with 16 items — batch to 3-4 per call
- ❌ Write the AFTER inline in chat without a workspace file — user can't reference back
- ❌ Skip the BEFORE-string verification — assertion-fail loudly on mismatch


