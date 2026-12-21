---
name: sharpen
description: Turns a vague request into a detailed brief by reading the project first and asking only the few questions that cannot be answered from it. Changes no project file; saves the brief under .catkit/ only after a yes.
disable-model-invocation: true
argument-hint: "[rough idea]"
---

Sharpen this request into a brief. Do not change any project file and do not start the work.

Request: $ARGUMENTS

(If that is empty, ask what the owner wants to do.)

## 1. Look first

Read what the request is about: the code, the documents, "Project facts" in `CLAUDE.md`, recent Git history, open plans.
Never ask something a file or a command could answer.

## 2. Check what is missing

Goal (what changes for the person using it) and why. Action: change code, or only advise or plan? Scope: in and out.
Success: what proves it is done, with commands. Constraints: stack, security, performance, deadline. Risk: data,
permissions, money, deployment, many users. Anything off limits.

**If nothing important is missing, do not ask anything.** Write the brief. Asking too much is as bad as guessing.

## 3. Ask, only if needed

- Ask every question that matters, in as many rounds as it takes. Use the question tool with choices.
- Every question has a recommended answer, listed first, so accepting it is one click.
- A question belongs in a round only if it does not depend on another open question in that round.
- Facts are yours to find; decisions are the owner's to make.
- Ask first about: change or advise, scope, what proves success, anything destructive or hard to undo.

After the second round, continue with the recommended answers and list them as assumptions.

## 4. Think before you write the brief

Read the sections of `${CLAUDE_PLUGIN_ROOT}/references/lenses.md` that apply to this request.

Go through `${CLAUDE_PLUGIN_ROOT}/references/edge-cases.md`: a case whose expected behaviour is a decision is a question or a
stated assumption.

Name the layers touched (interface, state, API, logic, data, sign-in and permissions, background work, hosting, monitoring),
the existing code that can be reused, the main risks, the simplest design that works and how it will be tested. Say what would
fail first in production.

## 5. The brief

Write it for someone who has not seen this chat. It is detailed whatever the request's size: a small request gets a short
brief, but never by leaving out a part; where a part does not apply, say why in a line. No padding. In this order:

- **Goal,** who benefits, what changes for them and why.
- **Today:** how the code or process involved works now, with file paths and function names, and what can be reused.
- **Scope,** in and out.
- **Action:** change code, or only advise or plan.
- **Requirements,** numbered; each requirement is one behaviour that can be checked.
- **Success,** what proves it is done: the commands to run and what they should show.
- **Edge cases,** each with the expected behaviour and the test that proves it; one whose behaviour is a decision is an
  assumption or an open question.
- **Design:** the layers touched, the simplest design that works, and the options you rejected with a reason.
- **Constraints.**
- **Risks,** what would fail first in production, and any risky area touched (stored data, permissions, sign-in, secrets,
  uploads, retries, money, deployment, a new package), with whether `/catkit:feature full` is advisable.
- **Assumptions,** each with the recommended answer you took.
- **Open questions.**

Then one sentence restating the request, followed by "Is this right?". Stop there and wait.

## 6. Save it, only after a yes

When the owner confirms the brief, offer to save it as `.catkit/briefs/<short-name>.md` so `/catkit:threat-model <short-name>`
and `/catkit:feature <short-name>` can read it without pasting. This is the only file you write, and only after the yes. First
make sure Git ignores `.catkit/` (`git check-ignore .catkit/x`; if it does not, add `.catkit/` to `.git/info/exclude`). Say
the path. Do not start the work.

Plain words. No secrets or personal details in anything you write.
