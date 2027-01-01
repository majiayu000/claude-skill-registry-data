---
name: anim-review
description: "Measure an animated combat move against its constraints and every owner rule, then ask the owner's verdict on the rendered clip and hand it to /kodflow-gamedev:anim-feedback. Samples three.js or Godot clips into pose tracks; reports evaluated/total, never a pass it could not measure."
when_to_use: Use once a move designed with /kodflow-gamedev:move has been animated or changed, before calling it done, and whenever the owner wants to judge a clip.
argument-hint: '<move-slug> [--clip <name>] [--track <pose.json>]… [--view 3d|iso|profile]'
model: inherit
effort: medium
allowed-tools:
- Read
- Glob
- Grep
- Agent
- Skill(kodflow-gamedev:anim-feedback)
- Skill(kodflow-gamedev:anim-feedback *)
- AskUserQuestion
- Edit(docs/anim/**)
- Edit(//tmp/kodflow-anim-review.*/**)
- Edit(//private/tmp/kodflow-anim-review.*/**)
- Edit(//**/var/folders/**/kodflow-anim-review.*/**)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py:*)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/check-constraints.py:*)
- Bash(node:*)
- Bash(godot:*)
- Bash(git rev-parse:*)
- Bash(git -C:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh:*)
- Bash(shasum:*)
- Bash(sha256sum:*)
---

# /anim-review — measure, then ask the owner

$ARGUMENTS

A clip is judged twice: by the checker, against the constraints the panel
wrote and the rules the owner confirmed, and by the owner, who watches it.
The checker never stands in for the owner; it tells them what it measured
and what it could not.

## Paths of this run

!`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh anim-review 2>&1 || true`

`ROOT` is the project, `SCRATCH` a new, empty directory for this run only.
Without these two lines above, run
`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh anim-review` once.
On Windows no path rule covers `SCRATCH`: writing a file there asks, and `-p` refuses it.
Shell variables do not survive to the next command: below, `<root>` and
`<scratch>` stand for these two values. Write them out in every command, file
path and brief. A project path that holds `$`, a
backquote, `"` or `\` goes between single quotes there, not double ones: the
shell would change it (write a `'` in it as `'\''`).

## 1. Preconditions

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py build --root "<root>"
```

- `build` first, as in `/kodflow-gamedev:move`: a named failure stops the
  review.
- `docs/anim/<slug>.constraints.json` must exist (`/kodflow-gamedev:move`
  writes it). Record its sha256 **before sampling**; the same file, unchanged, is what
  every track of this review is measured against. If it changes during the
  review, the review is void: start again.

If the main thread may not write in this repository (kodflow-hooks refuses
with `[motif:root]`, or the session context says that code in a repository goes
to a subagent, in whatever language), do not retry. Hand the exact text, the
file names and the commands to the running subagent of the epic, or dispatch
one (`general-purpose`, model `sonnet`, effort `medium`, its prompt opening with
`[general-purpose-ok]`) with its own worktree
on the branch of `../_shared/trail.md`: the files go in that pull request.
Otherwise write directly in the working tree; the trail step carries the files
to their branch.

## 2. Pose tracks

With `--track`, use the files given. Otherwise sample, per
`docs/anim/sampling.json` (`../_shared/templates/sampling.example.json`
shows the shape), every clip the move names:

- three.js, adapter or GLB:
  `node "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/sample-threejs.mjs --adapter <adapter> --rig-map docs/anim/rig-map.json --clip <clip> --fps <fps> --out "<scratch>/<clip>.pose.json"`
  (`--glb <file>` instead of `--adapter`, run from the project, which
  provides `three`).
- Godot: `godot --headless --path "<root>" --script "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/sample-godot.gd -- --scene <scene> --rig-map docs/anim/rig-map.json --clip <clip> --fps <fps> --out "<scratch>/<clip>.pose.json"`.

A sampler that fails is reported with its message; nothing is guessed in its
place. The adapter is the project's code: when it is missing, ask
`kodflow-gamedev:engine-specialist-threejs` (or `-godot`) for one and show it
to the owner — this skill does not write project code.

## 3. Measure

Find the previous review of this clip first: the newest
`docs/anim/runs/*-<slug>-*.json` whose `slug` and `clip` are the same and that
has `values`. Pass it as `--baseline`; without one, leave the option out.

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/check-constraints.py --constraints "<root>/docs/anim/<slug>.constraints.json" --track "<scratch>/<clip>.pose.json" [--track …] --view <view> [--baseline "<root>/docs/anim/runs/<previous run>.json"] --json > "<scratch>/report.json"
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py export --root "<root>" --out "<scratch>/owner.constraints.json"
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/check-constraints.py --constraints "<scratch>/owner.constraints.json" --track … --status confirmed --allow-unevaluated --json > "<scratch>/owner-report.json"
```

- After every export, name each rule it skipped, with its reason, as an owner
  rule not measured.
- If the export says 0 confirmed constraints, skip the second check and report
  "no confirmed owner rule yet". It is neither a pass nor a fail.
- Every **confirmed** owner constraint is measured on these tracks, whether
  or not an agent's digest showed it (a constraint for another clip is
  reported unevaluated, which is why `--allow-unevaluated` is there).
- Report to the owner, in this order: `evaluated/total`; each hard failure
  with its value and threshold; with a baseline, each soft one in
  `newly_failed`, with its `previous` value, then `newly_passed`, then each
  failed soft constraint listed in `baseline.not_compared`, one line with its
  value and threshold, marked "new or changed, not compared"; the other soft
  failures as a count (without a baseline, one line each); each unevaluated
  constraint with its reason. A run with `evaluated < total` is not a pass,
  whatever else it says. A newly failed soft constraint is a signal for the
  owner, never a verdict.

## 4. Keep the numbers

Write `<scratch>/run.json`: `slug`, `agents` (`[]`), `verdict` (`"pending"`),
`clip` (the clip, or the sorted list of them), and `owner_rules` (`evaluated`,
`total` and `hard_failed` of the owner report, or `"no confirmed owner rule
yet"`). Then, whether or not somebody is there to answer:

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py record-run --root "<root>" --file "<scratch>/run.json" --report "<scratch>/report.json"
```

`--report` adds the measured values to the record. The line it prints is the
run file: the next review compares with it.

## 5. The owner's verdict

Render the clip with the project's `render` command when `sampling.json`
names one, and give the owner its path. Then one `AskUserQuestion`:

- **Good** — keep it as is.
- **Bad** — something reads wrong (ask what, in their words, as the
  free-text answer).
- **Good with a reservation** — keep it, and record what to watch (ask for
  both: what to keep, and the reservation).

An option chosen without words: ask for them in one sentence.

No verdict without the owner: in a non-interactive run, dispatch the subagent
of `../_shared/trail.md` for the run file and stop, verdict `pending`.

## 6. Hand over

Invoke `kodflow-gamedev:anim-feedback` with the slug, the verdict, the
owner's words verbatim, the clip, `<scratch>/report.json`, the constraints
sha256 and the name of the run file. "Good with a reservation" is one call with
`--verdict good`, the words on what to keep, and `--reservation "<the
reservation>"`: two records, since a rule is either good or bad. It writes the
ADR, records the verdict and persists the trail.
