---
name: ship-ticket
description: "Ship one ticket end to end, from any tracker (Jira, Linear, GitHub Issues, GitLab, a ticket file or another): check its claim, build the whole fix on every platform it touches, then one /code-review with its fixes in one batch, the full tests once on the latest base branch, one hand test, and a pull request to the project's base branch. Use for /ship-ticket, a named ticket, or the next one. Merges as the project's setting says: by itself for one person, after a teammate's approval in a team. Not for releases or designs (use ship-design)."
argument-hint: "<TICKET-KEY> | next [--plan] [--go] [--resume]"
---

# Ship a ticket

One ticket goes in; one proven pull request per repository it changes comes out, each able to stand alone. Everything found on the way is fixed inside this ticket. Running this skill is the go to branch, commit, push and open pull requests for this ticket, never to force-push or touch another session's files, and to merge only as `<MERGE>` says.

## Where things live

The skill comes with the kit, in `${CLAUDE_SKILL_DIR}` (this file, `references/templates.md`, `references/trackers.md`, `scripts/`), and serves every project. Each project keeps its own folder, `.claude/ship-ticket/`:

- `profile.md`: the values below.
- `traps.md`, `self-check.md`, `timings.md`: that project's lessons and timings.
- `runs/<TICKET-KEY>/`: the log, output and screenshots of one ticket (keep `runs/` out of git).

On the first run in a project, create the folder: propose every profile value from the repository (the remote's default branch, the build and test commands in the README or the Makefile, the tracker named in the commit history), ask the owner to confirm them in one message, and copy `references/traps.md` and `references/self-check.md` there as starting points. A project that needs more than the profile can say (its own gates, devices, release rules) writes those in its CLAUDE.md, which outranks this skill.

## The project profile (`.claude/ship-ticket/profile.md`)

- `<TRACKER>`: the tracker and how this session reaches it (an MCP server, a command-line tool, or a ticket file in the repository), with the assignee, the state names, the label for "needs a decision" and how "next" is ordered. `references/trackers.md` gives the usual way for each tracker; read only the section for this one.
- `<TICKET-KEY>`: the key format, such as `ABC-123`.
- `<BASE-BRANCH>`: the branch pull requests target.
- `<PLATFORMS>`: the apps that ship together, and their repositories.
- `<BUILD-COMMAND>`: the debug build per platform.
- `<TEST-COMMAND>`: module tests, full suite, lint and guard scripts, per platform.
- `<EVIDENCE-FOLDER>`: the untracked folder per ticket for log, output and screenshots; `.claude/ship-ticket/runs/<TICKET-KEY>/` unless the project names another.
- `<DOORS>`: how a debug build opens one screen directly with its data (a link such as `myapp://door/<screen>`, or a launch argument), or "none yet". With doors a hand test starts each case on its screen instead of tapping there.
- `<LANGUAGES>`: the languages the product ships in.
- `<USAGE-DATA>`: where usage is counted (analytics, crashes, support).
- `<MERGE>`: who merges. It is kept in `.claude/kit.json` and committed, so it holds for everyone in the repository and the kit's guards hold it too: `{"merge": "auto"}`, by itself when every check passed; `{"merge": "owner"}`, on the owner's word; `{"merge": "review"}`, after a teammate approved the pull request (`"approvals": 2` asks for two, `"reviewers": ["name"]` says whom to ask). A project with its own merge gate names that command here, and it is used for the merge in all three. On the first run propose "auto" when one person commits to the repository, and "review" when several people did in the last 90 days (`git shortlog -sne --since=90.days`, bots left out) or the base branch asks for reviews on GitHub. A project whose profile has only the older line in this place keeps what it says.
- `<REVIEW-BOT>`: "none" (the default), or the automated pull-request reviewer and that one round of it is wanted.
- `<SIZE-MODELS>`: the model at home on sizes s, m and l.

## The flow

Check the ticket, build all of it, then run each check once, in this order:

1. Verdict from reading the code (phase 3). No test runs before phase 7. A change a person can see starts from its design; with no design, that is made first and the owner approves it.
2. Build the whole change on every platform, tests written with the code, nothing run (phase 5). The hand-test case list is written here too.
3. One `/code-review` at `high` of the whole diff, then all its fixes in one batch (phase 6).
4. The latest `<BASE-BRANCH>` merged in, then the full tests once: new, module and full suites, static checks (phase 7).
5. One hand test: one `kit:tester` per platform, all at the same time (phase 8).
6. The pull request, ready and with a clear body, and the merge as `<MERGE>` says (phase 9). Every run happens on this machine; nothing waits on a CI service.

**Use the waits.** Each check runs once, on the same code; nothing sits idle:

- When one platform's code is complete, compile it in the background while you write the next.
- While the review reads, build the test targets in the background, and fix nothing in a tree that is building.
- While the full tests run, install the builds, get the devices ready and write the pull request's body, so the testers start the moment the tests are green.

**Checking a fix.** A fix gets the one check that proves it, by its risk:

| The fix | Its check |
|---|---|
| The review's findings (step 3) | All fixed first, with their tests. Then one quick `/code-review high` of the whole batch and the code it touches. Only words, colors or spacing: no review, scripts check it. Minor findings never start another round. A second quick review runs only when the fixes touched money, sync, saved data or security |
| A red test (step 4) | All reds fixed in one go; only what failed runs again |
| A hand-test failure (step 5) | Its own tests, and its scenario once on the device, with the other failed ones, at the end |

Every review fix needs a hand-test case that reaches it; for a fix no person can reach, write in the case list which tests cover it. Log each re-check: the fix, the check chosen, the result. The full tests run a second time only when other work reached `<BASE-BRANCH>` before the merge.

**Re-checks without repeats.** A scenario that passed on code that did not change is never run again:

- Finish, then fix. A tester finishes its whole list; the failures of every platform are fixed in one pass, built once, and installed once over the installed app, so sign-in and data stay.
- A logic mistake seen on a device first gets a unit test that reproduces it; the device then confirms it once.
- The re-check run holds the failed cases and the cases whose "Touches" column names something the fix changed. Nothing else.
- Send it to the same tester (`SendMessage`) while it is fresh; a new tester gets the earlier result table.
- A second re-check round on a platform gets a line in the log saying what the first missed.

## Rules

1. After a compaction only the start of this file is still in context, so read it again from the phase you are on.
2. Keep a log at `<EVIDENCE-FOLDER>/log.md` (layout in `references/templates.md`). After each phase, tick it with the time, add one line of evidence and rewrite "Next step". On resume, read "Next step" and the phase list, not the whole log. Keep it short: long output goes to files beside it. When the session's first lines say that the conversation is long, finish this ticket and then hand over (`kit:handoff`).
3. Claim only what you ran in this session and read the result of; otherwise write "not run" and why. The hand test is the exception: it always runs.
4. Work inline by default. The hand test goes to `kit:tester` agents, one per platform, all at the same time. A ticket that changes two platforms may give the second one to one `kit:builder` (phase 5). For a ticket with three or more separable parts, propose a `/graph` run to the owner.
5. No new tickets. A bug, a red test, dead code or a stale comment met on the way is fixed in this ticket and listed in the pull request. A product question goes to the owner.
6. The built-in advisor is never consulted. Before a ticket that is a big module (several screens, or one change across repositories), a fresh `kit:reviewer` on the strongest model reads only the plan and the list of designs once and answers in ten lines; log what it found. A lead below the ticket's size reads the plan and the risky parts of the diff once more before the review.
7. Comment on the ticket at start, verdict and plan, pull request opened, and stop.
8. When a stop condition fires (the list follows these rules), stop and report.
9. Add what a run teaches to the project's `traps.md`, one heading per lesson, in the same session. A class of mistake that a review or a hand test caught, and a check while writing would have caught, gets one line in the project's `self-check.md`. A script a later ticket would use again goes into `scripts/`, because the evidence folder is deleted at clean-up.
10. Spend few steps. Send independent reads and searches together in one step: every step re-reads the whole conversation.
11. Never wait for a person while other work remains. Write the question in the log, carry on with every part that does not depend on the answer, and ask once, at the end of the phase: every open question in one message, each with the answer you recommend, checked against how the leading competitors handle the same choice (with sources; see the Recommendations rule in `~/.claude/CLAUDE.md`). This never passes a stop condition, a plan-mode go or a copy approval. Find what needs a person before it blocks an agent: a locked device, a store account, a quota. A question whose answer changes what a person sees is asked at the plan, with your recommended answer built; answers that arrive after the pull request are built together, in one follow-up round with one device re-check.
12. Measure the run. At the end run `scripts/ship-metrics.py <TICKET-KEY>` (its first lines say how) and put its first three lines under "Timing" in the log and in the project's `timings.md`. Every agent brief names the ticket key in its first lines, so the script counts the run for the ticket.

## Stop conditions

Stop, log the reason, comment on the ticket and tell the user when:

- a phase 1 gate fails, the verdict ends the run, or plan mode has no go;
- the fix needs a product decision, unapproved copy or a missing design;
- it would take something from a paying user, change behaviour beyond the ticket, or alter a stored shape outside the plan;
- phase 7 is still red after two rounds of fixes, or the hand test fails with no clear fix;
- a command is destructive or touches `<BASE-BRANCH>`, a release branch or another session's files;
- the scope is unclear.

## 1. Ticket and gates

Do: take the given key, or with `next` the first open ticket in the board's own order. Read it with its labels, links and comments; comments win. Stop on a decision-needed label, an open blocker, someone else's work, or an epic. Size it, set its mode, create the log, move it to the profile's in-progress state, assign it and post "Work started", each the way `<TRACKER>` says.
Proof: key, size and mode.
Why: a blocked, undecided or taken ticket wastes a run.

## 2. Context

Do: fetch `<BASE-BRANCH>` and read there `CLAUDE.md` and the matching rules files, the code you will change with its callers and tests, the same behaviour on the other platforms in `<PLATFORMS>`, and the headings of the project's `traps.md`, then the notes for this area.
Proof: the files read.
Why: the rules outrank the ticket, and the platform that already behaves correctly is the contract.

## 3. Verdict, before any change

Check the ticket's claim first. Answer these in the log, for every platform:

1. Can a real person reach it? Trace the steps from launch to the broken line and what guards them; "on a new device" has to match how a new device starts.
2. Does something already prevent it? List every caller and every writer of the data first.
3. Does the ask fit the product's rules, the other platforms and itself?
4. How many users does it touch? Count the path's events in `<USAGE-DATA>` only when the verdict or the priority depends on it, never personal data. Otherwise estimate from how often the path runs, and say so.

Reject only with proof: an unreachable path, a test or code that disproves the claim, or a broken rule. Never ship a ticket only because it exists.

| Verdict | Then |
|---|---|
| Confirmed | Continue |
| Code moved | Note where, continue |
| Partly true or rarer | Comment, correct text and priority, continue with what holds |
| Already fixed | Comment, In Review for the owner, stop |
| Rejected | Comment the traced path, Rejected, stop |
| Needs a decision | Comment the options, label decision-needed, To Do, stop |

Proof: the traced path with `file:line`. A bug's test is written in phase 5 and must assert the behaviour the ticket describes, so that it would fail on today's code.
Why: tickets written from reading code are often wrong, and fixing a bug nobody hits still costs a review and a risk.

## 4. Plan

Do: write the commits in order, the tests, each platform's change, the shared values touched (copy, stored fields, analytics names, ids, numbers), each acceptance criterion with its test and hand-test scenario, and what is out of scope. In plan mode, post the plan and stop; on "go" or `--go`, build exactly that. A ticket with several independent parts: ask the owner whether it ships as one pull request or one part per run. Cut `<TICKET-KEY>-<slug>` from the remote `<BASE-BRANCH>` with no upstream in each repository the plan touches, in a worktree if another session owns the checkout.
Proof: the plan, the branches, and in plan mode the go.
Why: the review and the owner hold the diff against the plan, and a rejected ticket leaves no branch.

## 5. Implement, all of it

Do: build the whole change on every platform the ticket touches, inside the rules files, before running anything. Write each test with the code it covers: the bug's test first. Run no tests while implementing; build only when you cannot continue without knowing the code compiles. One build costs no time: when one platform's code is complete, compile it in the background while you write the next. A second platform that is more than a small copy can go to one `kit:builder`: build the platform that holds the contract yourself and commit it, hand the other one over with a written contract (your commits to read first, the shared values, a closed file list in the other repository), then read its whole diff, compile it and commit it yourself. A new screen gets its door in the debug build (`<DOORS>`), so a test reaches it in one step. Before phase 6, write the hand-test case list (`references/templates.md`) and read the project's `self-check.md` against your own diff. Fix what you meet in its own commit (rule 5). Commit small, one concern each, with the key, staging files by name.
Proof: the commits.
Why: test runs after every step are where long tickets lose their days.

## 6. Review, and its fixes in one batch

Do: run `/code-review` at `high` once on the whole diff, each repository, and nothing else: no wrapper, no second pass. One pass checks bugs, business logic, the product's key paths, the project's rules and architecture, maintainability and scale, and reports each finding once. Fix every real finding in one batch, with its tests, or take it to the owner. Check the batch once, by the table in "The flow". The diff is not reviewed again.
Proof: the findings, the fixes and their check.
Why: one fresh-context review finds what the author missed; a second one on the same code finds the same things again, and a review after every fix costs more than the fixes.

## 7. The full tests, once

Do: commit, merge the latest `<BASE-BRANCH>` in, then run once on each platform touched: the full suite with the new tests, and static checks (`<TEST-COMMAND>`), output to files, through the machine's shared queue when it has one (`~/.claude/bin/heavy`). The run includes every check a CI service would have run (linters, formatters, guard scripts): otherwise their findings wait for the next ticket. Show that a failure you did not cause is old (the same test on `<BASE-BRANCH>`), then fix it in this ticket when it is within reach. Fix all failures in one go and run only what failed again. While the tests run, get the devices ready.
Proof: each command and its counts.
Why: a count you read is evidence; "tests pass" from memory is not. Testing the merged code once replaces testing the branch and then the merge.

## 8. Hand test, once

Do: the case list was written in phase 5; add the cases of the review's fixes. A fix made here runs its own tests only. It holds each acceptance criterion, the broken state, the fix and the recovery, and the real save path, grouped by the state they start from, with the label to tap and the text that proves each step. Get the devices ready yourself before any tester starts: a `<BUILD-COMMAND>` build installed per platform touched, the app launched once, and `scripts/device.py <target> ready` printing ok. Check the case list against the app before any tester starts: the first label of every case is on a screen, or in the view code for a screen further in. Anything only a person can do (a locked device, an account) is asked now, in one message. Then give the cases to `kit:tester` agents, one per platform, started in the same step, each with its own devices, evidence folder and brief, a 40-minute budget, and `scripts/device.py` as the way to drive the device. The tester plays the whole list with `device.py <target> play`, then looks at the failures and the pictures; only a case that no script can judge is driven by hand. No build runs while they test; a case that measures launch or timing runs alone, after the others; a case that needs two devices goes to one tester after the others have finished. Use the simulators and emulators that exist; create one only when none can run a scenario, and record it in the log so the clean-up removes it. A device belongs to one session at a time: `device.py` keeps it (exit code 4 when another session has it), so take a free one or test the other platform first. Shut down what this run started when its tests end: each running device takes 5 to 7 GB of memory from every build. Each scenario runs once. The base language and another from `<LANGUAGES>` (right-to-left if any), light and dark, on the screens whose layout changed; a logic scenario runs once. Build hard states (seed data, edit storage, a debug-only switch, airplane mode) rather than skip them; ask the owner for what only the owner holds. A failed scenario is fixed, then run again by "Re-checks without repeats".
Proof: a result and screenshots per scenario in `<EVIDENCE-FOLDER>`.
Why: unit tests prove the unit; only the real flow shows what a person gets.

## 9. Pull request, merge and tracker

Do: when "Ready to open" holds, open it without asking again: a clean tree, only this ticket's commits, the body from the template (what and why, the hand test, the open gaps, the local runs), linked to its sibling pull requests. Never start, re-enable or wait for a CI workflow: the body says the local runs are the evidence. When `<REVIEW-BOT>` is set, one round of it: fix what is real with its tests, answer and resolve each thread, and go on; a bot with no quota is skipped without asking. Then `<MERGE>` decides:

- **auto:** merge (with the gate command, when the project has one), move the ticket to Done and comment "Merged".
- **owner:** post "Pull request opened", move the ticket to In Review and stop there.
- **review:** ask the people in `reviewers` (`gh pr edit <number> --add-reviewer <names>`; with none named, GitHub asks the code owners by itself), post "Pull request opened", move the ticket to In Review and stop there. Never approve, never switch on an automatic merge, never push to `<BASE-BRANCH>`. When the owner comes back to the ticket (`--resume`), read the reviews. Each comment gets its fix with its tests, or an answer that says why not, in one batch; push it, answer each thread, let the person who opened a thread close it, and ask for the review again. When the approvals are there on the latest code and nobody asks for changes, merge as in "auto". Code pushed after an approval needs a new one, so bring in the latest base branch before asking.

 Comment on any existing ticket this pull request also resolves, and tell the user what changed and what was and was not verified. Record the run's timing (rule 12).
Proof: the links, the comment and the new state.
Why: the owner reads the pull request and the ticket first, so both tell the truth about every check.

## Sizes and modes

**A small ticket runs light.** When the cause is proven and the fix is small, `~/.claude/bin/dev size` says "quick" or "careful" and prints the steps; they take the place of the plan, the long log, the agents and the full case list above. The gates of phase 1, the verdict, the test, the review, the tests, the hand test of what changed, the pull request and the tracker stay; the log is one line for each. Several small tickets that are ready together share one branch and one pull request. Ask it again before the pull request: a change that grew takes the full flow.

Size s names the exact lines in three files or fewer; m is an ordinary bug across four to ten files; l is sync, concurrency, money or a guessed cause. When two fit, take the bigger: a wrong pull request costs more than a strong model. The size says how hard the ticket is, not who may start: any model continues, and a lead below the size in `<SIZE-MODELS>` reads the risky parts of the diff once more when the build is complete. Prefer the strongest model as lead for size l when it is available: a mistake it would not have made costs a hand-test round to find. Raise the size when phase 3 finds more. The mode is plan with `--plan` or for a stored shape, payments, deleted data, new copy, or refactor or security work; owner when only the owner can act, which is not shipped; otherwise auto. Start each ticket in a fresh session, or clear the conversation between tickets. Check `/context` before a long batch: what a session starts with is carried on every step, and it differs between the terminal and an editor panel.

In a `next` batch, a ticket that waits for the owner does not hold the batch. When every part that does not depend on the answer is done, everything is committed on the ticket branch and the tree is clean, comment "Paused" with the open questions and take the next ticket. A plan-mode ticket waiting for its go counts the same. At most two tickets may wait this way; a ticket named by its key never moves on by itself.

## What done means

Ready to open: phases 1 to 8 passed in order on the pushed code, with evidence; each acceptance criterion has a test and a scenario, or the owner's written decision; the platforms agree, or the body says why one needs nothing; the diff holds this ticket's change and the fixes found on the way, nothing else; new strings exist in all `<LANGUAGES>`; the body claims nothing unseen.

Done: every review thread is answered and resolved; the merged code is the code that passed the full tests (fetched again right before the merge; if `<BASE-BRANCH>` moved, merged in and run again); the merge is pinned to the tested commit; and the merge closed the ticket. When `<MERGE>` is "owner", the owner's word to merge is the word to close; when it is "review", the teammate's approval is.

Clean-up, right after the merge and not before (the review and the fixes use these), once any script worth keeping has moved from the evidence folder into `scripts/`: remove the ticket's worktrees and their build folders, the merged branch (local and remote), the devices the log says it created (never a shared one), and its evidence folder with its screenshots, recordings and builds. Keep the log. A run ends Done, or In Review when the merge waits for the owner or a teammate, never in between.
