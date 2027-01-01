---
name: automate-me
description: Learn how the user works from past chats and a few questions, and write or update a short rules file loaded every session and a personal skill (my-mode) for the rest.
disable-model-invocation: true
---

# Automate me

Turn the user's working conventions into two files. The few they want in every session go to a short rules file, `~/.claude/rules/<name>.md`. The rest go to one personal `-mode` skill, such as `my-mode`, which runs when they type `/<name>`.

A task-specific skill, or one narrow workflow such as how they write commit messages, is not this skill's job: use `skill-creator` when the session has one, and stop.

## Existing skill

Look for the user's `.claude/skills/**/*-mode/SKILL.md` or `~/.claude/skills/*-mode/SKILL.md` (`my-mode` or `<handle>-mode`) and its rules file, `~/.claude/rules/<name>.md`. If one exists and the user has not said to update it, ask with `AskUserQuestion`: update it (the default for repeat runs) or start fresh (ask why first).

## Mine

1. Find this workspace's transcript folder as `../recall/references/reading-history.md` says, and read only that folder.
2. Take the last 2-4 weeks, or when updating, the time since the skill's file was last modified, and split it into 3 slices.
3. Spawn one subagent per slice in one message. Each brief carries `Switch: history reader`, the folder, its slice and these signals, and asks for a short list of patterns with evidence pointers: response preferences (length, tone, format, "dumb it down" corrections), delegation habits (subagents, models, parallelism), verification posture (what "done" means, unit tests vs live repro, reviewers), code and prose discipline (style, principles, lint tools), process conventions (worktrees, commits, PRs, review and merge tooling), and meta preferences (fixing skills mid-task, proposing new ones).
4. Keep patterns seen in 2+ slices. A preference stated once, or contradicted later, is noise.

## Ask

1. Ask with `AskUserQuestion`, one or two questions per round, 2-4 options each, `multiSelect: true` for category questions, broad areas first. When updating, ask what changed or is missing, not what to capture from zero.
2. Ask which rules must hold in every session, even when the user never types `/<name>`, offering the strongest patterns with `multiSelect: true`. Say that the rules file loads in every session and costs its length each time, so it takes ten lines at most; the rest go to the skill. When updating, also ask whether a line should move between the two files.
3. Finish with one plain chat question for anything the options missed.

## Draft

1. Group the signals into sections only where the user has a specific, non-default rule, such as response style, autonomy, subagents, review and verify, process, or skill authoring. The rules picked for every session go to the rules file, not the skill.
2. Name and path. An existing skill keeps both.
   - Name: `my-mode`. A project skill takes `<handle>-mode`, the user's first name or a chosen identifier, so teammates' skills do not collide.
   - Path: `~/.claude/skills/<name>/SKILL.md`, so it holds in every project. Put it in the project only when the user asks: `.claude/skills/<handle>/<name>/SKILL.md` when the repo has an established personal category for that handle, else `.claude/skills/<name>/SKILL.md`.
   - Rules file: `~/.claude/rules/<name>.md`, which loads in every project, even for a project skill. A rule that holds in one project only stays in the skill.
3. Write the skill with `skill-creator` when the session has one, and the rules file by hand.
   - Updating → edit each file in place: keep what the user has not contradicted, revise what new evidence changes, and add a section only for a new rule.
   - `description`: trigger on the name, `/<name>` and "work in their style", never on generic keywords like "write code". One YAML scalar, quoted when punctuation requires it.
   - `disable-model-invocation: true`, so it runs only when the user types `/<name>`, unless the user wants the agent to load the mode on its own.
   - The rules file: a `#` heading, then one line per rule, with no frontmatter. The skill repeats none of its lines.
   - Write rules as imperatives about "the user", not the author's first name. Point to other skills and principle docs by path, and paste nothing from them.

## Polish

1. Apply `../unslop/SKILL.md` and `skill-creator`'s writing guidelines to every line of both files: a mode skill is not a manual, and each line of the rules file costs tokens in every session.
2. Show both drafts, the rules file first, and ask whether they read like the user, what they missed, and whether a line belongs in the other file. Then ship, skipping `skill-creator`'s benchmark loop; run a description-optimization loop only if trigger accuracy proves a problem.

## Land

The rules file and a skill under `~/.claude/skills/` are done once written, with no commit. Tell the user the rules file applies from their next session. A project skill goes through `../empstack/playbooks/opening-a-pr.md`. Never push to main directly.
