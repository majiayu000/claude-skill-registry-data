---
paths:
  - "skills/**"
  - "evals/**"
---

# Skill Rules
- Keep `skills/claude-ready/SKILL.md` under 120 lines with `disable-model-invocation: true` (validator enforces).
- Any behavior change in `SKILL.md` needs a matching update in `evals/evals.json`, and a manual run of `/claude-ready` against at least one real repo.
- Do not add skills that duplicate bundled Claude Code workflows (`/init`, `/doctor`, `/verify`, `/code-review`, `/ship`).
