---
name: pr-description-write
description: Write, revise, or evaluate a GitHub pull request description from an independent investigation of the change, in the author's voice. Use when asked to produce or improve a PR description. Not for rewriting supplied prose without investigation (text-improve), publishing a pull request (pr-draft), explaining a change to the user (changes-explain), code review, design proposals, review replies, or commit messages.
---

# Pull request descriptions

A description prepares maintainers who know the project to read the diff. It says what changes and why, the central idea, the decisions, risks, and costs that matter, and what is and is not verified. It is not a review, an investigation report, or a walkthrough of the code.

Investigate independently, then write as the author. `<skill>` below is this skill's directory.

## 1. Investigate

Use the diff against the target branch, the surrounding code, the repository's contribution and agent instructions, commit history, directly related issues and reviews, raw test and CI output, and what the user told you.

Do not read or reuse existing PR bodies, earlier drafts, AI-generated summaries, session transcripts, agent memory, or cached analyses. They carry unchecked claims into the new text.

- Know whether each fact comes from stated intent, the code, or an execution, and for which revision. A comment, commit message, or issue is the author's claim: check it before you repeat it, and cite an issue only after you read it.
- Answer routine correctness questions yourself instead of passing them to the reviewer. What you cannot settle is an open question with its consequence.
- A claim about every case, such as "always" or "only once", holds only for the paths you followed, including errors and fallbacks. Otherwise, limit it to the case you traced.
- Never invent motivation, rationale, or results. When no source says why, describe what the change does.

Create a directory `WORK` outside every repository. Record each finding in `WORK/evidence.md` with its source, its conditions, and every risk, cost, and verification gap.

## 2. Select

Write `WORK/editor/brief.md` from what the reviewer needs, not as a shorter copy of the evidence:

- what changes and why, and the central design in a few sentences;
- decisions that matter, with their reasons when a source gives them;
- material risks, costs, limitations, and assumptions;
- what is verified and what is not;
- outstanding requirements: checks that a repository rule requires before merge and that are not done, with the rule;
- open concerns: a probable defect or an unresolved question, with its consequence. Do not present one as a settled limitation;
- decisions that the maintainers must make for the change to proceed. Usually there are none.

Each item changes how the reviewer understands or judges the change, and states its consequence and conditions. Name an identifier or number only when the point depends on it. Copy the repository's PR template, if any, to `WORK/editor/template.md`.

## 3. Write in a separate session

The editor sees only the brief, so that details of the investigation do not leak into the text. Run `<skill>/scripts/run-editor.sh claude WORK/editor`, or `codex` instead of `claude`. It writes `WORK/editor/draft.md`, and needs the CLI, its login, and network access.

If the script cannot run, use a subagent that does not inherit the conversation: the Claude Code `Agent` tool with the `general-purpose` type, or Codex `spawn_agent` with `fork_turns: "none"`. Give it only this message: "Read `<skill>/references/editor.md` and follow it. The run directory is `WORK/editor`." Save its reply as `WORK/editor/draft.md`. If neither works, write the draft yourself from the brief and `references/editor.md`, without reopening the evidence or the code.

## 4. Check

Read the draft as the next reviewer, and compare it with the evidence and the code, not only the brief:

- The purpose and the central design are clear on the first reading, in the voice of the developer.
- Every claim is true for this revision, with its exceptions beside it.
- Every material risk, cost, outstanding requirement, verification gap, and open concern is visible.
- It says what is true, not how you found it.
- It is within 300 words, unless each extra paragraph prevents a misunderstanding that you can name.

Write each failure to `WORK/editor/review.md` with the quoted text or the missing point, and what must be true after the fix. Add a point only when its absence would mislead the reviewer. Run the editor again. After two rounds, make the remaining fixes yourself.

Then run `<skill>/scripts/check.sh WORK/editor/draft.md`, and fix only the findings that make the text harder to read.

## Result

Reply with the description alone, in GitHub-flavored Markdown, from its first line: no preamble, code fence, or report. This replaces the final report that general instructions ask for. Give the files in `WORK` only when the user asks.
