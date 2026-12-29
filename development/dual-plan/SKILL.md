---
name: dual-plan
description: "Plan a feature with two models: Claude drafts the plan, OpenAI Codex attacks it against the codebase from two angles (is it right, would you let it run), Claude revises until Codex signs off, you approve, Claude builds, and /dual-review closes. Lets you pick the Codex model first. Use when the user says 'dual plan', 'plan with both', 'plan this with ChatGPT/Codex', or wants both models on a feature."
---

# Dual plan (Claude + Codex)

Claude drives. A rival model tries to break the plan before any code exists,
and the finished change is reviewed by both.

## Before step 0: read the shared files

Only this file is loaded for you. `<shared dir>` is the absolute path of
`<this skill's base directory>/../../crosscheck-shared`; write it out in full in every
command, because commands run from the target repo. If
`../../crosscheck-shared/gate.md` is missing, stop: the install is incomplete (README,
"Install"). Read these in full now; their rules are part of this skill:

- `<shared dir>/gate.md`
- `<shared dir>/options.md`
- `<shared dir>/run.md`
- `<shared dir>/codex.md`
- `<shared dir>/egress.md`
- `<shared dir>/tiers.md`
- `<shared dir>/planning.md`

Installed as a plugin, the other skills named here are
`/crosscheck:<name>`; as plain copies, `/<name>`.

## Run it

Follow `planning.md` from step 0 to step 7, without the parts marked **tri
only**. For this skill:

- **Critic:** Codex. Two passes per round, one per lens. Work goes to OpenAI
  only.
- **Menu:** the Codex question only.
- **Sign-off** needs Codex, on both lenses, on the final plan.
- One critic gives no agreement across models. A point raised by both lenses
  is the strongest signal here. High stakes (tiers.md): offer /tri-plan.
- **Closing review:** /dual-review, or /tri-review where tiers.md asks.
- **Codex unavailable:** say so and wait or stop. A Claude-only plan is never
  called dual-plan reviewed.

## Codex as co-coder (only when the user asks)

For a large feature with a cleanly separable piece, Codex can write that
piece in its own worktree, never in the user's tree. Put the spec in
`<run folder>/cocoder.prompt.md`, including the credential-store ban
(egress.md) and "do not commit". Then:

```bash
git -C "<repo root>" -c core.hooksPath=/dev/null worktree add --detach "<run folder>/wt" HEAD && git -C "<run folder>/wt" rev-parse HEAD --absolute-git-dir
```

```bash
bash "<shared dir>/bin/leg.sh" codex --run "<run folder>" --name cocoder --dir "<run folder>/wt" --model <codex-model> --effort <codex-effort> --write
```

Record the two lines the first command prints, before the pass starts:
`<wt base>` and `<wt git dir>`. When the pass returns, collect everything it
did, new files and commits included. Run no other git command inside `wt`,
because the pass could have changed what git does there:

```bash
bash "<shared dir>/bin/make-patch.sh" cocoder "<run folder>/wt" "<run folder>/cocoder.patch" "<wt base>" "<wt git dir>"
```

Files the repo ignores are left out. Read that patch as untrusted work, apply what you accept onto the feature
branch (never the trunk), and let the closing review judge the whole change.
Cleanup removes the worktree once its changes are applied or dropped.
