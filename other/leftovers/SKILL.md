---
name: leftovers
description: >
  Alex Tong's /leftovers — finds work left behind in any git repo on this computer, whichever
  session left it: files not committed, commits no remote has, stashes, a rebase or merge never
  finished, and worktrees that are gone or already merged. Use when the user asks "did I leave
  anything behind?", "any leftover work?", "what's uncommitted anywhere?", "what's not pushed?",
  or before wiping or replacing a computer. Reads git state only and changes nothing.
model: inherit
disallowed-tools: ["Edit", "Write", "MultiEdit", "NotebookEdit"]
---

# /leftovers

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

> **Finding this plugin's files.** The commands below use `${CLAUDE_PLUGIN_ROOT}`, which Claude Code sets to this plugin's folder. If it is empty (Codex, ChatGPT), `leftovers.sh` is in the same folder as this `SKILL.md`: use its full path in place of `${CLAUDE_PLUGIN_ROOT}/skills/leftovers/leftovers.sh`, and run it from the user's folder as usual.

Answer one question: **is there work anywhere on this computer that exists only here, or that was left half done?** It covers every repo, whichever session or person left the work. `/done` answers the same question for the current session only. Assume the user may be new to git.

This skill changes nothing. It never commits, pushes, stashes, fetches, prunes, removes or checks anything out. Fixing an item happens later, in that folder, and only if the user decides to.

## 1. Run the sweep

One Bash call. With no folder from the user:

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/leftovers/leftovers.sh"
```

If the user named a folder ("check my projects folder"), pass it: the script then checks the repos inside that folder instead of the ones from the session history.

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/leftovers/leftovers.sh" "<folder>"
```

It takes up to half a minute on a computer with many repos. Where it looks: the folder each past Claude Code or Codex session started in (read from the first lines of Claude Code's saved sessions, and from the folder column of Codex's session index, nothing else from them), the repos inside those folders, and the repos next to each repo found. It skips temp folders, the trash, `~/Library`, `~/Pictures` and the plugin copies Claude Code and Codex manage.

## 2. Sort what it printed

Each line under a `REPO` starts with a kind:

**Could be lost.** It exists only on this computer, or is half done:

- `UNCOMMITTED`: files changed in that folder and never committed.
- `NO-REMOTE`: commits on that branch that no remote has. It goes by what this computer last heard from the remote, so a push made from another computer can still show here.
- `STASH`: changes set aside with `git stash` and never brought back. Stashes belong to the whole repo, not to one worktree.
- `PAUSED`: a rebase, merge, cherry-pick, revert or bisect that was started and never finished. The folder looks normal but is stuck midway.
- `DETACHED`: commits made while on no branch. These are the easiest to lose.

**Clutter, nothing to lose:**

- `MERGED-WORKTREE`: a worktree whose work is all in the main branch. It can be removed.
- `MISSING-WORKTREE`: the folder was deleted, but git still lists it.

**By design:** `NO-REMOTE-REPO` is a repo with no remote at all, so everything in it lives only here. Mention it once, as a note, not as a problem.

**Not checked:** `UNCHECKED` is a repo whose own git config names a command for git to run on its files (a filter driver). The sweep does not run `git status` there, because that would run the command. Say so in one line; the user can check that repo themselves if they trust it.

**Not read:** an `UNREAD` line after the summary counts older Codex sessions that could not be read: Codex's session index could not be opened (it needs `sqlite3`), their files are compressed, and `zstd` is not installed. The folders they ran in were not checked. Say so in one line, as a note, with the fix: install `zstd` (on a Mac, `brew install zstd`) and run this again.

## 3. Answer

The verdict is the first line:

```
🧺 12 repos have work that exists only on this computer.
```

or

```
✅ Nothing left behind in 78 repos.
```

Then the items, most recent first, one line each, in plain words. Name repos by folder name, and the worktree or branch when there is one. Say what the state means and how old it is:

```
1. my-app (worktree fix-nav): 3 files changed but not committed, last changed 2 hours ago
2. website: 4 commits on branch redesign that no remote has, newest 3 days ago
3. notes: a rebase was started and never finished
```

- **Changed in the last hour:** add "another session may still be working here". That includes this one.
- **More than 10 items older than 30 days:** list the 5 most recent of them, then one line, "and N more untouched for over a month".
- **Clutter and by-design items:** one `📝 Note:` line each at the end, or one line with a count if there are more than three.
- End with the summary's numbers in one line: how many repos and worktrees were checked.

## 4. The one gate: which one matters

End with one question: which item to open, with a recommendation. Recommend the most recent item that could be lost, since it is the most likely to be work someone still needs:

```
Want me to open 1 (my-app, fix-nav) and show what's in it? (recommended)
```

Then stop and wait. The user knows which of these matter; the sweep does not.

On a yes, look without changing anything. Start every git command with the same safety flags the script uses, so a repo's own config cannot run a command, and git writes nothing:

```bash
git --no-pager --no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null -c log.showSignature=false -C <folder> ...
```

- Changed files: `status --short --ignore-submodules=all` and `diff --stat --no-ext-diff --no-textconv`. Names and line counts only. Show the content of a file only if the user asks for it.
- Commits: `log --oneline <branch> --not --remotes | head -20`.
- A stash: `stash list` and `stash show --stat stash@{N}`.
- A paused operation: `status`, which names it and says how to continue or abort.

Never open an `UNCHECKED` repo this way: its status and diff run its filter command.

Then recommend one next step in plain words: commit and push it, merge it, finish or abort the rebase, or, for work the user says is dead, delete it after a last look. Say how, and that it happens in that folder: the user runs it, or opens a new session there and asks. Never do it from this skill.

## Rules

- Run only the script and the read-only git commands above, with the safety flags. Never `git fetch`, which changes what this computer knows about the remote, and nothing that writes.
- Never read the saved sessions beyond what the script reads.
- Never print the content of changed files, stashes or commits unless the user asks for that one.
