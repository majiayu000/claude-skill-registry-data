---
name: claude-md-doctor
description: Trims CLAUDE.md, AGENTS.md and Cursor or Copilot rules files by token cost per turn, dead paths, and duplicate, contradictory or vague rules. Use when instruction files grow long or get ignored, or for a context diet.
---

# CLAUDE.md Doctor

Instruction files load on every turn. Each stale path, duplicated rule or "write clean code" costs tokens on every request and gives the agent less reason to follow the rules that matter. This skill measures the cost, finds the waste and rewrites the file tighter, without losing a single real rule.

Scope: quality and cost. For hidden or malicious instructions in these files, use prompt-injection-scanner. For SKILL.md files, use skills-doctor.

## 1. Scan

```bash
python3 scripts/doctor_md.py                            # this project: every instruction file, nested folders too
python3 scripts/doctor_md.py path/to/repo --json        # machine-readable
python3 scripts/doctor_md.py --svg diet.svg             # shareable "context diet" card (--theme light, --no-credit)
python3 scripts/doctor_md.py --compare CLAUDE.md.orig CLAUDE.md   # before/after tokens and score
python3 scripts/doctor_md.py --fail-below 70            # CI gate
```

Scan one project at a time: the score and per-tool totals add up everything you pass.

Exit codes: `0` report written · `1` score below `--fail-below` · `2` no instruction files found, or the card could not be written.

It reads `CLAUDE.md`, `CLAUDE.local.md`, `.claude/CLAUDE.md`, `.claude/rules/**/*.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`, `.cursor/rules/**/*.mdc`, `.github/copilot-instructions.md` and `.windsurfrules`. It skips `node_modules`, `.git`, venvs and build output. It is read-only: it never edits, runs or imports anything it scans.

**User-level files:** `--user` adds `~/.claude/CLAUDE.md` and `~/.claude/rules/`. These are personal and apply to every project, so ask before you pass it.

Per file it reports lines, characters and approximate tokens (characters / 4, which is ±20% against a real tokenizer). It also says whether the file loads on **every turn** or **on demand**:

- Every turn: root files, `.claude/rules` without `paths:`, and `.mdc` with `alwaysApply: true`.
- On demand: nested `CLAUDE.md` in subfolders, path-scoped rules, and other `.mdc` rules.

`@path` imports are resolved relative to the importing file, up to 4 hops, with cycle detection. They are counted into the importing file's cost. Imports inside code spans or fences are ignored, because Claude Code ignores them too. HTML block comments are not counted, because Claude Code strips them. Totals are per tool: the CLAUDE.md cost and the .cursorrules cost never load into the same agent.

| Finding | What it means | Confidence |
|---|---|---|
| `dead-path` | A backticked path, `@import`, `npm/pnpm/yarn/bun run X` or `make X` that doesn't exist in the repo, `package.json` or `Makefile` | high for scripts, targets and imports; medium for paths |
| `duplicate` | The same rule twice, within or across files (word-bigram similarity ≥ 0.6) | low when the two files serve different tools |
| `contradiction` | Opposite polarity on one subject ("always X" / "never X"), two package managers, tabs vs spaces, quote style, semicolons | medium; low across folders |
| `vague` | No checkable action: "write clean code", "follow best practices", "be careful" | medium |
| `default-behaviour` | Things the model does anyway: personas ("you are an expert…"), "think step by step", "don't hallucinate" | low |
| `shouting` | 5+ lines of IMPORTANT / MUST / NEVER / !!! | medium |
| `stale-version` | "React 17" when every `package.json` pins react 19 (also Next, Vue, Angular, TypeScript, Node, and others) | high |
| `secret` | A key-shaped string. Shown masked | high |
| `too-long` | Over 200 lines (the documented target) or ~3,000 tokens with imports (heuristic) | high / medium |
| `orphan-file` | A rule that never loads: an `.mdc` with no `alwaysApply`, `globs` or `description`, an empty file, or a legacy `.cursorrules` next to `.cursor/rules/` | medium / low |
| `import-cycle` | `@a.md` → `@b.md` → `@a.md` | high |

Duplicates and contradictions are only compared within one project, meaning the nearest folder with `.git`. User-level rules are compared with every project.

**Score:** 100 minus points per finding (secret 15, contradiction 8, too-long 8, import-cycle 5, dead-path 4, stale-version 4, duplicate 3, shouting 3, vague 2, orphan-file 2, default-behaviour 1). Each is weighted by confidence (high ×1, medium ×0.75, low ×0.5) and each kind is capped at 25. One more point comes off per 500 every-turn tokens above 2,000, capped at 20. The score is clamped to 0–100. It is a heuristic for tracking progress, not a grade.

**Built-in alternative:** in Claude Code, `/doctor prompt-audit` asks the model to review the same files. This script is deterministic, gives counts and a score you can gate in CI, and also covers Cursor, Copilot, Gemini and Windsurf files.

## 2. Explain

Lead with the cost: "Your CLAUDE.md plus its imports is ~2,400 tokens on every turn." Then list the findings by kind, worst first. Read every flagged line yourself before you call it a problem. Each check is a pattern match, so say which findings you think are false positives and why:

- A path the agent is told to *create* is not dead.
- `CLAUDE.md` and `AGENTS.md` repeating each other may be on purpose. Suggest one file plus an `@AGENTS.md` import or a symlink instead.
- `MUST` in an RFC-style spec is not shouting.
- Different folders may legitimately use different styles.

## 3. Propose a rewrite

Draft the new file and keep it in the conversation. Don't write it yet.

1. **Keep every real, checkable rule:** commands, paths, versions, conventions, gotchas, "never do X because Y".
2. **Merge duplicates** into one wording, in the file that loads for the tools that need it.
3. **Contradictions: ask, don't pick.** Show both lines and ask which one wins ("npm or pnpm?"). Check the lockfile and say what it suggests, but the user decides.
4. **Delete fluff:** vague rules and default behaviour. If a vague rule hides a real intent, ask for the concrete version ("clean code" → "functions under 40 lines?").
5. **Fix dead paths:** point to the file's new location if you can find it, otherwise drop the line. Fix stale versions from the manifest.
6. **Move part-time detail out:** rules for one folder go to a nested `CLAUDE.md` or a path-scoped `.claude/rules/*.md` / `.mdc` with `globs`. Long reference material goes to a separate doc the file links to without `@`, so it isn't loaded every turn. `@imports` organise a file but don't make it cheaper.
7. **Calm the tone:** replace runs of CAPS and !!! with plain imperatives. Keep one emphasis for the rule that really matters, if any.
8. **Secrets:** remove the value and tell the user to rotate it now. Removing it from the file doesn't remove it from git history.

## 4. Show the diff, then write

Show a unified diff and the token change, then wait for approval. After the user approves:

1. Back up the original next to it: `cp CLAUDE.md CLAUDE.md.orig`. The backup must sit in the same folder, so its imports and paths resolve the same way.
2. Write the new file.
3. Rerun with `--compare CLAUDE.md.orig CLAUDE.md`, plus `--svg diet.svg` if the user wants the card.
4. Report the before/after tokens and score, and anything left unresolved. Delete the `.orig` once the user is happy.

## Rules

- Never write, move or delete an instruction file without approval. Back up before writing.
- Never drop a rule you can't classify. Ask about it.
- Never resolve a contradiction yourself. The user chooses.
- Never print a secret's value. The script masks it, so do the same.
- `--user` only with the user's consent. The card shows counts only, so ask before sharing anything else from a private repo.
- Token counts are approximate and every threshold is a heuristic. Say so when you quote them. Sources: `references/sources.md`.
