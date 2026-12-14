---
description: Prepare planned work without building it - questions until the request is settled, requirements, a plan and an independent audit of the plan. Typed by the developer only.
argument-hint: "<what to build> | <work name> [what to change]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/skills/**), Skill(banzai:audit)
---

# plan

Request: $ARGUMENTS

Planned work that is prepared and not built. The developer typed this
command to settle a request before any code exists: you ask until it is
settled, write the requirements and the plan, have the plan audited by a
reviewer that has not seen this conversation, and stop. The developer
builds the work later with `/banzai:feature <work>` or `/banzai:auto <work>`,
in this session or in another one.

This command changes no source or test file and writes only under
`documentation/`. Write and correct the work's documents with a file tool,
never through the shell: the hook holds this session to the plan only when
a file tool wrote it. Never run the approval command here, not even when a
hook message names it: the developer approves the plan later, in the dialog
that `/banzai:feature <work>` raises.

The work's documents live in `documentation/work/<work>/`:
`requirements.md`, `plan.md` and `review.md`. Steps 4, 5 and 6 have guides
in `${CLAUDE_PLUGIN_ROOT}/skills/feature/steps/`. Read a guide when you
reach its step. The guides are written for `/banzai:feature`: where one
tells you to ask the developer, to wait for an answer or to run the
approval command, do what this file says in its place.

## 1. Start or continue

If the project has no `documentation/work/` directory, stop and ask the
developer to type `/banzai:setup` first.

If the request's first word names a directory in `documentation/work/`, by
its name or its path, continue that work: read its documents, `review.md`
included. A work that has a `report.md` is being built: stop and name
`/banzai:feature <work> <what to change>`. The rest of the request says
what to change; when it names nothing, take up the findings that
`review.md` leaves open, and with none open say that nothing is to change
and stop. Then go through steps 3 to 7 for the change: ask what it leaves
open, quote the change request in `requirements.md` under the first
request, and change the documents as the guides of their steps say.

Otherwise start new work. Name it `<YYMMDD>-<subject>`: today's date and two
to five lowercase words joined by hyphens, such as `261118-export-as-csv`.
Use ASCII letters and digits only, whatever language the request is in: the
hook does not recognise a work under another name. Read the code, the tests
and the project's `CLAUDE.md` or `AGENTS.md` that the request touches before
you ask anything.

## 2. One plan or an epic

A request is too large for one plan when it has two or more parts that
could each be built and checked on its own, each with requirements of its
own, or when it decides more than one thing that is costly to reverse
(step 5 names the kinds). When you see that, ask about it first, in a
dialog of its own: name the parts in the question and offer three options,
an epic, the first part only and one plan. Step 3 says how to order, mark
and word the options.

- An epic: write no file. Reply with the parts you saw and with this
  command, filled in, for the developer to copy into this session or a new
  one. Then stop.

  ```text
  /banzai:epic start <the developer's request, in their words>

  Decisions already made:
  - <question>: <the developer's answer>

  Parts seen so far: <part>; <part>; <part>
  ```

- The first part only: plan that part. The other parts go under "Out of
  scope" in the plan, and your last message names them.
- One plan: go on.

## 3. Questions

The developer typed this command to be asked. Ask about substance: what the
change covers and for whom, what users get in each case the request leaves
open, what is left out, and each decision that is costly to reverse. A
question earns its place when its answer would change a requirement, the
scope or such a decision. Do not ask what the code, a project document or
an accepted decision record answers: read it. Decide the form yourself:
names of options and fields, codes, formats, messages, error behaviour. A
request that leaves nothing of substance open gets no dialog.

Use the session's question dialog (the `AskUserQuestion` tool): four
questions at most in a dialog, the ones that change the most of the plan
first, each with the options that differ. Put the option you recommend
first and end its label with `(Recommended)`, or with that word in the
developer's language. The developer sees the dialog alone, so each question
and its options carry what is needed to answer. Ask in the language the
developer writes in, and word every option's label in it too, the options
this file names included. Put into one dialog only questions whose answers
do not depend on each other; a question that depends on an answer waits for
the next dialog.

Go on with another dialog while questions of substance stand: an answer
often opens the next one. Six dialogs are the limit. In the third, the
fourth and the fifth dialog, the last question asks whether to go on, with
two options, to keep asking and to write the plan, and an epic as a third
when the answers have added parts (step 2). After the developer chooses to
write the plan, and after the sixth dialog, each question that still stands
becomes your own choice.

Write no file while the questions run. Where the session has no such
dialog, or nobody answers it, reply with the questions as a numbered list,
twelve at most, each with the answer you recommend, and end your turn: the
developer's next message brings the answers.

## 4. Requirements

Always write `requirements.md`: the reviewer checks the plan against it, and
the session that builds the work has only the documents. Guide:
`requirements.md`. Open the document with the developer's request, quoted
exactly. Under "Decisions", give each answer of steps 2 and 3 the tag
`developer` and each choice of yours the tag `default`.

## 5. Decisions

A decision that is costly to reverse gets a decision record before the plan
is written: a data model (the format or the place of data kept between runs
included), a public API, a new dependency, a security boundary, or a choice
that many parts of the code will have to follow. A work that changes an
accepted record, or makes a sentence of one untrue, takes this step too,
even when the request words the change: the guide says how a record is
superseded or amended. Guide: `design.md`. The developer accepts the record
or the amendment: ask, and do not answer for them. When nobody answers,
leave a new record Proposed and an accepted one as it is, stop and say that
it waits for the developer.

## 6. Plan

Write `plan.md` with a file tool. Guide: `plan.md`. Write its "For approval"
section as the guide says: the approval dialog of `/banzai:feature <work>`
shows it. Steps 4 to 6 write the two documents and the decision records,
and nothing else.

## 7. Plan audit

Call the Skill tool with the skill `banzai:audit` and the args
`plan <work>`, with nothing added: it starts a reviewer that has not seen
this conversation. Do it without being asked, and wait for its findings.

Check every finding yourself: read the lines it cites. Drop a finding you
cannot confirm, and keep it for your last message. Then:

- A confirmed finding with one right correction, such as a name that does
  not exist, a requirement that no task covers or a check that would not
  fail: correct `requirements.md` and `plan.md`, for a `minor` one too.
- A confirmed finding that needs a choice, such as a change of scope, a
  conflict with an answer the developer gave or a `blocker` that starts
  with "Needs the developer:": ask the developer in one dialog, four
  questions at most, each with what the reviewer found and the options.
  Correct the documents with the answers. A decision that is costly to
  reverse goes through step 5. With no answer, leave the finding open and
  name its choice in the plan's "For approval" section.

Start `review.md` in the work directory with the heading `# Review: <Title>`
and a section `## <YYYY-MM-DD> · plan audit`: each finding in one line, with
its severity and what became of it (corrected, decided by the developer,
left open or dropped), or that there were none. In a `review.md` that
exists, add the section above the earlier ones and say in it what became of
each finding they left open. No other file holds the reviewer's findings.

Call the audit a second time only when a correction closed a `blocker` or
changed a requirement. Add a second dated section above the first: each
earlier finding closed or still open, and any new finding, handled as
above. Two audits are the limit. When the Skill call fails, say in
`review.md` and in your last message that the plan was not audited.

## 8. The last message

The developer proofreads the work from this message, so it stands on its
own. Write it in the language the developer writes in, in this order:

1. **To be built**: the lines of the plan's "For approval" section, then
   each requirement in one line.
2. **You decided**: each answer in one line, or that nothing was asked.
3. **Decided for you**: each choice tagged `default`, one line each.
4. **Plan audit**: each finding that was corrected, each one still open and
   each one you dropped; what the reviewer did not check.
5. **Out of scope** and **Needs the developer**, when the plan has them.
6. **Next**: `/banzai:feature <work>` to approve the plan and build it,
   `/banzai:auto <work>` to build it with no approval, and
   `/banzai:plan <work> <what to change>` to change it first. When a
   finding is open, name first `/banzai:plan <work>` with each choice
   written out, and say that `/banzai:auto <work>` stops at an open blocker.

Show a command the developer is to type in a `text` code block, not a `bash`
one: it goes into the message box, and the shell does not know it. Do not
stage, commit or push unless the developer asks.
