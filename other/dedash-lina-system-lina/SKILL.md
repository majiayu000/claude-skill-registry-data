---
name: dedash
disable-model-invocation: true
description: "Remove the em and en dashes an agent drops into running prose where a comma, colon, parentheses or a sentence break belongs, from a user-owned scope, keeping hyphens, ranges and dashes that separate a label from its text."
---
Remove the em and en dashes standing in for other punctuation inside running prose, one occurrence at a time, and leave every hyphen, range and label separator alone.

## Goal & Workflow
Clean em dashes (`U+2014`, `U+2015`, `U+2E3A`, `U+2E3B`) and misuse of en dashes (`U+2013`) in running prose within the human-owned scope (widen it only to more of the person's own prose in files Git tracks with no uncommitted change, and name each file added), leaving hyphens (`U+002D`), ranges (`1990–2000`), and label separators intact.
1. **FIND:** from this skill's folder run `node scripts/find.mjs <paths...> [--json]` (`0` no in-sentence dash, `3` >=1 in-sentence dash, `2` usage error -> fix and rerun; hyphens never appear).
2. **READ each slot:** script slots are leads, sentence decides: `sentence` (replace unless proven unseen label, then report); `label` (after bold lead, heading segment 1, or short alt/title/aria-label tagline -> keep; later dashes on the same line are `sentence`); `range` (en dash between digits or unspaced words -> keep); `protected` (code fences, inline code, URLs, other attributes, quoted words -> keep verbatim).
3. **REPLACE per role:** *parenthetical aside* -> commas/parentheses; *appositive* -> colon/comma; *abrupt turn* -> full stop/semicolon/comma; *false-conjunction break* -> rewrite with real connective (`and`/`but`/`because`/`so`).
4. **RE-READ & REPORT:** fix rhythm, dangling punctuation, doubled spaces, or lost connectors in changed sentences; re-run step 1 until `sentence` is 0 (or reported judgment calls). Report scope, before/after per-slot counts, replacements by role, judgment calls, and each changed file with the commit before the change, which undoes it.

## Rules & Verification
- Run last after rewrites (rewrites reintroduce dashes); remove no other tell. Never alter `label`/`range`/`protected` dashes, do blanket sweeps, or replace em dashes with hyphens. Edit UTF-8 (`PYTHONUTF8=1` for Python) per occurrence; report MISS if none found. Preserve author voice.
- Confirm: scope stayed user-owned; only in-sentence dashes changed by grammatical role; label/range/protected counts unchanged; report includes counts and judgment calls.
