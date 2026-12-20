---
name: start
description: "Step 1: fresh copy of this repo, or PROGRESS.md shows step 1 unticked. Works out which assistant is running, whether it has a browser and how familiar the owner is, checks git and push access, connects the folder to the owner's own private GitHub repository where there is not one yet, gets both accounts logged in, then hands off to discover."
---

# Start

First open. Work out what you are running on and who you are talking to, verify the plumbing, and record it in `PROGRESS.md`.

## 1. Which assistant, which mode, and who you are talking to

- Name the assistant from the tools and environment you have: `Claude Code` or `Codex`. If you genuinely cannot tell, ask which app they are in.
- Decide the mode: a browser you can open, read and drive is **browser mode**; otherwise **narrated mode** (`## Your tools` in AGENTS.md).

Now put the progress board on screen, before you ask anything: start it as `## Your tools` in AGENTS.md says and open `http://localhost:8792/tools/status.html` (narrated mode: give the owner the address). Say in one line what it is: the steps and their business facts, filling itself in as you go, nothing for them to touch. A `confident` owner may decline: offer once. Leave it there until the site preview takes the pane at build.

Then ask the one question you cannot work out, as experience, never "how technical are you":

> Before we start: have you used GitHub before, or is this your first time?

Their answer sets the `Familiarity` line: never used it or unsure is `new`; used it a bit is `some`; comfortable with git and the command line is `confident`. Someone who has just built something in a chat is `new` unless they say otherwise. Say back in one sentence what it means and that they can ask you to speed up or slow down.

Write `Assistant`, `Mode` and `Familiarity` into `PROGRESS.md` now, and tell the owner in one sentence which mode you are in and what it means for them.

## 2. Preflight

Run all of these (in parallel where you can), then report one short list of ticks and fixes, each with the owner's next action. Never show raw git output: translate it, quoting at most the one line that matters.

- **You are standing in the kit, not next to it.** Confirm `AGENTS.md` and `PROGRESS.md` are in the current directory. If not, look one level down (a clone without a trailing `.` nests the kit, so `CLAUDE.md` never loads and every path is wrong). If found there, say it is a two-minute fix, move the contents up (including `.git`, `.github`, `.agents`, `.claude`), remove the empty subfolder, and check again. Do not carry on from the wrong folder.
- **Is this folder a repository yet?** `git status`. `fatal: not a git repository` is not a fault: it is what a zip download has. Say nothing is wrong and GitHub is set up together in section 4, and skip the three checks that need a repository (`git remote -v`, the branch and clean-tree check, the rehearsal push); the two `git config` lines still run.
- `git --version` prints a version. If it does not, Git is not installed: point them at the Git section of `docs/getting-set-up.md`.
- `node --version` prints a version. If it does not, point them at the Node section of `docs/getting-set-up.md`: the kit's checks run on it, so do it now rather than at step 4.
- `node_modules/` exists. If not, say the kit's page checks need one download of a few tens of MB that never touches the website, ask, and on a yes run `npm install` once.
- On macOS only, `gh --version` prints a version. Missing is not fatal but it is the easiest GitHub sign-in; the lines are in the Mac paragraph of the Git section of `docs/getting-set-up.md`. Windows has no `gh`: the dry-run push is the credential check, and a browser sign-in window is expected.
- `git remote -v` shows `origin` on github.com with the path starting with the owner's own GitHub username (ask for it if you are unsure). `origin` is the nickname for the GitHub address this folder saves to. Someone else's username, `DirectiveKits` included, means a copy of the kit they cannot push to: section 4 gives them one of their own and repoints it; nothing they have written is affected.
- No remote (`git remote -v` prints nothing, or `'origin' does not appear to be a git repository`) means no GitHub address yet; section 4 fixes it. Carry on with everything else first.
- `git status` shows branch `main` and a clean tree.
- `git config user.name` and `git config user.email` both print something. If either is empty, ask for the name they want on their work and set both with `--global`, using the email address they used for GitHub.
- `git push --dry-run origin main` finishes silently (where there is a remote; otherwise section 4 does this job). It tests connection and sign-in without sending anything. A browser sign-in window is fine: the owner completes it, then run it again. A password prompt in the terminal, or an error, goes to the **push rejected** rows of the `help` skill.

Record the result in one line in the `## Log` of `PROGRESS.md`.

If something still fails, follow `## When stuck` in AGENTS.md and carry on with everything that does not depend on it. The version check is in `## Every session, first` in AGENTS.md, not here.

## 3. Log in now, not later

Sign both accounts in today, so any surprise happens now rather than at deploy.

- Browser mode: open `https://github.com/login`, tell the owner the browser is theirs to type in, and wait; confirm by reading the page. Same for `https://dash.cloudflare.com/login`. A permission card (Allow once, Always allow, Deny) is the app asking: tell them to click **Always allow**. If the browser will not open, switch to narrated mode, change the `Mode` line, and carry on.
- Narrated mode: ask the owner to open both addresses in their own browser and say when each shows them signed in; if the screen differs from what you described, ask them to read it back.

No Cloudflare account yet means they create one now, typing everything themselves. Note in the log that the account is new: Cloudflare sometimes holds a brand-new account back from publishing for a day or two, so deploy may have to wait.

## 4. Connect it to GitHub

Skip if section 2 found `origin` on the owner's own account and the rehearsal push finished. Otherwise (the ordinary path for a zip download) say first, in two sentences: the folder on this laptop is the website; GitHub is the second copy, off the laptop, that keeps every version and that the host publishes from.

1. **Make the folder a repository.** `git init -b main` in the project root. Tell the owner nothing has left the laptop. If `-b` is refused, `git init` then `git branch -M main`.
2. **Their name on the work**, if section 2 found either line empty: `git config --global user.name` and `git config --global user.email`, the email being the one they used for GitHub.
3. **The owner makes an empty repository on GitHub.** Browser mode: open `https://github.com/new` and read them the form; narrated mode: give the address and ask what they see. Four things to settle:
   - Owner: their own account.
   - Repository name: their business, lowercase with hyphens, `smith-plumbing`.
   - **Private.** `content/` holds their notes and original phone photographs; only `site/` is published.
   - **Add nothing.** No README, no `.gitignore`, no licence: a file of its own gives a history this folder does not share and the push is refused with `refusing to merge unrelated histories`. If one already has a README, the paragraph after step 7 is the way out.

   Then **Create repository**; read the address `https://github.com/<their-name>/<repo>` off the page they land on.
4. **Point the folder at it.** `git remote add origin <that address>`, then `git remote -v` and read it back: their username, their repository name. If `origin` was already there and wrong, it is replaced rather than added: `git remote set-url origin <that address>`.
5. **The first save.** `git add -A`, the one time this kit stages the whole folder because everything is new. `.gitignore` keeps `node_modules/`, `.env` and the never-publish file out; run `git status` and confirm none is listed. Then `git commit -m "Start from the Directive Website Kit"`.
6. **Send it up.** Say in a sentence what is about to leave the laptop — the kit, whatever of the brief exists, anything already in `content/assets` — into their own private repository, and wait for a yes. Then `git push -u origin main`. On Windows a browser window asks them to sign in to GitHub and authorise: theirs to complete, then push again. A password prompt in the terminal, or a rejection, goes to the **push rejected** rows of the `help` skill.
7. **Confirm it landed.** Read the repository page, or have the owner read it back: the files are listed and it says **Private** beside the name. Write one line in the `## Log` of `PROGRESS.md` saying the repository is connected, with its address.

Offline or GitHub not cooperating: this section waits. Say every save is on the laptop, log where it stopped, and carry on; `deploy` will not run without it.

If the repository on GitHub already has a commit in it — a README was ticked, or they used **Use this template** on the kit repository and now have two copies — do not merge the histories and never use `--allow-unrelated-histories`. This folder holds their work: make a new empty repository as above, `git remote set-url origin` to it, and push; the stray one is theirs to delete.

A confident owner on a Mac with `gh` signed in can do steps 3, 4 and 6 at once: `gh repo create <name> --private --source=. --remote=origin --push`, after the commit in step 5. Read it out, let them run it, and confirm as in step 7.

## 5. The journey, in one screen

In under 120 words: six steps to a live website they own outright, an afternoon for most (two sittings for some), progress saved at every step, and two more waiting whenever they want them, their own web address and getting found on Google. Then ask whether they have their material to hand: logo, photos, service list, contact details, a testimonial, an idea for the web address. None of the visuals is needed: every template looks finished without them. Tell them to drop logo and photo files into `content/assets/` now, and help them find the folder.

## Done when

Assistant, mode and familiarity recorded, preflight run and reported, both logins seen, assets folder mentioned, and the folder connected to its own private repository on GitHub with the first push landed — or, where that could not happen today, the reason written in the log. Neither a rehearsal push that cannot run nor an unfinished section 4 blocks the next step: log it, and it becomes the first thing `deploy` does. Tick step 1 in `PROGRESS.md`, add a log line, and move to `discover`.
