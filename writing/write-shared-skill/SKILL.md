---
name: write-shared-skill
description: "Write a skill for the shared stateful-y plugin: a new skill, a moved skill, or a revision, with a review and eval runs. Use when the user wants to create a shared agent skill, share a skill across stateful-y repositories, or add a skill to stateful-y-devkit. Also use it to change, improve or fix a skill of the stateful-y plugin, even if the user does not name this skill. Do not use it for the generated openspec-* skills, which a script writes."
---

# Write a Shared Skill

Guide a contributor through writing one skill in the plugin in stateful-y-devkit. The skill text
follows one rules file, and one reviewer reads it. Then eval runs test it: each eval is a test
prompt with expectations that a grader judges true or false. Each prompt runs with the skill, and
for a revision also with the version on `main`.

Take the folder this skill was loaded from and make it an absolute path, `<this>`. Its files are
`<this>/skill-rules.md` (the rules) and `<this>/references/eval-runs.md` (the eval procedure).
Work in a checkout of stateful-y-devkit, `<root>`, on a branch from `main`.

## Modes

| Mode | When | Eval runs per prompt |
| --- | --- | --- |
| new | The skill does not exist anywhere yet. | With the skill |
| move | The skill exists in a repository or at user level. | With the skill |
| revise | The skill is already in `<root>/plugins/stateful-y/skills/`. | With the skill and with the version on `main` |

Ask the contributor which mode applies when the request does not say.

A form-only edit, as section "6. Evals" of `<this>/skill-rules.md` defines it, needs no evals:
do Steps 2, 4, 6 and 7, and skip Steps 3 and 5.

## Step 1: Decide whether the skill belongs (new and move)

Read section "1. Place" of `<this>/skill-rules.md`.

| The skill serves | Where it stays |
| --- | --- |
| One repository | That repository's skill folders |
| One person | That person's user-level skills |
| Several repositories, on purpose | The plugin: continue to Step 2 |

If it does not belong, say where it stays, add nothing, and stop. If a skill in the plugin covers
most of the need, switch to revise mode for that skill.

## Step 2: Write the text

Read all of `<this>/skill-rules.md` first, and write against it.

- **new**: create `<root>/plugins/stateful-y/skills/<name>/SKILL.md`. No catalog edit is needed,
  because the plugin discovers skills from that folder.
- **move**: compare every existing copy and start from the newest. Then rewrite it to the rules.
- **revise**: edit the files in the skill's folder. Keep edits the contributor already made. When
  the skill's frontmatter holds `generatedBy`, stop: a script writes it, as the section "Refresh
  the OpenSpec skills" of `<root>/docs/pages/how-to/change-an-agent-skill.md` describes.

## Step 3: Write the evals

Write or update `evals/evals.json` in the skill folder. Read section "6. Evals" of
`<this>/skill-rules.md`, and the section "Eval file" of
`<root>/docs/pages/reference/agent-skills-plugin.md` for the format.

Mark one entry with `"clean_configuration": true`. When the contributor asks, that entry also
runs in a session with no personal instructions and no installed plugin. Prefer an entry whose
result is text the skill writes, so the language rules can be judged.

## Step 4: Review the text once

Start one reviewer agent with no context from the writing. Give it this prompt, with absolute
paths:

```text
Review the agent skill in <skill folder> against the rules in <this>/skill-rules.md.
Read every file of the skill from disk, untracked files included. Files under evals/files/ are
eval inputs that may break the rules on purpose: report only whether each one serves its eval.
<For a revision: the diff is the output of git -C <root> diff origin/main -- <skill folder>.
For a renamed skill, the earlier version is the output of
git -C <root> show origin/main:plugins/stateful-y/skills/<earlier name>/SKILL.md.
Report only rule breaks in text the diff adds or changes. Read the rest only to judge that text.>
Report each rule break once: the file and line, the rule section heading it breaks, the text,
the fix, and its kind:
- form: wording, language, layout or frontmatter syntax, with no change to what the skill does;
- behaviour: a change to a step, a mode, a trigger in the description, the report, or an
  expectation in evals/evals.json.
Report at most 15 findings, most important first. Do not edit any file.
Then count the words of each sentence in the text after the frontmatter, outside code blocks,
tables and headings, and count a code span as one word. List each sentence over 25 words as a
form finding, outside the limit of 15.
```

In revise mode the review covers only the changed text, so a small revision stays small. Rule
breaks in unchanged text wait for a revision of that text.

Then:

- Fix every form finding directly, and list each fix for the report.
- Show each behaviour finding with its proposed fix to the contributor, and wait. Change nothing
  until the contributor decides.

When the agent cannot start another agent, review the text yourself in a separate pass, after
the writing is done, with the same prompt. The report says so.

## Step 5: Run the evals

Follow `<this>/references/eval-runs.md`. It covers the clones, the runs, the grading, one fix,
and the report table. Run the clean configuration pair only when the contributor asks for it.

## Step 6: Check the plugin

Follow these sections of `<root>/docs/pages/how-to/change-an-agent-skill.md`, which holds the
commands:

- "Run the tests";
- "Do a real local install";
- "Try it in a project", including its Codex part.

Run every command from `<root>`. Run the commands of "Do a real local install" in one shell call,
with `CLAUDE_CONFIG_DIR` set on that call: a shell keeps no variable between calls, and a separate
install call changes the contributor's own plugin setup.

The Codex part pushes the branch. Ask the contributor before you push. When `claude` or `codex` is
missing, skip its part and say so in the report. When the tests or the install fail, stop and
show the failure.

## Step 7: Open the pull request and report

Open one pull request in stateful-y-devkit with the `pr` skill. Then report:

- the pull request link, the mode, and the skill folder;
- every direct form fix, and each behaviour finding with the contributor's decision;
- the eval tables and notes from `<this>/references/eval-runs.md`, or why evals were skipped;
- the test, install and Codex results;
- what was not done, and why: for example a declined push, a skipped part, or an open finding;
- how the work ran: with or without reviewer and run agents, and which agent was used.

For a moved skill, the report also names each old copy and its repository. Delete the old copies
once the plugin version is merged, in one pull request per repository.
