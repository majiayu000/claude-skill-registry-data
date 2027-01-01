---
name: initiate
description: Sets up a repo for agents, gitignored. Invoke in a fresh clone, or on "initiate", "set up this repo", "new repo".
---

# initiate

bootstrap this repo so an agent can work in it without guessing. a description the user passed is used, the rest is worked out from the repo.

## 1. ignore first, before you write anything

the step that gets missed, and not recoverable once a file is committed.

- not a git repo: stop and ask before `git init`.
- the notes files are `.claude/CLAUDE.md`, `.claude/log.md`, `.claude/tbd.md`, `.claude/taste.md`, `.claude/brand.md`, `.claude/plans/`, `.claude/research/`, `.claude/sql/`, `.claude/run/`, `.claude/videos/`, `.claude/refs/`. add each to `.git/info/exclude` once: it is local to this clone, so nothing in the repo changes. never ignore all of `.claude/`: teams commit `.claude/settings.json`, `commands/` and `agents/` there.
- verify: create `.claude/plans/probe`, `git status --short --ignored .claude` shows it as `!!`, not untracked, then delete it. `git ls-files` on the notes paths prints nothing: a tracked notes file is still committed despite the ignore, so flag it and ask. do not continue until both pass.

## 2. read the repo, do not assume

- stack and package manager from `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, lockfiles.
- scripts that actually exist: test, typecheck, lint, build, dev. read them, do not guess the names.
- test runner and where tests live, and config pointing at a layer that does not exist (an `e2e/` never created).
- deploy config: `vercel.json`, `.vercel/project.json`, `.github/workflows`, Dockerfile, Procfile. is there ci at all.
- branches: `git branch -a`, `git symbolic-ref refs/remotes/origin/HEAD`. which is prod, what deploys from it.
- env: `.env.example`, or grep for `process.env` / `os.environ` to find what is required with no default.
- the readme and any notes, for anything that contradicts the above. where they disagree, write down what the code does.

install and run it if that is cheap. a command you ran beats a command you read.

## 3. write `.claude/CLAUDE.md`

short: only what an agent gets wrong without it, never the file tree. cover, only if true:

- one line on what this project is.
- install and run, with exact flags. a non obvious install step is the most valuable line in the file.
- the real commands for test, typecheck, lint, build.
- **verify, fast** and **verify, full:** the commands for cook's two tiers (cook section 5).
- working branch versus prod branch, and what deploys from where. if a push to a branch is a live deploy, say so in those words.
- what ci runs on: every push, or only pull requests and main.
- where env and secrets come from, and which have no default.
- traps found in step 2: anything that made you stumble.
- the git identity this repo commits as (step 5).
- where this repo's notes live: the brain folder, or `.claude/`.
- one line naming which global skills apply. do not copy skill content in.
- a `standing exceptions` heading, empty. only the user adds to it.

no ai attribution anywhere in it.

## 4. the notes

create, if missing, the files and shapes in `playbook` `references/notes.md`: the hub, the log with today's entry ("initiated", what is open), the tbd with the open items from step 2, `plans/`, `research/`. with the brain, link every existing brain note about this repo from the hub and give each a first line back to it. `.claude/sql/` only when there is a database, and it stays in `.claude/` even with a brain, because sql can carry real rows.

re run step 1's check after writing: `git status --short` shows none of the `.claude/` files.

## 5. git identity

never one you made up, never hardcoded.

1. read `git config user.name` and `git config user.email` (local, then global).
2. both set: leave them (except item 4), record them in `.claude/CLAUDE.md`.
3. either empty: ask the user once which name and email this repo commits as, then set them locally.
4. the email set is a private address, not the host's noreply, and the remote is github: offer the noreply address (built as in the next item) before the first commit, not after a rejected push. set it locally only after a yes, and record it.
5. a push rejected because the email is private (github's "block command line pushes that expose my email"): offer the host's noreply address. on github it ends in `users.noreply.github.com`, shown under settings, emails; `gh api user --jq '.id,.login'` gives its two parts (`<id>+<login>@users.noreply.github.com`). set it locally only after a yes, and record it.

## 6. tests, if there are none

never install a framework unasked. propose one sized to the project and wait for a yes:

- which runner fits this stack and why.
- the first real test to write, naming an actual function or route in this repo.
- the fast and full verify commands it would give.
- what a hand test of the main flow looks like.

for anything web that means the runner plus one real test, never a scaffold of empty files. a front end repo, once the user says yes, also gets the in-page probe `~/.claude/tools/responsive-probe.js` copied to `tools/responsive-probe.js`, its `SIZES` kept honest about the devices this project runs on. `node ~/.claude/tools/probe-test.mjs`, the sweep, reads that copy's sizes.

## 7. report

what was created, changed, left alone, and could not be determined. the hand test plan covers install, dev, and `git status --short` showing nothing from `.claude/`.

`/initiate` never commits. it writes only ignored files, lines in `.git/info/exclude`, local git config after a yes, and the brain folder if installed.
