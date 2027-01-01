---
name: anim-feedback
description: "Record the owner's verdict on a combat animation, good or bad, as a feedback ADR in docs/adr/feedback/ that every later /kodflow-gamedev:move and agent reads first. Written once, never edited; a correction supersedes. Then persists the trail in one permanent PR."
when_to_use: Use when the owner judges an animation or a move spec — from /kodflow-gamedev:anim-review, or directly when they say what is right or wrong with a clip — so the judgement becomes a rule at once.
argument-hint: '<move-or-asset-slug> --verdict good|bad [--reservation "<words>"] [--clip <name>] [--supersedes <adr-file>] "<the owner words, verbatim>" | --confirm <adr-file>'
model: inherit
effort: low
allowed-tools:
- Read
- Glob
- Grep
- Agent
- AskUserQuestion
- Edit(docs/adr/feedback/**)
- Edit(//tmp/kodflow-anim-feedback.*/**)
- Edit(//private/tmp/kodflow-anim-feedback.*/**)
- Edit(//**/var/folders/**/kodflow-anim-feedback.*/**)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py:*)
- Bash(git rev-parse:*)
- Bash(git -C:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh:*)
- Bash(shasum:*)
---

# /anim-feedback — the owner's verdict becomes a rule

$ARGUMENTS

Good feedback and bad feedback are both recorded: one says what to repeat,
the other what never to do again. The ADR is the owner's words first, and a
rule an agent can follow second.

## Paths of this run

!`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh anim-feedback 2>&1 || true`

`ROOT` is the project, `SCRATCH` a new, empty directory for this run only.
Without these two lines above, run
`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/session-root.sh anim-feedback` once.
On Windows no path rule covers `SCRATCH`: writing a file there asks, and `-p` refuses it.
Shell variables do not survive to the next command: below, `<root>` and
`<scratch>` stand for these two values. Write them out in every command, file
path and brief. A project path that holds `$`, a
backquote, `"` or `\` goes between single quotes there, not double ones: the
shell would change it (write a `'` in it as `'\''`).

## 1. The header

Build one `feedback-adr/v1` object (`../_shared/feedback-adr.schema.json`;
`../_shared/templates/adr-header.example.json` is a filled example):

- `verdict`: `good` or `bad`, as the owner said it. Good with a reservation
  (`--reservation`) is two headers with the same `subject`: a `good` one with
  the words on what to keep, a `bad` one with the reservation, scoped to the
  move and `"unmeasured"` unless a measured constraint captures it.
- `rule`: one imperative sentence an agent can follow, derived from the
  owner's words — never stronger than they are.
- `scope`: tags an agent filters on — `move:<slug>`, `weapon:<w>`,
  `tradition:<t>`, and `area:` tags: `anatomy`, `grip`, `locomotion`,
  `martial`, `technique`, `craft`, `timing`, `readability`, `rig`, `engine`,
  `imagery`, `licence`, `asset`. A rule with no `area:` tag reaches every agent.
- `supersedes`: the ADR files this one replaces: `--supersedes`, or an active
  rule this verdict contradicts. To find one, run
  `python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py build --root "<root>"`,
  then Read `<root>/docs/adr/feedback/.RULES.md` (git-ignored: open it by name,
  a search skips it) and look at the lines that share the `move:` tag, or a
  `weapon:` or `tradition:` tag and an `area:` tag. Compare what the rules say,
  not their verdicts: a reservation beside a good rule is no contradiction.
  Show each line that says the opposite and ask whether this verdict replaces
  it; never supersede one the owner did not name or agree to. An ADR is
  superseded once: with a reservation, only the header that contradicts the old
  rule carries `supersedes`, the other has an empty list.
- `reach: "project"`, unless the owner says it holds for any game: then
  `reach: "general"`.
- `subject`: `spec` (`docs/anim/<slug>.md`), `constraints_sha256` (from
  the report, or `null`), `clip`, `commit` (`git rev-parse HEAD`), `credits`
  (the agents whose recommendation the verdict judges, from the spec's
  panel table). For an asset (scope `area:asset`, handed over by
  `/kodflow-gamedev:meshy`), `spec` is `docs/anim/assets/<slug>.judgement.json`,
  `constraints_sha256` and `clip` are `null`, `credits` names
  `asset-specialist-meshy`, `constraint` is `"unmeasured"`, and the scope has no
  `move:` tag.
- `constraint`: when a measured constraint captures the complaint, its
  `kind`, `measured` value, `threshold` (the `test`), its full `definition`
  (a `move-constraints/v1` entry with its `clip` written out, even when the
  move's file leaves it to its default), and `status: proposed`.
  `confirmed` only when the owner confirms the threshold itself (section 2).
  Nothing measurable: `"unmeasured"` (an advisory rule).

`--confirm <adr-file>` takes another road: copy that ADR's header and the slug
of its file name, set the constraint's `status` to `confirmed`, `supersedes` to
that file alone, and `subject.commit` to today's. The owner's words are those of
today, or the answer they choose. Refuse, with the reason, an ADR that is not in
`docs/adr/feedback/.RULES.md` (already superseded), whose constraint is
`"unmeasured"`, or whose `definition` has no `clip`: no review could measure it.

## 2. Confirm

An ADR is never edited, so the owner sees it before it is written. One
`AskUserQuestion` call for everything:

1. **"Record this rule?"**, with their words, the rule and its scope — one such
   question per header:
   - **Record it** (recommended).
   - **Change the rule** — the text they type becomes the rule.
   - **Record the words only** — the rule restates them neutrally, constraint
     `"unmeasured"`.
2. **"Make this threshold a hard rule for every later review?"**, only when a
   constraint with a `clip` captures the complaint. Give the measured value, the
   threshold and what it means, in one sentence ("the fist moves 31 cm against
   the chest; the rule would allow 8 cm"):
   - **Not yet** (recommended: a threshold fitted to one clip can be too
     strict) — `proposed`.
   - **Yes** — `confirmed`.
   - **Other value** — `confirmed`, with their value converted to the
     constraint's `unit` (8 cm is 0.08 when the unit is `m`), in both `threshold`
     and `definition.test`. Repeat the converted value and its unit to the owner
     before writing; ask when they gave no unit.

With `--confirm`, ask question 2 only. A choice that needs a text and came
without one: ask for it in one sentence. A question about a rule to supersede
goes in the same call (four questions at most: the rest in a second one).

In a non-interactive run nobody confirms: record the measured constraint as
`proposed` when there is one, else `"unmeasured"`, never `confirmed`, and say
so. `--confirm` stops there.

## 3. Write it

Write `<scratch>/header.json` and `<scratch>/observed.txt` (the owner's words,
verbatim), then:

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py new --root "<root>" --slug <slug> --header "<scratch>/header.json" --observed "<scratch>/observed.txt"
```

With a reservation, do it twice, with a second pair of files.

`new` validates the header, creates
`docs/adr/feedback/<YYYYMMDD-HHMMSS>-<slug>-<4hex>.md` exclusively (never
overwrites), and rebuilds `docs/adr/feedback/.RULES.md`. A refusal names the
fault and leaves no file; fix the header, never the existing ADRs.

If the main thread may not write in this repository (kodflow-hooks refuses
with `[motif:root]`, or the session context says that code in a repository goes
to a subagent, in whatever language), do not retry. Hand the exact text, the
file names and the commands to the running subagent of the epic, or dispatch
one (`general-purpose`, model `sonnet`, effort `medium`, its prompt opening with
`[general-purpose-ok]`) with its own worktree
on the branch of `../_shared/trail.md`: the files go in that pull request.
Otherwise write directly in the working tree; the trail step carries the files
to their branch.

## 4. Record and persist

- Write `<scratch>/run.json`: `slug`, `agents` (from the review, or `[]`),
  `verdict` (`good` or `bad`; with a reservation, `good`, and the second name in
  `adr_files` carries the reservation), `adr_files` (the names, one or two), and
  `review_run` (the run file the review gave, or `null`). Then:

  ```bash
  python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/feedback-rules.py record-run --root "<root>" --file "<scratch>/run.json"
  ```
- Persist the trail: dispatch the subagent of `../_shared/trail.md`.

## 5. What a verdict changes

End with the next step:

| Verdict | Next |
|---|---|
| good | nothing: the trail carries it |
| bad, on the clip (the spec is right, the execution is wrong) | change the clip, then `/kodflow-gamedev:anim-review <slug>` |
| bad, on the design (technique, guard, timing) | `/kodflow-gamedev:move <slug>` with the same tradition and weapon |
| bad, on an asset | `/kodflow-gamedev:meshy <asset> --judge <task-id>` |

- The next agent of this plugin starts with the rule in its digest.
- A `good` verdict with `reach: general` whose `credits` name a martial
  area is the evidence that area's agent needs to stop being
  `experimental`: tell the owner, who may open that change in the
  marketplace. This skill never edits the plugin.
