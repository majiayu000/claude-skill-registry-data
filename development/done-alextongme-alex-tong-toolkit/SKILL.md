---
name: done
description: >
  Alex Tong's /done — answers "can I close this conversation?" by checking that every change
  this session made is committed, pushed and merged, and that nothing it started is still running.
  Use when the user asks "can I close this?", "am I done?", "is everything saved?", "is everything merged?",
  "safe to close?", "are we done here?", or says they are about to end the session. Reads git
  state only; changes nothing unless the user says yes to the one fix it offers.
model: inherit
---

# /done

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

Answer one question: **if the user closes this conversation now, is anything lost or left half done?** Short answer, plain words. Assume the user may be new to git.

## 1. List what this session touched

From the conversation, list every folder where this session edited, wrote or deleted a file, ran a git command, or started something. Include worktrees, folders you moved into, and the current folder. Leave out folders you only read.

If the conversation was compacted and you are not sure what was touched, include the folders you are unsure about and say so in the answer.

## 2. Check each folder from git, never from memory

One Bash call, with the folders from step 1:

```bash
for d in "<folder>" "<folder>"; do
  echo "=== $d"
  top=$(git -C "$d" rev-parse --show-toplevel 2>/dev/null) || { echo "NOT A GIT REPO"; continue; }
  main=$(git -C "$d" symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null \
    || for c in origin/main origin/master; do git -C "$d" rev-parse -q --verify "$c" >/dev/null && { echo "$c"; break; }; done)
  echo "repo: $top | branch: $(git -C "$d" branch --show-current) | default: ${main:-none}"
  echo "upstream: $(git -C "$d" rev-parse --abbrev-ref '@{u}' 2>/dev/null || echo none) | remotes: $(git -C "$d" remote | tr '\n' ' ')"
  echo "--- not committed";  git -C "$d" status --short
  [ -n "$(git -C "$d" remote)" ] && { echo "--- on no remote"; git -C "$d" log --oneline --source --branches HEAD --not --remotes | head -30; }
  [ -n "$main" ] && { echo "--- not on $main"; git -C "$d" log --oneline "$main..HEAD" | head -20; }
  echo "--- worktrees";      git -C "$d" worktree list
done
```

If commits show as not on the default branch but the branch has an upstream, a pull request may have merged them on the host (a squash merge changes the commit ids). When `gh` is installed, run `gh pr view <branch> --json state,url` in that repo and trust its answer.

## 3. Sort what you found

**Blocking.** Closing now loses work or leaves it half done:

- Files this session changed that are not committed.
- Commits listed under `on no remote`: no remote has them, so they exist only on this computer. Each line names the branch it was found on; count only branches this session worked on. Commits already on a remote never show here, so a branch with `upstream: none` whose work was merged into the default branch and pushed is not blocking.
- Commits on a branch that is not merged, when this session meant to merge them. A branch pushed for a pull request on purpose is not blocking: say where it is.
- A worktree that holds work not yet merged.
- Something this session started that has not finished: a background command, a subagent, a long build. Closing stops it or loses its result.
- Something you said you would do and did not, or a question to the user still open.
- A file worth keeping that exists only in a temp or scratch folder.

**Not blocking.** One line each, only if it applies:

- A repo with no remote: commits stay on this computer, by design.
- A leftover worktree whose work is already merged. It can be removed.
- Changes in a folder that is not a git repo: saved on disk, not in git. Skip what Claude Code or another tool keeps for itself, outside git on purpose: Claude Code's memory folder (`~/.claude/projects/<project>/memory/`), Codex's own folder (`~/.codex/`), and files a tool wrote on its own, such as browser-test screenshots and logs (`.playwright-mcp/` and the like). A note about them is noise.
- Changes that were already there before this session started.

**Say nothing** about worktrees and branches this session did not create or work in, even if they hold unmerged work or changed during the session. Another session owns them.

## 4. Answer

The verdict is the first line. Then one line per item, no more. Name repos by folder name and files by name (three at most, then "and N more"). Say what each state means: "committed but not pushed, so it is only on this computer".

When it is safe:

```
✅ Yes, close it. Everything from this session is committed, pushed and merged.
```

Add a `📝 Note:` line below it for each non-blocking item, if any. Always start it with the 📝, so a note stands out from the verdict at a glance.

When it is not:

```
❌ Not yet. 2 things would be left behind:
1. my-app: 3 files changed but not committed (app.ts, styles.css, README.md)
2. website: 1 commit not pushed, so it is only on this computer

Want me to commit and push both? (recommended)
```

## 5. The one gate: fix only after a yes

End a "Not yet" answer with one offer: the fix you recommend, as a yes or no question. Then stop and wait. Never commit, push or merge before the yes. The user asked a question, not for an action.

On a yes:

- Follow the repo's own rules (its CLAUDE.md or AGENTS.md, contributing guide, commit hooks) for branch, message and merge.
- Stage files by name. Never `git add -A` or `git add .`.
- Never force-push, never skip hooks with `--no-verify`, never delete a branch or worktree that holds unmerged work.
- Run step 2 again and give the new verdict.

What you cannot fix, such as a task still running, gets one line on what to wait for.
