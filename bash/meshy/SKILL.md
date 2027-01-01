---
name: meshy
description: "Generate a character, weapon or prop with Meshy for the game: the asset agent writes the request, the owner approves the credits, meshy.py creates, polls and fetches the GLB with its licence, then the agent and the rig specialist judge it and prepare the retarget."
when_to_use: Use when the owner wants a 3D asset from Meshy (text, concept art or several views) in a project that enables kodflow-gamedev, or wants a Meshy result already fetched judged against the rig.
argument-hint: '<asset-slug> --kind <character|weapon|prop> [--from text|image|multi-image] [--image <path>]... [--plan <free|pro|premium|ultra|studio|enterprise>] [--judge <task-id>] "<what the owner wants>"'
model: inherit
effort: medium
allowed-tools:
- Agent
- Read
- Glob
- Grep
- Edit(docs/anim/**)
- AskUserQuestion
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py":*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh:*)
- Skill(kodflow-gamedev:anim-feedback)
- Skill(kodflow-gamedev:anim-feedback *)
---

# /meshy — a generated asset the game can use

$ARGUMENTS

Meshy spends the owner's credits and returns files that expire in three
days, under a licence that depends on the owner's plan. The asset agent
writes the request and judges the result; `meshy.py` is the only thing that
talks to the API; the main thread writes the files. The API facts are in
`../_shared/meshy-api.md`, the licence rule in `../_shared/licence-policy.md`
(section *Meshy outputs*): read them, do not restate them.

## Paths of this run

!`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh meshy 2>&1 || true`

`ROOT` is the project, `SCRATCH` a new, empty directory for this run only.
Without these two lines above, run
`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh meshy` once.
Shell variables do not survive to the next command: below, `<root>` and
`<scratch>` stand for these two values. Write them out in every command and
file path, and `${CLAUDE_PLUGIN_ROOT}` as it stands. A project path that holds `$`, a
backquote, `"` or `\` goes between single quotes there, not double ones: the
shell would change it (write a `'` in it as `'\''`).

## 0. Arguments

- `<asset-slug>`: kebab-case (`hero-ronin`, `kopis-bronze`, `field-banner`).
- `--kind` is required; missing, ask with `AskUserQuestion` (character,
  weapon, prop). In a non-interactive run (`-p`), stop with the usage line.
- `--from`: `image` when `--image` is given once, `multi-image` when two to
  four times, else `text`.
- `--plan`: the owner's Meshy plan; else the project `CLAUDE.md` line that
  states it; else ask with `AskUserQuestion`: free, pro, studio, enterprise. The
  question text names premium and ultra, which the owner can type (every paid
  plan has the same licence). Never guess it: it decides the licence, and
  `meshy.py` refuses an undetermined one.
- `--judge <task-id>`: skip to step 5 on a task already created and fetched.

## 1. Preconditions

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" key
```

The key is never printed, passed as an argument or written anywhere. Missing:
tell the owner to export `MESHY_API_KEY` in the shell that starts Claude Code,
and stop after the dry run of step 3.

A task already created for this asset is kept in
`.cache/meshy/tasks/<task id>.json` (endpoint, parameters, prompt). When one
holds this request, offer to resume it at `wait` or `fetch` before asking for a
new one: its files expire three days after it finishes.

If the main thread may not write in this repository (kodflow-hooks refuses
with `[motif:root]`, or the session context says that code in a repository goes
to a subagent, in whatever language), do not retry. Hand the exact text, the
file names and the commands to the running subagent of the epic, or dispatch one
(`general-purpose`, model `sonnet`, effort `medium`, its prompt opening with
`[general-purpose-ok]`) with its own worktree: the
request files, the judgement, the GLB and `art/meshy/manifest.json` go in its
pull request. `create` and `wait` stay here, they write only in the ignored
`.cache/meshy/`; the subagent copies `.cache/meshy/tasks/<task id>.json` to its
worktree, then runs `fetch` with that worktree as `--root`. Otherwise write
directly.

## 2. The request

One `Agent` call, `subagent_type: "kodflow-gamedev:asset-specialist-meshy"`,
with the brief of `../_shared/templates/brief.md` (role `asset`, mode
`brief`), plus: the kind, the input and its image paths, the plan, the
project's art-direction files and triangle budget when the project has them,
and the owner's words verbatim. It returns `meshy_request` (endpoint,
params, the steps after it, the credits).

Write `meshy_request.params` as is to
`docs/anim/assets/<slug>.request.json`, and each step of `then` to
`docs/anim/assets/<slug>.<n>.<endpoint>.request.json`.

## 3. Dry run and the owner's go

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" run --dry-run --endpoint <endpoint> --params "<root>/docs/anim/assets/<slug>.request.json" --plan <plan> --asset <slug> --root "<root>"
```

Then run `create --dry-run --endpoint <endpoint> --params "<file>"` on the file of
each step of `then`. The `credits` each dry run prints is the price of that very
request: show it, not the agent's own figure. `null` means that the script has
no price for this request, and `create` and `run` refuse it: say so, and give
the pricing page (`../_shared/meshy-api.md`, *Credits per request*). A request
refused by the dry run goes back to step 2 with the script's words.

Show the owner: the endpoint, the prompt, the parameters that matter
(`ai_model`, `texture_model`, polycount, pose, PBR, formats), the credits of
every step and their sum, and the licence the dry run prints. With the key set, run `balance` and show the credits left
next to the credits asked; not enough: stop.

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" balance
```

When `then` holds a paid step, say that the chain pauses after the first
result for the owner to look at it. Ask with `AskUserQuestion`: go, change the
request (back to step 2 with their words), or stop. **No go, no call**: in a
non-interactive run, stop here.

## 4. Create, wait, fetch

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" create --endpoint <endpoint> --params "<request file>" --root "<root>"
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" wait   --endpoint <endpoint> --task-id <id> --max-wait 3600 --root "<root>"
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" fetch  --endpoint <endpoint> --task-id <id> --plan <plan> --asset <slug> --root "<root>"
```

- Run `wait` with `run_in_background: true`: the session is told when it
  exits, so do not poll and do not start a second wait. Exit 0: `fetch`.
  Exit 3: an hour has passed, tell the owner and keep the id. Exit 1: report
  the script's words. Never `create` again for the same request.
- A `create` with no answer, or a 5xx, may still have made a charged task:
  run `list --endpoint <endpoint>` and show the owner the entries whose
  `created` is not before the "sent at" time of the error (both in UTC, to the
  second). Resume the matching one at `wait`. Create again only on the owner's
  word, asked with "this costs <n> credits, on top of the first task if it was
  charged".
- When `then` holds a paid step, `fetch` the first result and `inspect` it
  before that step. Show the owner the file path, the triangle count, the
  size and the height axis next to what was asked, with the credits still to
  be spent, and ask with `AskUserQuestion`: continue, change the request
  (back to step 2), or stop. Always ask: the shape can be judged only by eye.
- A step of `then` waits on the task before it: put that task id in its
  request file (`input_task_id` or `rig_task_id`), then create, wait and fetch
  it the same way. When anything else in that file changed since the owner's go,
  run its dry run again and ask with the new price.
- `fetch` keeps the GLB by default (`--outputs` takes globs on output
  labels, such as `*glb*,texture_urls.*`). Files land in
  `art/meshy/<sha256>.<ext>` with `art/meshy/manifest.json`.

## 5. Judge

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/_shared/scripts/meshy.py" inspect "<root>/art/meshy/<sha256>.glb"
```

In one message, in parallel:

- `asset-specialist-meshy`, mode `judge`, with each `inspect` report and
  manifest entry, the request, and the rig map path;
- for a weapon or a rigged character, `kodflow-gamedev:rig-specialist-ik`
  (role `rig`), with the `inspect` reports, the rig map, and for a
  character the question to settle: the retarget of the Meshy skeleton
  (joint names from `inspect`) to the project rig.

When the asset agent's `retarget.questions_for_rig` raises what the rig
specialist did not answer, send them to it once more. Write both answers
to `docs/anim/assets/<slug>.judgement.json` (`{"asset": …, "rig": …}`).

## 6. Hand over

Tell the owner: the verdict (`accept`, `repair` with the repair, `regenerate` with
the new request), the files and their licence from the manifest, the credits
consumed, and the attribution when the licence asks for one. Import into the
engines is the project's code: name the file and the settings the review
gave, change no scene. `art/meshy/` goes through the owner's normal review;
`docs/anim/assets/` goes to the trail PR (`../_shared/trail.md`).

Last, ask with `AskUserQuestion`: good, bad, or nothing to note. On good or
bad, call `kodflow-gamedev:anim-feedback` through the `Skill` tool with
`<asset-slug> --verdict <good|bad>`, the scope `area:asset` and the owner's
words; the subject is `docs/anim/assets/<slug>.judgement.json`. In a
non-interactive run, skip it.
