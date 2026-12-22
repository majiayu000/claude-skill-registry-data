---
name: fresh-recall
description: >
  Alex Tong's /fresh-recall — brings back a resume prompt that /fresh saved, when the line to paste
  was lost. Lists the newest saved prompts, waits for the user to pick one, checks git
  against it, then continues from it. Use when the user says "I lost my fresh prompt", "I forgot to
  copy the fresh line", "I cleared before copying", "show my old fresh prompts", or "bring back the
  last fresh". Not for saving a new prompt: that is /fresh.
model: inherit
---

# /fresh-recall

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

> **Finding this plugin's files.** The command below uses `${CLAUDE_PLUGIN_ROOT}`, which Claude Code sets to this plugin's folder. If it is empty (Codex, ChatGPT), `recall.sh` is in the same folder as this `SKILL.md`: use its full path in place of `${CLAUDE_PLUGIN_ROOT}/skills/fresh-recall/recall.sh`.

`/fresh` saves every resume prompt to its own file in `~/.claude/fresh/`, and `/clear` does not touch them. The user lost the line that points at one. Find it with them, then pick the work up.

**Until the user has picked a prompt, only list.** Do not edit, commit or delete anything, and do not start on any of the work the prompts describe.

## 1. List the saved prompts

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/fresh-recall/recall.sh"
```

If the user typed something after the skill name, pass it as one quoted word or phrase: `recall.sh "<word>"` lists only the prompts that contain it.

It prints the 10 newest, numbered, each with its path and the first line of its where, goal and next sections. `NONE` means nothing matched. With a word, run it once more without the word. Without one, no prompt is saved on this computer: say so in one line, add that in Claude Code `/resume` reopens the cleared conversation itself, and stop.

## 2. Ask which one

Print the list as markdown, keeping the script's numbers, two lines per prompt:

```
1. **Login form** · Today 2:50 PM · my-app
   Next: finish the error messages
```

- **The bold part:** what the work is, in five words or fewer, from the goal line. Two prompts on the same work need names that tell them apart.
- **Then** when it was saved, from the file name (local time), and the folder's name. **Next:** the next step in a few words.

End with one line, `Reply with a number, a word to search for, or "more".` and end your turn. Do not use a question menu: it holds four options at most.

Always ask, even when one prompt looks like the obvious one. Two sessions often save within a minute of each other, so the newest is not always the lost one.

When the user answers:

- **A number:** that prompt. Go to step 3.
- **"more":** run `recall.sh --from <the last number shown>` and list the next ten the same way, numbered on from there.
- **Anything else:** match it against the list; if nothing there fits, run `recall.sh "<their words>"` and list what it finds.

## 3. Check it is still true

Read the picked file in full. Then, before acting on it, compare what `## Where you are` says with the folder it names. Do this even when the prompt does not ask for it; prompts saved before Fresh 2.5.0 do not.

```bash
git -C <folder> rev-parse --abbrev-ref HEAD
git -C <folder> status --short
git -C <folder> log --oneline -8
```

Write the folder's full path out in each line, with no `cd` and no shell variable: Claude Code stops to ask permission for either. An error that the folder does not exist is an answer too.

- **Nothing moved:** go to step 4.
- **Something moved** (a new commit, another branch, files changed, the folder gone): say in one line what changed, and whether the prompt's next step looks done already, because another session may have picked it up. Ask before acting. Never switch branches to match the prompt.
- **This session was opened in another folder:** that is not a change in the work, and the user picked this prompt knowing its folder. Say in one line which folder you are working in, read that folder's `CLAUDE.md` or `AGENTS.md` if it has one, and run every command there.

## 4. Continue from it

Follow the prompt as if the user had pasted `Read <path> and continue from it.` Start on its `## Next`. Do not summarise the prompt back to them.
