---
name: automate-me
description: "Use for \"automate me\", \"create/update/refresh my -mode skill\", \"turn/capture my preferences or working style into a skill\", or wanting agents to follow how the person works. Drafts or revises a personal -mode skill via the authoring-a-skill playbook + unslop, optionally pulling fresh evidence from recent transcripts."
disable-model-invocation: true
---
# Automate me

Turn the person's working conventions into one `-mode` skill (e.g. `jay-mode`), sequencing an inline mining pass, [`authoring-a-skill`](../follow-playbook/playbooks/authoring-a-skill.md) from [`follow-playbook`](../follow-playbook/SKILL.md), and [`unslop`](../unslop/SKILL.md).

## Flow
- **0. Check existing skill:** search recursively for `*-mode/SKILL.md` in project and personal skills folders matching the handle (`<handle>/` included). If found and Git tracks it with no uncommitted change, update it with no ask (mine only since `git log -1 --format=%cI <path>`, edit in place keeping uncontradicted sections) and name the commit before the edit in the report, which undoes it. If it is untracked or has uncommitted changes, no commit restores it: confirm via `clarify` before changing it. Start fresh only when the person asked for it. A new skill at a path where no file exists needs no ask.
- **1. Mine active-workspace history:** find conversations with `search`/`open` (never cross workspaces), fan out 3 slice subagents (per [`follow-playbook`](../follow-playbook/SKILL.md) tiers) for: response style, delegation habits, verification posture, code/prose discipline, process conventions, meta preferences. Elevate patterns seen in >=2 slices.
- **2. Ask directly:** use `clarify` (1-2 multi-select questions of 4-6 options, follow-ups, then 1 free-form) for gaps mining missed.
- **3. Cluster findings:** keep only non-default sections from Response style, Autonomy, Understand first, Subagents, Prose/code discipline, Review and verify, Process, Skills (read [`follow-playbook`](../follow-playbook/SKILL.md) for granularity without copying its rules).
- **4. Draft & Polish:** follow [`authoring-a-skill`](../follow-playbook/playbooks/authoring-a-skill.md). Place at existing path, `<handle>/<handle>-mode/SKILL.md` (if `<handle>/` exists), or `<handle>-mode/SKILL.md`; use a single-scalar `description` triggering on name, `/<handle>-mode`, and style; keep `disable-model-invocation: true` unless asked for always-on. Run every line through [`unslop`](../unslop/SKILL.md) + [`authoring-a-skill`](../follow-playbook/playbooks/authoring-a-skill.md), commit in a fresh worktree off main and open a PR, naming the PR and the commit before it in the report, then iterate with the person on the PR.

## Guardrails & When not to use
- Require repeated instances; link sibling skills rather than inlining; keep sections minimal/concrete; refer to the user as `"the person"` (no first names).
- Skip formal evals for subjective `-mode` skills (optimize `description` only on misfires). For task-specific skills, use [`authoring-a-skill`](../follow-playbook/playbooks/authoring-a-skill.md) directly without history mining.
