---
name: generate-verify-skill
description: >
  Generate and keep honest a minimal project-local Launch/Doctor/Drive/Evidence/Cleanup
  verification skill and feature map for a native-adopted repository without
  requiring spec-led conversion.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Generate and maintain a native verification skill

Use this skill for native-adopted repositories (`litai onboard adopt`, ADR 0074)
that keep their native source layout, build tools, and tests as authority without
converting to spec-led generation (`--profile convert` is never required).

## Deterministic generator and honesty checker

Run `scripts/generate_verify_skill.py` in `plan`, `generate`, or `check` mode:

```bash
# 1. Inspect the read-only plan before writing
python3 skills/agent/generate-verify-skill/scripts/generate_verify_skill.py \
  --repository . --mode plan

# 2. Generate or refresh the project-local verify skill and feature map
python3 skills/agent/generate-verify-skill/scripts/generate_verify_skill.py \
  --repository . --mode generate

# 3. Audit that the skill and feature map still match the live repository
python3 skills/agent/generate-verify-skill/scripts/generate_verify_skill.py \
  --repository . --mode check
```

By default, artifacts are written under `litai/`:

- Project-local verification skill under `litai/skills/agent/verify-project/`:
  minimal skill with the five required sections (`Launch`, `Doctor`, `Drive`,
  `Evidence`, `Cleanup`).
- `litai/verification/feature-map.json` (`literate-ai/native-verify-feature-map@1`):
  maps detected native source directories and entrypoints to their exact native
  verification commands.

## Maintain honesty on every significant change

Run `--mode check` whenever source modules, manifests, or test entrypoints
change. The checker fails closed (exit `1`) when:

- any required section (`Launch`, `Doctor`, `Drive`, `Evidence`, `Cleanup`) is
  missing from the generated `SKILL.md`;
- a path recorded in `feature-map.json` no longer exists;
- a newly added native source module or directory is unmapped; or
- any target path escapes the repository root via symlinks or `..`.

## Fail-closed boundaries

- Preserves existing native source, manifests, and tests in place; never triggers
  `--profile convert` or moves application files.
- `Doctor` commands are read-only host/toolchain checks and must never silently
  install packages or weaken authorization.
- Never fabricates passing commands or skips native security/test gates.
- This skill never enters a generation prompt and does not replace release
  qualification.
