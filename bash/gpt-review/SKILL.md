---
description: A second review of a finished change or of a plan by an OpenAI model through the Codex CLI; this session checks every finding. It sends the project's files to OpenAI. Typed by the developer only.
argument-hint: "[work directory | paths | git range] [model <name>] [effort <level>]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)
---

# gpt-review

Review: $ARGUMENTS

A second reader from another provider. The Codex CLI runs an OpenAI model
over the lists of the plugin's own audit, and this session checks every
finding before the developer sees it.

It changes no file in the project and writes nothing there. Typing the
command is the developer's consent to send the project's files to OpenAI:
never start it for another reason or from another command.

## 1. Codex

Run `command -v codex` and `codex login status`. When the first prints
nothing, or the second does not say "Logged in", say what is missing, name
`codex login`, and stop. Install nothing and do not log in yourself.

## 2. Scope

- A work directory (a name under `documentation/work/`, or its path) that
  has a `report.md`: review its change. With a `plan.md` and no
  `report.md`: review its plan. With neither: say so and stop.
- Paths or a Git range: review that change. There is no work directory.
- No argument: the work this session built or planned, or ask which one.
- `model <name>` in the request adds `-m <name>` to the command, and
  `effort <level>` adds `-c model_reasoning_effort="<level>"`. Without
  them Codex's own configuration decides: name no model yourself.

Look only for which of the files above exist. Do not open the changed
files, the plan or `review.md` now, and run no check: you verify after
Codex has reported.

## 3. Run

Compose the brief from four parts, in this order, with each `<...>` filled
in:

1. the opening under "The brief" below;
2. the line for this kind of review, from the same place;
3. from `${CLAUDE_PLUGIN_ROOT}/skills/audit/SKILL.md`, word for word: the
   paragraph that starts "Read the intent first", then the section `plan`
   or `change` without its heading and without the paragraph about
   `review.md`. For paths or a Git range, leave out the first of the two;
4. the closing.

Pass paths and commands only: no summary of the change, no opinion of it,
nothing from an earlier review.

Make one shell call from the project's root, with the longest timeout the
shell tool allows. A project of two files takes under a minute and a real
work takes minutes; when the call may pass the timeout, run it in the
background and wait for it to end.

```bash
dir=$(mktemp -d); start=$(date +%s)
codex exec -s read-only --ephemeral -C "$PWD" -o "$dir/last.md" - > "$dir/log.txt" 2>&1 <<'BRIEF'
<the brief>
BRIEF
echo "exit=$? seconds=$(( $(date +%s) - start )) dir=$dir"
grep -m1 '^model:' "$dir/log.txt"; cat "$dir/last.md"
```

Keep `-s read-only` and `--ephemeral`, and add no flag that widens the
sandbox or skips an approval. When `last.md` is missing or empty, show the
lines of `log.txt` that start with `ERROR` (its last 30 lines when there
are none), say that Codex returned no review, and stop: do not review in
its place and do not try another model. A model that the account does not
offer ends the run within seconds this way.

Then list the commands Codex ran: `grep -A1 '^exec$' "$dir/log.txt"`. The
sandbox stops writes, not reads. Count each command that read a file Git
ignores (`.env`, a key, a credentials file) or a path outside the project
other than Codex's own files under `~/.codex/`. Installed dependencies and
build output, which the brief allows, do not count.

Hold what the review says Codex ran against the log: search `log.txt` for
each check the review names as run, failed or refused. The list above
shows only the first line of a command, so search the whole log. A check
that the log does not show was not run, whatever the review says of it:
count the checks that the log shows ending with a result, and name the
others under what Codex did not check. A check that has to write cannot
start in the read-only sandbox: in a pnpm project every `pnpm` command
stops at the store's lock, and a test runner may stop at its own temporary
files, while a linter, a formatter's check and a type check run from
`node_modules/.bin`.

## 4. Verify

Check every finding yourself before it reaches the developer: run its
reproduction, or read the code at its location. Codex could not write a
file, so where a reproduction needs a scratch copy or a planted breach,
make it yourself, outside the project. Add no finding of your own.

A finding whose evidence you reproduced is confirmed. That the defect was
there before the change, that it looks harmless, or that `/banzai:review`
passed is no reason to drop it: keep it, and when you tried the base
commit and it behaves the same, mark it `before the change`. You may rate
it differently from Codex: give both severities and the reason in one
line. Drop only a finding whose evidence does not hold, or one that a rule
of the project or of the plugin allows, and name that rule. Say of each
dropped finding why it was dropped.

## 5. Compare and report

When the work directory has a `review.md`, read it now. Mark each confirmed
finding `new`, or `also F<n>` when a finding there names the same defect.

Report in chat only, and fix nothing. Open with one line that says whether
this session built the change or wrote the plan: a session judges findings
against its own work less well, and the developer should know. Then:

- the confirmed findings, worst first by your rating, each in a line or
  two: severity, location, what is wrong, the smallest fix, and its marks;
- the findings you dropped, with the reason;
- what Codex did not check, the checks its review names and its log does
  not show among them;
- the commands that read an ignored file or a path outside the project,
  quoted, or that there were none.

Name the next command in a `text` code block: `/banzai:fix <the findings
to fix>` for a change, `/banzai:plan <work> <what to correct>` for a plan.

End with one line in exactly this shape, so that runs can be counted:

```text
gpt-review tally: <project>/<work or scope> · <change | plan> · <model> · <seconds>s · reported <n> · confirmed <n> blocker <n> major <n> minor · new <n> blocker <n> major <n> minor · dropped <n> · checks run <n> · ignored files read <n> · author session <yes | no>
```

Count the severities as you rated them. `checks run` is the number of the
project's checks that Codex's log shows ending with a result: a check that
the sandbox stopped is not counted. With no `review.md` to compare with,
write `new n/a` in place of the three counts.

## The brief

### Opening

> You review work that you did not do and have not seen being done. Report
> findings and change nothing.
>
> You may read the project's files and run its local checks: the tests,
> linters, type checks and builds that the project's documents name. Stay
> inside this directory. Do not call an external or deployed system, not
> even to read, and do not read credentials, secret files such as `.env`,
> or any other file Git ignores. Installed dependencies and build output
> (`node_modules` and the like) are the exception: they hold no secret,
> and the checks need them. Do not read a `review.md`: your review is
> independent of it. When a claim can be checked only against an external
> system, list it under "Not checked" with the system it needs.
>
> Your sandbox is read-only. When the package manager cannot start in it,
> run the tool that a script names directly from the dependencies' `bin`
> folder, for example `node_modules/.bin/tsc --noEmit`. A check that still
> cannot start because it has to write, as a test runner may, is "not
> run": list it under "Not checked" with the exact command, the line it
> stopped at and what it should print. Where the list below asks for a
> scratch copy or a script outside the project, you cannot write one: give
> its exact steps under "Not checked", and what they should show. Say of a
> check only what you saw: quote the output of a command you ran, and call
> a check you did not run "not run".

### The line for the kind of review

- A plan: "Audit the plan of the work `<work directory>`."
- A change: "Review the finished change of the work `<work directory>`.
  The size limit of the last item is the one in `CLAUDE.md` or
  `AGENTS.md`, or 500 lines when neither names one."
- Paths: "Review the change in `<paths>`." A Git range: "Review the change
  that `git diff <range>` shows." Add to either the second sentence of the
  line for a change, and: "There is no work directory. Skip the items
  that need its documents, and name them under "Not checked"."

### Closing

> Report findings only, worst first. A finding needs all four: exact
> evidence (a command with its output, or the quoted lines), a location as
> `file:line`, the impact, and the smallest fix. A preference, a style
> remark or a guess is not a finding. Give each finding a severity:
> `blocker` (wrong result, lost data, a security hole, a requirement not
> met), `major` (a defect in a case that will occur) or `minor`. Write each
> one as:
>
> ### <severity> · <summary>
> - Location: `<file>:<line>`
> - Evidence: <command and output, or quoted lines>
> - Impact: <what goes wrong, and for whom>
> - Fix: <the smallest change that closes it>
>
> End with "Not checked:" and what you did not check and why. When you
> find nothing, say what you checked.
