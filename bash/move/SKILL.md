---
name: move
description: "Design one combat move with a sourced panel: anatomy, the six martial areas (the declared tradition governs, the others only remark), animation craft, rig, engines. Ends with a spec and measurable constraints under docs/anim/, verdict pending."
when_to_use: Use before animating or re-animating a combat move in a project that enables kodflow-gamedev, and again when the owner rejected a move and the spec must be redone.
argument-hint: '<move-slug> --tradition <europe|antiquity|south-asia|east-asia|southeast-asia|unarmed> --weapon <weapon|none> [--clip <name>] [--engine threejs|godot|both] [--references] "<what the owner wants>"'
model: inherit
effort: medium
allowed-tools:
- Agent
- Read
- Glob
- Grep
- Edit(docs/anim/**)
- Edit(docs/adr/feedback/**)
- Edit(//tmp/kodflow-move.*/**)
- Edit(//private/tmp/kodflow-move.*/**)
- Edit(//**/var/folders/**/kodflow-move.*/**)
- AskUserQuestion
- Skill(kodflow-gamedev:reference)
- Skill(kodflow-gamedev:reference *)
- TaskStop
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py:*)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/cache-source.py:*)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/check-constraints.py:*)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/director-answer.py:*)
- Bash(git rev-parse:*)
- Bash(git -C:*)
- Bash(shasum:*)
- Bash(sha256sum:*)
- Bash(mkdir:*)
- Bash(sleep:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh:*)
- Bash("${CLAUDE_PLUGIN_ROOT}"/hooks/scripts/rules-digest.sh:*)
---

# /move — a combat move, designed by a sourced panel

$ARGUMENTS

The move is designed before it is animated. A panel of this plugin's agents
answers, each from sources it cites; the director keeps one technique whole
and turns the rest into constraints a checker measures. Nothing here touches
a clip. The run ends **pending verdict**: `/kodflow-gamedev:anim-review`
measures the clip and asks the owner.

## Paths of this run

!`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh move 2>&1 || true`

`ROOT` is the project, `SCRATCH` a new, empty directory for this run only.
Without these two lines above, run
`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh move` once.
On Windows no path rule covers `SCRATCH`: writing a file there asks, and `-p` refuses it.
Shell variables do not survive to the next command: below, `<root>` and
`<scratch>` stand for these two values. Write them out in every command, file
path and brief. A project path that holds `$`, a
backquote, `"` or `\` goes between single quotes there, not double ones: the
shell would change it (write a `'` in it as `'\''`).

Never use another directory for this run's files, and never read a file this
run did not write in `<scratch>`: an answer left by an earlier run, aborted or
not, is not a member's answer to this brief.

## 0. Arguments

- `<move-slug>`: kebab-case (`run-guard`, `diagonal-cut`, `sword-grip`).
- `--tradition` and `--weapon` are required. Ask for each one that is missing
  with `AskUserQuestion`, one question each, in one call. Area: the options are
  the three most likely areas, the game's usual one first and recommended, and
  "Another area"; the question text names the remaining areas, so the owner can
  type one. Weapon: the likely weapons for the move, `none` among them. In a
  non-interactive run (`-p`), stop with the usage line instead of guessing.
- `--engine`: default from the project — `package.json` naming `three` →
  `threejs`; `project.godot` → `godot`; both → `both`.
- `--clip`: the clip(s) to measure on; default from
  `docs/anim/sampling.json` (`moves.<slug>.clips`), else the slug.
- `--references`: also brief `reference-specialist-imagery` (see
  `/kodflow-gamedev:reference`).
- The quoted text is the owner's request, passed verbatim to every member.

Before briefing, tell the owner in one line: 11 to 13 agents, about 20 to 30
minutes, about 14 USD at list price (measured on 2026-10-31). Do not ask: typing
`/kodflow-gamedev:move` is the go. When nobody asked for this skill by name,
ask first.

## 1. Preconditions

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py build --root "<root>"
```

- `build` regenerates `docs/adr/feedback/.RULES.md` once, before any agent
  starts, so their `RULES digest` is current. A named failure (unreadable
  ADR, dangling `supersedes`, cycle, fork) **stops the run**: show it; an
  agent briefed over a broken rule set would follow rules nobody can trace.
- `docs/anim/rig-map.json` must exist. Absent: copy
  `../_shared/rig-map.example.json` to it, tell the owner it is an example
  to map to their rig, and continue — every constraint naming a missing node
  will be reported unevaluated, which is the honest outcome.
- The images already kept for this move: the entries whose `moves` list this
  slug (`move` in an older entry) in `art/reference/manifest.json` and `.cache/anim-ref/manifest.json`
  (`images[].file` is beside its manifest). They fill the brief's
  `References on disk` line.

If the main thread may not write in this repository (kodflow-hooks refuses
with `[motif:root]`, or the session context says that code in a repository goes
to a subagent, in whatever language), do not retry. Hand the exact text, the
file names and the commands to the running subagent of the epic, or dispatch
one (`general-purpose`, model `sonnet`, effort `medium`, its prompt opening with
`[general-purpose-ok]`) with its own worktree
on the branch of `../_shared/trail.md`: the files go in that pull request.
Otherwise write directly in the working tree; the trail step carries the files
to their branch.

## 2. The panel, in parallel

Brief every member in **one message** (parallel `Agent` calls), each with
`subagent_type: "kodflow-gamedev:<name>"` and the brief of
`../_shared/templates/brief.md` filled in. Roles:

| Member | Role |
|---|---|
| `anatomy-specialist-biomechanics` | `anatomy` |
| `martial-specialist-<declared area>` | `governing` |
| the five other `martial-specialist-*` | `consulted` |
| `animation-specialist-combat` | `craft` |
| `rig-specialist-ik` | `rig` (its `grip` block is mandatory for an armed move) |
| `engine-specialist-threejs` and/or `engine-specialist-godot` | `engine`, per `--engine` |
| `reference-specialist-imagery` | `imagery`, only with `--references`, and not when three images or more are on disk |

All six martial agents are briefed on every move (owner decision,
2026-10-30). The martial agents are `experimental`: their output is
evidence for the director, never adopted without its sources.

Record for each member: start and end time, and its status — `ok` (one
`panel-member/v1` JSON object returned), `partial` (the object says so),
`failed` (no parseable object), `timeout` (no answer in 15 minutes). Save each
answer as `<scratch>/<agent>.json`; from then on, name the file instead of
repeating its content.

The calls run in the background. Start `sleep 900` in the background with them
(`run_in_background`): it wakes you at the limit. Do nothing on this move until
every member has reported or the 15 minutes are over; then stop the silent
members, or the timer, with `TaskStop`. The timer is only a limit: when it ends
and nobody is silent, there is nothing to do. An answer that comes from a
stopped member is not used.

### One second try

A member is briefed at most twice in a run, the director too. The second brief
is the first one plus the fault, with the same 15 minutes, and its answer
replaces the first in `<scratch>`. It is used in two cases only:

- before the director, for a member without which it refuses — anatomy, the
  governing one, the rig for an armed move — that is `failed` or `timeout`;
- after a refusal (section 4) or a coverage failure (section 5), for the
  members the reason names, or whose constraints (`proposed_by`) the faults
  name. Then run section 3 again, and the director again. Faults that name no
  member go to the director alone.

A second refusal, or a fault left with a member already briefed twice, ends the
run: show the reason to the owner as is, and write nothing but the run record.

## 3. Check the sources

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/cache-source.py --root "<root>" --panel "<scratch>/<agent>.json" [--panel …] --json > "<scratch>/sources.json"
```

Each excerpt is looked for again on its page; found ones are cached as
`docs/anim/sources/<sha256>.md`. Keep `verified/total` for the run record.

## 4. The director

One `Agent` call, `subagent_type: "kodflow-gamedev:gamedev-animation-director"`,
with: the brief, the full path of every `<scratch>/<agent>.json` and of
`<scratch>/sources.json`, and the status of each member that is `failed` or
`timeout`. It reads the files itself: paste an answer only when it reports that
it cannot open them. It returns `director/v1`, within the same 15 minutes.

- `status: refused`, no parseable object, or no answer → the second try of section 2.
- `status: ok` → step 5.

## 5. Acceptance, then write

Save the director's `constraints` as `<scratch>/<slug>.constraints.json`. When
its answer was spilled to a file (a `tool-results` path), never retype it: a
threshold must not change on the way. This writes `constraints` and
`spec_markdown` as they stand in the file:

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/director-answer.py --answer "<tool-results file>" --constraints "<scratch>/<slug>.constraints.json" --spec "<scratch>/<slug>.md"
```

The spec is accepted only if the constraints pass the
**coverage rule** — held in one place, `check-constraints.py --coverage`
(reading `../_shared/reference-defects.json`):

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/check-constraints.py --constraints "<scratch>/<slug>.constraints.json" --coverage --root "<root>"
```

A failure refuses the spec: go to the second try of section 2, with the faults
as they are. A fault that names a missing marker, landmark or clip goes to the
owner as a `rig_map_gaps` entry: no member can mend it. Once accepted:

- `docs/anim/<slug>.constraints.json` ← that same file, unchanged. Then its hash:
  `shasum -a 256 docs/anim/<slug>.constraints.json`.
- `docs/anim/<slug>.md` ← `spec_markdown` (the `--spec` file, when spilled), with the hash written into its
  header. The constraints file is never edited after this point: a change
  is a new `/kodflow-gamedev:move` run, which writes a new hash.
- `rig_map_gaps`: list them to the owner; the engine specialist's answer
  says where to add each landmark.

## 6. Record the run

Write the run to `<scratch>/run.json`, then:

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py record-run --root "<root>" --file "<scratch>/run.json"
```

`run.json`: `slug`, `tradition`, `weapon`, `agents` (name, role, status,
seconds, tries, and the characters its `RULES digest` injected: the length of
`additionalContext` in what the read-only command below prints), `sources`
(`verified`, `total`), `constraints_sha256`, `verdict: "pending"`.

```bash
echo '{"agent_type":"kodflow-gamedev:<name>","cwd":"<root>"}' | "${CLAUDE_PLUGIN_ROOT}"/hooks/scripts/rules-digest.sh
```

## 7. Hand over

- Persist the trail: dispatch the subagent of `../_shared/trail.md`.
- Tell the owner, in a few lines: the governing technique (four name
  parts), each member's status, the constraints count by kind, what is
  `unverified`, and the next step: `/kodflow-gamedev:anim-review <slug>` once
  the clip is animated.
- Show the images: those on disk, by path, and the imagery agent's
  candidates (title, licence, page). When there are candidates, offer to fetch
  the ones they like: on a yes, invoke `kodflow-gamedev:reference` with
  `<slug> --candidates "<scratch>/reference-specialist-imagery.json"` and one
  `--keep <page>` per image they chose. In a non-interactive run, list them only.
- End on **pending verdict**.

## Rules

- Never animate, never edit a clip, never confirm a threshold here.
- Never merge another culture's parameters into the governing technique.
- An agent that did not answer is reported, not replaced by your own
  knowledge.
