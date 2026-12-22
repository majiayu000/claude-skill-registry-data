---
name: fresh
description: Alex Tong's fresh — restart this session cleanly when context is running low, has gone polluted, or the session went sideways. Finishes the step it is on and commits the session's work first, then saves a short resume prompt that carries only what the next step needs, and prints one line to continue from it and copies it to your clipboard; you type /clear and paste that line, and the next session starts lean.
argument-hint: "(optional) what the next session should focus on"
disable-model-invocation: true
model: inherit
---

# /fresh

You are ending this session and seeding a clean one. Do all of this in **one turn**. Do not ask questions. Do not print the resume prompt — it goes to a file, never to the screen.

## 1. Reach a good pausing point first

Low context is a reason to wrap up, not to drop what you are holding. Do not stop mid-step, and do not rush the step either: half-finished work costs the next session far more than the few tool calls it takes to land it.

- **Mid-change** (a file half edited, a change applied to some files but not the rest, a build or test you just broke): finish that one unit until nothing is broken. Same care as if context were plentiful.
- **Do not start anything new.** The next item on the list goes in `## Next`, not into this turn.
- **Too big to finish well in the room left:** stop at the last point where nothing is broken, and write exactly what is half done, file by file, into `## Next`. A clean stop beats a rushed finish.
- **Between steps already:** nothing to finish. Go straight to committing.

Then **commit the session's work**, so nothing is lost:

- Only inside a git repo, and only files this session changed. Stage them by name; never `git add -A` or `git add .`. Files you did not touch stay exactly as they are.
- Never stage anything that looks like a secret: env files, private keys, credential files.
- Commit on the current branch. The message says what the work is, and says plainly if it is partial. Never push, merge, rebase, or switch branches.
- If the repo's own instructions say not to commit, do not commit. If a hook rejects the commit, fix it only if the fix is small and inside your own change; never use `--no-verify`. Otherwise leave the files uncommitted and name them under `## Where you are`.

## 2. Gather facts — never from memory

One Bash call:

```bash
date -u +%Y-%m-%dT%H:%MZ
date +%Y-%m-%d-%H%M%S
pwd
git rev-parse --abbrev-ref HEAD 2>/dev/null
git status --short 2>/dev/null
git log --oneline -8 2>/dev/null
git worktree list 2>/dev/null
git stash list 2>/dev/null
```

The second line is the **stamp**: step 4 names this run's files with it.

If `pwd` is under a `.claude/worktrees/` path, or `git worktree list` shows it as a linked worktree, the prompt **must** say so in its first lines and forbid `git checkout`. This is the mistake a fresh session makes most.

## 3. Compose the resume prompt

Second person, imperative. It is a prompt the next session **acts on**, not a document it reads. **400 words at most; shorter is better.** Reference files by path; never paste their contents. If something is already written down — a plan, a STATUS file, a commit — point at it instead of restating it.

The point is a lean restart. Every line must pass one test: **would the next session do the next step worse without it?** If not, cut it.

- **Finished work stays out** unless the next step builds on it. Then it is one line where it is needed ("the route is in `src/api/orders.ts`; build the form against it"), never a recap of the session.
- **Dead ends, abandoned approaches, and the back-and-forth that got you here stay out.** If one matters, it goes in as one line under *Decided* or *Corrected*.
- **Decisions** that only governed finished work stay out too.
- **Say each thing once.** Never copy what a file the prompt points to already says, and never repeat one section in another. If `## Read first` names a spec, `## Next` says which part of it to act on, not what it says.
- **Only what this session checked is written as fact.** A claim it never confirmed with a command, a test run or a file it read (tests pass, the deploy is live, the bug is fixed) is marked `(not checked)` or left out. The next session trusts this prompt, so a guess written as fact becomes its starting point.

Over the limit, cut in this order: repeats first, then finished work, then detail the next session can read from a file or from `git`. Short warnings that stop a wrong move (a stale build, a port that is not yours, a command not to run) are cut last.

The first lines, before any heading, are exactly:

```
Resume from this prompt, written <the date from step 2>. Act on it directly; do not summarise it back to me.
First compare the folder, the branch, `git status --short` and the last commit with Where you are. If any differ, the work moved on after this was written: say in one line what changed, and ask before acting on this prompt. Never switch branches to match it.
```

The second line is there because the prompt can be pasted hours or days later, or in another folder, and what it says about git is only true as of the date in the first line.

Then these sections, headings verbatim, in this order. Leave out a section with nothing in it; never fill one with "none".

1. `## Where you are` — cwd, worktree path if any, branch, ahead/behind, last commit, dirty files, stashes, open PR, a dev server if you know one is running. The worktree warning goes here.
2. `## What we're doing` — the goal and why. Three sentences at most.
3. `## Decided — do not reopen` — each decision the remaining work depends on, with its one-line reason.
4. `## Corrected` — every time the user corrected you this session, rewritten as a rule the next session follows. The rule, not the story of the mistake.
5. `## Next` — the first task only, concrete enough to start without asking anything. If tasks remain after it, end with one line: `Then read <plan file path> for the rest: <each remaining task, by name>.` Names only; their detail is in the plan file.
6. `## Read first` — the source-of-truth files. Paths only.
7. `## Skills` — skills or commands the next session should invoke, if any, written the way this tool starts them (`/name` in Claude Code, `$name` in Codex).

If the user passed an argument (the text typed after the skill name), it overrides your inference for sections 5–7.

### The plan file

When more than one task is left, every task still to do goes in one plan file, with the detail each needs. The prompt stays short, and no task is lost however many times the user restarts.

- **Which file.** If this session was resumed from a prompt that named a plan file, or a plan file in the repo already holds this work, use that one: mark what this session finished as done and add any new tasks. Never start a second plan for the same work. Otherwise write a new one in step 4, `~/.claude/fresh/<stamp>-plan.md`.
- **A plan file in the repo** is updated before the commit in step 1, so the commit carries it.
- **What goes in it:** every task still to do, in order, the first one included, each with what the next session needs to do it well: the files, the exact wording the user asked for, the decisions that apply only to that task. No word limit, but no session recap and no dead ends. `## Next` points at the first task's entry instead of copying it.
- **One task left:** no plan file, and `## Next` has no `Then read` line.

**Redaction.** This text and the plan file are saved to files the next session reads, and may end up on screen in a recording. No API keys, tokens, passwords, or private URLs — including any that appeared earlier in this conversation. Say "the key in the keychain", never the key.

## 4. Save it

One Bash call. Each run's files are named by the stamp from step 2, so two sessions never overwrite each other's prompt. The folder is `~/.claude/fresh/` in every tool, Codex included; never save to `~/.codex/` or anywhere else.

The three `PLAN` lines go in only when step 3 calls for a plan file in `~/.claude/fresh/`: `p` is `<stamp>-plan.md` for a new one, or the path of the plan this session resumed from, rewritten in full. Leave them out when there is no plan file, or when it is in the repo.

```bash
umask 077; dir="$HOME/.claude/fresh"; mkdir -p "$dir"; chmod 700 "$dir"
f="$dir/<stamp>.md"
p="$dir/<stamp>-plan.md"
cat > "$p" <<'PLAN'
...the whole plan...
PLAN
cat > "$f" <<'FRESH'
...the composed prompt, verbatim...
FRESH
echo "saved $(wc -w < "$f") words"
line="Read $f and continue from it."
copied=no
if command -v pbcopy >/dev/null 2>&1; then printf '%s' "$line" | pbcopy 2>/dev/null && copied=yes
elif command -v wl-copy >/dev/null 2>&1; then printf '%s' "$line" | wl-copy 2>/dev/null && copied=yes
elif command -v xclip >/dev/null 2>&1; then printf '%s' "$line" | xclip -selection clipboard 2>/dev/null && copied=yes
elif command -v clip.exe >/dev/null 2>&1; then printf '%s' "$line" | clip.exe 2>/dev/null && copied=yes
fi
echo "copied=$copied"
echo "$line"
```

**If either file did not save, stop here.** Print the error. Do not tell the user to clear a session whose prompt did not save. A failed copy is not a failure: the line is still printed in the receipt.

## 5. Print the receipt — nothing else

Copy the last line step 4 printed into the receipt exactly, full path included. Print the receipt as markdown, never inside a code block, so `/clear` renders bold and in code color and stands apart from the line to copy.

**Name the session you are leaving.** In Claude Code, `/clear` takes a name and puts it on the conversation being left, so `/resume` lists it under that name. If the line is ever lost, that is a second way back. Write `<name>` as two or three lowercase words from `## What we're doing`, joined by hyphens, such as `login-form`. In Codex, write `/clear` with no name.

If step 4 printed `copied=yes`:

```markdown
Resume prompt saved. This line is on your clipboard:

Read <the full path step 4 printed> and continue from it.

Type **`/clear <name>`**, paste, and press Enter.
```

If it printed `copied=no`:

```markdown
Resume prompt saved. Copy this line:

Read <the full path step 4 printed> and continue from it.

Then type **`/clear <name>`**, paste the line, and press Enter.
```

## 6. Stop

**End your turn immediately.** Say nothing after the receipt. Never type `/clear` for the user, paste for them, or send keystrokes to the terminal — the user types `/clear`, pastes the line, and the next session reads the file and continues from it.
