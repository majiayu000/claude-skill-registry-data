---
name: work-items
description: >-
  Where a project keeps its ideas, pitches, follow-ups and spikes (GitHub issues, files,
  chat or another tracker), read from the `## Work items` section of `CLAUDE.md` by a script; how to file a
  finished piece of work's follow-ups as issues in one yes; and the `Part of` line a PR
  carries when its feature started from a pitch or idea issue or another tracker's item. Use whenever a skill reads,
  files or links an idea, pitch, follow-up or spike, or when work ends with loose ends to
  record. Not for tracking a work item's stage.
user-invocable: false
---

# work-items

One home for "where does this kind of work item live", so no skill guesses a repo or a
label. The team's own tool decides the stage of a work item; this skill is the code side.

## Where each kind lives

Run the script from the project root (it reads `CLAUDE.md` from the working directory).
Take answers from its output, never from reading `CLAUDE.md` by eye.

```bash
node "${CLAUDE_PLUGIN_ROOT}/skills/work-items/scripts/work-items.mjs" read
```

It prints JSON: `ideas`, `pitches`, `followUps`, `spikes` and `whenFeatureCloses`. Each kind
has `in` (`issues`, `files` with a `path`, `chat`, or `tracker` with a `prefix`), plus `repo`
and `label` for issues.

- **Ideas, pitches, follow-ups** accept issues, files or chat.
- **Ideas and pitches** also accept items in another tracker (`in: tracker`). Follow-ups
  never do: a follow-ups line naming one is ignored, so they stay in chat.
- **Spikes** accept draft PRs only (`in: prs`).
- A label or repo always comes from this JSON. Never name one in a skill, or invent one.
- No section, or no line for a kind: the JSON holds today's default, so behave as before.
  Chat means the calling skill does what it does without this skill.

## Line shapes

The lines of `## Work items`, one per kind, all optional. A line that doesn't match one of
these is ignored, so word it exactly.

- Ideas, pitches, follow-ups, as issues: ``- Pitches: GitHub issues in `owner/name` labelled `label` ``.
- The same in the current repo: ``- Follow-ups: GitHub issues in this repo labelled `follow-up` ``. `this repo` works with or without backticks.
- Ideas, pitches, follow-ups, as files: ``- Ideas: files in `docs/ideas/` ``.
- Ideas, pitches, follow-ups, in chat: `- Follow-ups: in chat only`.
- Ideas and pitches in another tracker: ``- Pitches: items in another tracker, referenced as `AB#<id>` ``. The literal `<id>` is part of the line; `AB#123` there is off the grammar. Ideas there mean pitches there too.
- Spikes, draft PRs only: ``- Spikes: draft PRs in `owner/name` labelled `label` ``, or `draft PRs in this repo labelled ...`.
- What happens to the source when a feature closes: `- When a feature closes: leave its pitch or idea open`, or `close its pitch or idea`.

## Filing follow-ups

Applies when `followUps.in` is `issues`. For `files` or `chat`, or no setting, file nothing
and say nothing about the setting (no tip to add one, no repo or label named): the calling
skill does what it does today.

1. At the hand-off, gather the whole list of follow-ups.
2. Ask once, for the whole list: where it goes (`followUps.repo`, `followUps.label`) and
   what each issue is. One yes files all of it. The user can drop items ("file the first
   two").
   The caller's own closing asks (commit, push, post a comment, a backport offer) join this
   one question, and nothing is asked after it.
   End the reply with that question, even when you also show what would be filed or the
   tracker can't be reached from here: showing the commands is not asking.
3. On the yes, file each in that repo with that label. Body from `git-workflow`'s issue
   template.
4. Each body links back to its source: the PR, or the plan or change file by name, never by
   path, or, with neither, the fix by name or its commit. A PR in another repo is
   `owner/name#N`; in the same repo, `#N` will do.
5. Say what was filed, as links.

Nothing is filed without the setting and a yes.

## Part of lines

When `BRIEF.md` has a `Source pitch:` or `Source idea:` line naming an issue or another
tracker's item, the PR body carries `Part of <ref>` alone on its line: `#N` in the same repo,
`owner/name#N` in another, `<prefix>#<id>` (such as `AB#123`) for another tracker's item.

- Check the body first: `node "${CLAUDE_PLUGIN_ROOT}/skills/work-items/scripts/work-items.mjs" part-of <body file | ->`
  prints the references already on `Part of` lines, as `owner/name#N`, or as written for
  another tracker's item (no `/` in it). Never pass one of those to `gh`.
- A body that already has a `Part of` line, from anyone, is left as it is. Never add a second.
- `Part of` never replaces `Closes`. A PR can carry both.
- A source idea file gets no line.
- Another tracker's item goes only on a `Part of` line: never after `Closes`, `Fixes` or any
  other word, and never in a PR title, whatever `whenFeatureCloses` says. Some trackers move
  an item on those words. Never change the item itself; the team's tracking tool owns it.

## From lines

A pitch can carry a `From` line that names the idea it came from, then any spikes. Read it,
never write it.

- The line is `From <ref>, <ref>, ...` alone on its line: `#N` is the same repo as the pitch,
  `owner/name#N` another. Any case, spaces after the commas optional, trailing spaces fine.
- The first reference is the idea. Each one after it is a spike PR. `From #12` names an idea
  and no spike.
- Other text on the line, or `from` inside a sentence, means no references. `Part of` is not
  `From`.
- A `From` line names only GitHub issues and PRs. `From AB#12` is no reference.
