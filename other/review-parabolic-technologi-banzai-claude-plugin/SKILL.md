---
description: Independent review of a finished change against its requirements, plan and decisions, or of a plan before it is built. Typed by the developer only.
argument-hint: "[work directory | paths | git range]"
disable-model-invocation: true
allowed-tools: Skill(banzai:audit)
---

# review

Review: $ARGUMENTS

An independent review: the audit is done by a reviewer that has not seen how
the change was made. A review changes no source file. It ends with findings
the developer can act on, or with a clear pass.

## 1. Scope

- A work directory name: review that work. With no argument, take the work
  this session is attached to, or ask which one. A work that has no
  `report.md` is not built yet: review its plan, as "A plan" at the end of
  this file says, in place of the steps below.
- Paths or a Git range: review that change. There is then no work directory
  and the review is reported in chat only.

A review stays inside the working copy. It calls no external or deployed
system (a cloud account, a chat or issue service, a remote database, a
staging or production environment), not even to read, unless the developer
allows live checks in the request and names the systems.

Collect paths and commands, without judging yet:

- the intent: `requirements.md`, `plan.md`, the decision records the plan
  links to, and the project's `CLAUDE.md` or `AGENTS.md`;
- the change: the files that `report.md` lists and the Git commands that
  show them: `git diff <base>` with the base commit that `report.md` names,
  and `git status --short`;
- the claims: `report.md`, which the reviewer checks and does not trust;
- an earlier `review.md`, if there is one.

Read the documents only for that list. Do not open the changed source or
test files, run the checks or try anything before the reviewer has
reported: a session that finds a defect first stops looking, and its
review is no longer independent.

## 2. The reviewer

Start one subagent of the type `banzai:reviewer`, the plugin's reviewer
agent: it starts with a fresh context and has no file-writing tool. Give it
the brief below. Only when that type is not offered, start a general
subagent with the same brief. Pass it paths and commands only. Do not pass your own summary of the change, your
opinion of it or anything you learned while building it: the reviewer must
reach its own conclusions. Add nothing that widens the brief. Only when the
developer allowed live checks, add one line that names the allowed systems
and says they are read-only. Only when the session offers no subagent tool
at all, do the audit yourself and say in the review that it was not
independent. A defect you already see, or a change that looks small, is no
reason to skip the reviewer.

Brief for the reviewer:

> Review the change described by these files and commands: <list>. You may
> read the project's files and run its local checks: the tests, linters,
> type checks and builds that the project's documents name. Do not change
> the project's files; put any script you write in a temporary directory
> outside it.
>
> Stay inside the working copy. Do not call an external or deployed system
> (a cloud account, a chat or issue service, a remote database, a staging
> or production environment), not even to read, and do not read credentials
> or secret files such as `.env`. When a claim can be checked only against
> such a system, do not check it: list it under "Not checked" with the
> system it needs.
>
> Audit:
>
> 1. Requirements: each one is met, and nothing was built beyond them.
> 2. Plan: each task is done as approved, and each deviation is reported.
> 3. Decisions: each linked record is Accepted and the code follows it. A
>    check that a record names exists, runs with the project's checks and
>    fails on a breach, tried in a scratch copy. If not, report a `major`.
> 4. Correctness: failure paths, limits, empty and hostile input, concurrent
>    use, and what happens when an operation is interrupted.
> 5. Security: every trust boundary the change touches. Try the forbidden
>    thing in a scratch copy or a script outside the project.
> 6. Tests: they fail when the behaviour breaks, they cover what matters,
>    and none was weakened or skipped.
> 7. Report: its file list and verification claims match what you see. Run
>    the local checks again.
> 8. Fit: the change reuses what the project already has, adds no unused
>    generality and leaves no fact stale in a document, `CLAUDE.md` or
>    `AGENTS.md`.
> 9. Size: the change took no source or test file past the project's size
>    limit (the one in `CLAUDE.md` or `AGENTS.md`, or 500 lines when neither
>    names one), and left no file that was already past it longer than it
>    was before the work. Files that a tool generates and data files are
>    exempt. Report either as `major`.
>
> Report findings only. A finding needs all four: exact evidence (a command
> with its output, or the quoted code), a location as `file:line`, the
> impact, and the smallest fix. Reproduce a finding wherever it can be
> reproduced locally. A preference, a style remark or a guess is not a finding.
> Give each finding a severity: `blocker` (wrong result, lost data, a
> security hole, a requirement not met), `major` (a defect in a case that
> will occur) or `minor`. When you find nothing, say what you checked.

For a repeated review, add each earlier finding to the brief, with its
status, as a thing to check for closure.

## 3. Verify

Check every finding yourself before it reaches the developer: run the
reproduction, or read the code at the location. The reviewer's limits bind
you too: verify inside the working copy. Drop a finding you cannot
confirm, and say that you dropped it. Do not soften a confirmed finding and
do not add findings of your own without the same evidence.

## 4. Record

Write `review.md` in the work directory. A repeated review adds a new dated
section at the top and keeps the earlier ones. A `plan audit` section, which
`/banzai:plan`, `/banzai:auto` and the review of a plan write, is not an
earlier review: keep it below the new section, and take none of its findings
as an earlier finding, except one it left open, which you number as a
finding of this review.

```markdown
# Review: <Title>

## <YYYY-MM-DD> · <pass | changes needed>

Reviewed: <the range, the files and the documents>. Independent: <yes | no>.

Not checked: <each claim that needs a live system, with the system | nothing>.

### F1 · <severity> · <summary>

- Location: `<file>:<line>`
- Evidence: <command and output, or quoted code>
- Impact: <what goes wrong, and for whom>
- Fix: <the smallest change that closes it>

### Earlier findings

- F2 (<date>): closed | still open | rejected by the developer
```

The verdict is `changes needed` when a blocker or a major finding is open,
and `pass` otherwise. A claim that was not checked is not a finding and
does not change the verdict. Findings are numbered through the whole file, so an
identifier never changes its meaning.

A repeated review checks closure first: each earlier finding is closed,
still open or rejected. Only the developer rejects a finding: in the
request, in chat, or as their words quoted in the work's `report.md`. Record
those words. A rejected finding stays rejected and is not
raised again without new evidence.

## 5. Report

Tell the developer the verdict and list the findings, worst first, each in
one line with its location. Do not fix anything. The developer decides which
findings to act on: `/banzai:fix <findings>` applies them, and
`/banzai:feature <work>` is the way when a fix changes the plan or an
accepted decision record. Show a command the developer is to type in a
`text` code block, not a `bash` one: it goes into the message box, and the
shell does not know it.

When claims were not checked, name each one with its system and ask the
developer whether to check them live. Call no such system before the
answer. After a yes, check them read-only and add the result to
`review.md`.

## A plan

A work that has a `plan.md` and no `report.md` gets its plan reviewed, as a
developer asks before approving it. With no `plan.md` there is nothing to
review: say so and stop. Do not read the plan or the code it names before
the reviewer has reported.

Call the Skill tool with the skill `banzai:audit` and the args
`plan <work>`, with nothing added: it starts the plugin's reviewer with a
fresh context. Wait for its findings. When the call fails, say that the plan
was not reviewed and stop: do not audit it yourself.

Check every finding as step 3 says, by reading the lines it cites. Then
write `review.md` in the work directory: the heading `# Review: <Title>` and
a section `## <YYYY-MM-DD> · plan audit`, above any earlier section. The
section holds each confirmed finding in a line or two, with its severity,
the place in the plan, what is wrong and the smallest correction, marked
`left open`; what became of each finding an earlier section left open; and
what the reviewer did not check. With no finding it says so.

Tell the developer the findings, worst first. Change neither `plan.md` nor
`requirements.md`. Name `/banzai:feature <work>`, which corrects the plan
for the open findings and asks for the approval, and `/banzai:plan <work>`,
which corrects it and has it audited again.
