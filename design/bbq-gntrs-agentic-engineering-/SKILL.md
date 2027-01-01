---
name: bbq
description: Only when you type /bbq <time> <thing>. A working demo in a time box, no questions.
disable-model-invocation: true
---

# bbq

the grill: fast, hot, a bit burnt. `/cook` is for work that has to survive, this for work that has to exist by tonight. speed comes from cutting ceremony, never the user's yes or the truth about what works. [cook](../cook/SKILL.md)'s cap and model table hold. this session is at ${CLAUDE_EFFORT} effort (you see the variable's name: `printenv CLAUDE_EFFORT`). low or medium: load `cook` as a skill, for its effort and those two only, and again on later turns by its own rule. high or above: read its file, and open it again after a compact.

typed with no task: the open `## cooking` entry is the task. keep its branch and its plan, redo nothing.

## 0. start in one message

no questions, no plan to approve. read the ask, say this, put the same block into `## cooking` under `lane: bbq`, start:

```
bbq: <the thing>, <time box>
demo path: <the 3 to 5 steps a person will click through>
stack: <what and why in five words>
faking: <what is stubbed>
assuming: <the calls made instead of asking>
link: <where a preview would go, or "local only">
```

- **time box.** `/bbq 2h <thing>` gives it, else pick one from the size of the ask (30 minutes, 2 hours, a day). an agent has no clock: run `date` now, write the start and end into `## cooking`, run `date` after every round. at the box, stop and report whatever stands.
- **the goal line.** `/goal <topic>: the demo path walks end to end, the smoke test is green, /preship block printed. stop there.` into `## cooking`, for the user to paste, and into the ending when the demo path does not walk yet. then keep going.
- **link.** a hackathon is judged from a link: name a deploy cli already logged in (the repo's host, else whichever answers), else `local only`. nothing is deployed before the user's yes.
- **stack.** the repo's own. an empty folder: what `~/.claude/RULES.local.md` names, else the most boring thing that renders the idea, fewest dependencies, one command to run.
- **one question, only when a wrong guess throws away the whole run** (which of two products, which data). anything else: decide, write it under assuming, go.
- a branch `feat/<topic>`. a repo with real work in the tree or another session's claim on it: your own worktree, said in one line, never a question. no repo at all (an empty folder): build in the plain folder, notes in `.claude/` with no ignore check, and the `/preship` chain opens with `git init -b main` and the notes paths written into `.git/info/exclude`.
- no `.claude/CLAUDE.md` in a repo: `/initiate` step 1 before the first note, nothing more of it.

## 1. the demo path first

one thin slice end to end before anything is wide or pretty: the first screen, one real action, the result showing. run it, then the next step.

- **fake the slow and the external behind one seam.** auth, payments, a third party api, a paid model call, a database that needs an account: one file per fake, a fixed response that looks real, `sample` in its first line (`design`'s marker). nothing fake hides inside a component.
- **real where the demo is judged.** the one thing the idea is about is never faked. a fake core is a slideshow.
- **data that looks real.** ten rows with believable names and numbers, a long one, an empty state. never lorem, never `test 1`.
- no abstractions, no config system, no options nobody asked for. the second copy of a thing is fine, the third gets a function.

## 2. split by surface, contract first

more than one surface (ui and api, two screens, a script and a page) and cook's cap allows it: parallel builders.

1. the main thread writes the contract first, one small file: the routes with their shapes, the shared types, the names. minutes, not a design.
2. every builder starts in the same message. each brief: the user's words, the contract file, the files it owns, its step of the demo path, the fakes it may use, its report file. the report back is under 150 words, what runs and what does not, with what does not run yet as its weakest point (cook's [report rule](../cook/SKILL.md#2-the-build-lane), tighter).
3. the main thread owns the shared files (the shell, the router, the stylesheet, the contract) and builds the seam and the fakes while the builders run.

one surface, or a cap of 1: the main thread builds.

## 3. build, run, look

every round ends with the thing run for real and looked at, never with "should work".

- start it bound per `playbook`, the port owner checked first.
- ui: a screenshot at a phone, a tablet and a desktop size, opened and looked at.
- `design` loads for anything a person sees, as "just go" all the way: no questions, no whiteboard, no options, no taste question. the repo's brand if it has one. none: read one real product in the category for structure (one that will not open: the next, three tries, then the category's usual structure), pick one look on white and black with standard controls, color only in small pieces that mean something, both under assuming, and write `brand.md` as a draft before any ui builder starts. its hard rules still hold.
- an error in the console or the server log is the next task, before any new feature.
- stuck on one thing for a tenth of the box: fake it, write it on the debt list, move on.
- at half the box: the demo path works end to end, or scope is cut now. say what was cut.

## 4. what is skipped, and what is not

| skipped | instead |
|---|---|
| the plan document and the user's read of it | the five lines in step 0 |
| the full size sweep | three sizes, looked at |
| the test suite for new code | one smoke test that walks the demo path, kept and rerun every round |
| lane by lane reviews | one cold review at the end |
| the long log entry | one line in the log, the debt list in the tbd |

never skipped: the real run, the user's words verbatim in every brief, secrets out of the code and the output, and every rule in RULES.md. a hackathon submit button is still theirs to press.

## 5. it reviews itself

when the demo path works, or at 80% of the box, without being asked: `/review` on a demo, with one question, "walk the demo path as a judge seeing it for the first time. what breaks, what looks unfinished, what would they ask that it cannot answer". it runs the thing, it does not read the diff.

fix what breaks the demo path in the time left, without asking. the rest goes on the debt list. no second review. then reset the demo (restart, reseed): the user opens a clean board, not the reviewer's test rows.

## 6. the ending

one message:

```
reviewed: demo path yes, <verdict>. diff no, bbq, now <fingerprint>
nobody read the code. say "review it first" for a cold read, a few minutes
runs at: <url or command>
works: <the demo path, step by step, each one run>
faked: <each fake, its file>
fixed: <what the walk found and you fixed>
assumed: <the calls made in step 0 and since>
debt: <the shortcuts, worst first>
not done: <what was cut and why>
```

the first two lines are [the `reviewed:` line](../preship/SKILL.md#the-reviewed-line). then a hand test of three to five steps, then the `/preship` block and stop. its chain is the two `git init` steps when there was no repo (then the one first commit is on main), the commit, a push only when they asked for one and [the gate](../preship/SKILL.md#the-gate) keeps it, and, when step 0 named a host, a preview deploy as the last step, never production. the user's one yes runs that chain and gives them the link. nothing runs before it.

the debt list goes in the tbd under `## debt from bbq` for `/cook`. when the thing has to survive (real users, money, data), say so in one line and hand it to `/cook`: the fakes become the task list.
