---
name: skill-compare
description: Compares two Claude Code skills (or plugins) side by side using only checkable facts - safety scan, hooks, MCP servers, code files, outside hosts, pre-approved tools, description quality, stars, last update and license. Use when the user asks which of two skills to install, says "skill A or skill B", "compare these skills", or pastes two skill links.
allowed-tools: Read, Grep, Glob
---

# skill-compare

Helps the user choose between two skills that do a similar job. Every row in the comparison comes from the skills' own files or from GitHub, with its source shown, so the choice rests on facts rather than on how each README sells itself. Nothing from either skill is installed or run.

## How to run it

The script is `scripts/compare.py` next to this file and needs only Python 3. It bundles the same checker as vet-skill (`vet.py` and `rules.json`). Run it with the Bash tool and ask the user before you do, as for any other command.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/compare.py" OWNER/REPO-A OWNER/REPO-B
python3 "${CLAUDE_SKILL_DIR}/scripts/compare.py" https://github.com/o/r/tree/main/skills/x https://github.com/o2/r2
python3 "${CLAUDE_SKILL_DIR}/scripts/compare.py" ./folder-a ./folder-b --local a --local b
```

Add `--json` to get the raw data. If a download is blocked where you are running, ask the user, clone the repo with `git clone --depth 1` into a temporary folder, and pass that folder with `--local`.

## What to tell the user

1. Show the table as printed. Do not add rows the script did not produce.
2. Read both SKILL.md files with the Read tool and describe, in two or three sentences each, what each skill actually tells Claude to do. Point out real differences in scope (for example, one only reads PDFs, the other also fills forms).
3. If either side has HIGH or MEDIUM findings, open those lines and explain them in plain words before anything else.
4. Give a recommendation tied to the table: for example, "B, because A adds a hook that runs on every session and B does the same job without one." If the facts are close, say so and ask what matters more to the user (fewer permissions, more features, active maintenance).

Do not call either skill "safe". Stars and recent pushes show popularity and activity, not quality; say that if they decide the comparison.

## Notes

- GitHub rows are blank when the API is unreachable or rate-limited (60 requests an hour without a token). Say so rather than guessing.
- "Description says when to use it" matters because Claude decides when to load a skill from its description alone.
- To check a single skill in depth, use vet-skill: https://skillnest.dev/skills/vet-skill/
