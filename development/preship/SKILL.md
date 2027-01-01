---
name: preship
description: Pre-flight before anything leaves the device, then stop. Invoke before any push, pr, pr comment, merge, release, publish, deploy, email or post, or on "ship it", "push it".
effort: medium
---

# preship

one block, opening with [the `reviewed:` line](#the-reviewed-line). then stop. nothing said before it is a yes to it, nor is a "go" to anything else. only after a yes to this block, in this session, on this device, run exactly that chain. loaded only for its effort: run nothing below until the work is done. `fast` and `budget` print less: open [their list](../cook/references/modes.md#the-short-block) first.

## the gate

a **step** is a push (a tag's too), pr, merge, release, publish or deploy, a hosted preview or a tunnel included. "ship it" is a push. a pr brings its push, a merge its pr, each printed, nothing more.

**asked for:** the user named the step for the work going out now, in this session or that work's log entry, and it has not run since. for other work, or not sure: not asked for. "push it", said to a block with no push in it, is that ask, not a yes.

**live** reaches real users: a push to a branch that deploys to them, a merge into one, a tag, a release, a publish, a deploy, not a preview. looked and cannot tell: it is live.

**question 1: was everything going out [read](#the-reviewed-line),** earlier commits too? yes: the chain is the commit, then only the steps asked for (nothing left to commit: those alone, or `nothing to commit`). a `redo`, whoever started the read: only the `reviewed:` line, the verdict, the approach it names, `say "commit it anyway" for the chain`. the user saw that and still says commit or push: the chain, `diff yes, redo` on the line and in section 6.

**question 2: if not, is a read owed?** on every lane, in every mode, the first line that fits decides:

1. a live step is asked for, or "review it first" was said about this work (not sure: it was) and no read ran since: **owed.** "skip the read" lifts only the second, "i read it myself" neither: the user can push by hand.
2. all else going out is read, and this is `/bbq` work: **not owed.**
3. all else going out is read, this is not risky, and it is a quick edit (never a follow up on an unpushed build) or a branch no agent built on: **not owed.** what an agent wrote, or may have, is sized by cook's table.
4. anything unread is a build from this ask in [a mode](../cook/references/modes.md) other than `fast` or `budget`, or in any mode [risky](../cook/SKILL.md#3-it-reviews-itself), `/deep` work or two or more pieces from one ask: **owed.**
5. the message that asks for the step names [`fast` or `budget`](../cook/SKILL.md#the-mode), or the log says `diff no, fast` or `diff no, budget` for all unread work: **not owed.**
6. anything else: **owed once a step is asked for,** until then the commit alone.

then:

- **not owed:** the chain of question 1, and the block opens with `diff no`.
- **owed:** the cold read runs before this block prints. start one subagent per `/review` on all of it (one is at it: wait), no timer. a fault a user would meet is fixed, the rest fixed or argued in section 6. before writing a fix load `cook` for its effort (`fast`, `budget`: stay at medium), `preship` again after. nothing is fixed after a yes.
- **owed, no agent can read** (the cap is 0, or two in a row read nothing: hung, no verdict or no `read:` line. one read nothing: start one more. one stopped to fix the code: not counted): as not owed, cut before its first live step (the user asked for this read, for sure: before any step).

under the chain, the first that fits (no remote: none):

- a step was cut, or a push would be: `no push: <it can reach real users, or you asked for a read>, and no agent can read the code here first (<why>). say "push it" once one can, or push it yourself`. another step the same, by its name.
- the chain has a step other than a preview or a tunnel: none.
- a push would owe a read an agent can do: `say "push it": a fresh agent reads the whole diff, a few minutes, then i print this again with the push in it, or tell you why the approach is wrong`
- else: `say "push it": i print this again with the push in it` (no agent could read: `in it, still unread`)

**a pr comment, email, message, post or [hosted board](../design/references/whiteboard.md#2-the-board)** needs no read: its whole text and who gets it in the block, alone in its chain (an extra step aside). one that hands over the work is a release.

## the `reviewed:` line

`/bbq` says `demo path` for `plan`:

```
reviewed: plan <yes, verdict | no>. diff <yes, verdict, <from>..<read>, N fixes after it, M of them my own finds, not read again | no, <why>>, now <fingerprint>
```

`<why>`: fast, budget, bbq, quick edit, no agent built it, which part is unread, or why no agent could. no fixes, or M at 0: leave that count out. under every `diff no`: `nobody read <the code, or which part>. say "review it first" for a cold read, a few minutes` (no agent can: `no agent can here (<why>)` for the offer).

a **fingerprint** is the exact state of the files, new ones too, committed or not (no repo yet: none). this prints it, stages nothing:

```
(d=$(git rev-parse --absolute-git-dir); export GIT_INDEX_FILE="$d/fp"; cp "$d/index" "$d/fp"; git add -A && git write-tree | cut -c1-12; rm -f "$d/fp")
```

- **`<from>`:** where the work starts, per `/review`.
- **`<read>`:** the fingerprint as the read starts. the reader opens `git diff <from> <read>`.
- **a fix:** your or a builder's edit, its test included, for a finding: the reader's, or a fault your own checks showed before the first block after the read. fixes are counted, never read again, `git diff --stat <read> <now>` under the line. as the last fix ends, take `now` and log it. no fix: the user's edit, a new ask, a new file that is not a test, or, unless the reader named it, a part of the ask, a new route or behavior.
- **`now`:** a new fingerprint for every block. nothing here to push (a merge, a release or deploy of a remote branch): the host's commit, fetched, `git rev-parse <sha>^{tree} | cut -c1-12`. `<sha>` is the full one from `gh pr view <n> --json headRefOid` or `git ls-remote`, and the command names it.

**read** needs two things in the log: a fresh agent's own `read:` line for a diff with everything going out in it, and the `now` taken as its fixes ended (no fix: its `<read>`), only fixes since `<read>`. this block's `now` against that one:

- the same: read.
- different only in uncommitted files of other work (not sure: this work), none this work touched: read. the block names each file left behind.
- different in anything else: unread. only a part: `diff no`, and which.

## 1. the text

the commit message, pr description or pr comment as it would be posted, per `write` and [the commit list](../playbook/references/deploy.md#commit-messages).

## 2. everything that was done

- `git status --short` and `git diff --stat`, every file by name.
- `git log origin/<branch>..HEAD --oneline`. no upstream: say so, list all local commits.
- no repo yet: list the folder's files, for section 8 too.

## 3. what was tested, with the real output

cook's full tier: run every script `package.json` or its equivalent has for test, typecheck, lint, build. open each first, `pre` and `post` hooks too: a part that deploys, publishes, pushes or migrates past this machine is never run here, section 5 names it. ran on this fingerprint already: paste that. on an earlier one of this run: run again what the edits since can break, paste both, name each fingerprint.

- the output pasted in a code block, never retyped: each command, its exit code, the runner's summary lines, every failing line, every warning in a file you touched, the count of the rest. a missing script: say which.
- a suite that skips itself without a local service: run it the way `.claude/CLAUDE.md` or the log says it ran last. still skipped: how many and why. a skip is not a pass.
- the host runs tests inside its build: run that part here too, dummy env, [how](../playbook/references/deploy.md#the-hosts-build).

## 4. hand tests

numbered: a real user's path through what changed, plus the edge case most likely to bite.

## 5. what was not verified

anything read but not run, inferred but not measured, or untestable from here.

## 6. what is still open for the user

every question parked under `## the user, now` with the default used, and every finding of a read not fixed, with file, line and why, also when an earlier message had it. else "nothing open".

## 7. where this goes

- the target branch, what deploys from it, the live url if a push to it is a deploy: "a push to this branch is live", in those words. cannot tell: say so.
- whether ci runs on a push or only on a pr, its jobs, what main needs before a deploy.

## 8. safety checks

say what each does.

- `git ls-files | grep -iE 'env|key|secret|pem'`: nothing from that list is staged. secrets per `playbook`'s hard rule 4.
- notes, research, trackers, `.env` and anything personal never go out. the rest of [the strip list](../playbook/references/deploy.md#the-strip-list) applies to a client or a public repo. `AGENTS.md` and `CLAUDE.md` go only if the repo already commits them.
- name what was stripped or kept out, by path, or "nothing stripped".
- the notes files are ignored (`git check-ignore .claude/tbd.md`), else flag it first.
- `git config user.name` and `user.email` are the user's own for this remote, else say so now.
- a `never send` list in `~/.claude/RULES.local.md` or the repo's `.claude/CLAUDE.md` is grepped against the text, the diff, new files and commit messages. a hit stops the block until the user says what to do.

## 9. the chain, then stop

numbered, one action a line:

```
on your yes:
1. commit the 3 files above with this message
```

- a step appears only when [asked for](#the-gate): `2. push feat/export-csv`, `3. open the pr, base main`, `4. merge (squash) when every check is green`, by the repo's method (its `.claude/CLAUDE.md`, else the host's settings). anything else: the exact command. under the chain, the gate's line.
- a push and no merge in the chain: the block ends with `merge after <jobs> are green`, with a tier skipped in section 3: `merge after e2e is green: skipped here, no local db`. unread, it adds `and after a read: nobody has read <this code, or which part>`.
- a deploy: only the way the repo's `.claude/CLAUDE.md` says. a hosted preview, asked for or `/bbq`'s: last, never production, on a host cli already logged in.

## 10. on the user's yes, run the chain

in order, a step only if the printed chain has it. a yes that changes the block (the text, a file, a read, a step) is not a yes to it: change it, print it again, wait. "finish it" or a goodbye with no yes in it, said to a block none of whose steps has run, is not a yes either: do what is left that needs none, and say the block still waits. the first failure, or anything not in the chain (a hook asking for input, a rebase, a review requested): stop, report it, wait for a new yes.

1. `git branch --show-current`. on main or the prod branch: stop and ask, unless the printed chain names it, the repo's `.claude/CLAUDE.md` records that exception, or the chain ran `git init` itself. take the block's fingerprint again: another one now, stop and print again.
2. stage only the files listed in section 2, `git add <each path>`, never `-A` or `.`. `git status --short` shows nothing staged that section 8 keeps out.
3. commit the approved text, byte for byte: `git commit -F <file>`. no `--author` override, no `Co-Authored-By` trailer. a commit hook that rewrites or rejects it: stop and show the output.
4. a push, if printed: the feature branch, `git push -u origin <branch>`. no remote: say so and stop. never `--force`: a push that needs it is the user's to run by hand. rejected for the email: stop, offer the noreply one per `/initiate` step 5.
5. paste any push output, `git log -1 --format='%h %an <%ae> %s'` and `git status -sb`.
6. a pr, if printed: `gh pr create --title <approved> --body-file <approved>`, base main. paste the url.
7. pushed, a pr up (`gh pr view --json number`), no merge in the chain: paste `gh pr checks <n>`, end on section 9's merge line, the jobs from the ci config while none are registered.
8. a merge, if printed: `gh pr checks <n> --watch`, then, every check green, `gh pr merge <n> --match-head-commit <sha>` with the printed method, `<sha>` in full: the block's, or the commit this chain pushed. any red, a check that never ends, a conflict, a required review: stop and report. never `--auto`, `--admin` or a forced merge. paste `gh pr view <n> --json state,mergedAt`.
9. anything else, if printed: the printed command. paste its output.
10. the log entry: the full sha, pushed, the pr url, merged or not, the `reviewed:` line, what is open. the tbd updated.

after a deploy the user ran or approved: [verify the deploy](../playbook/references/deploy.md#verify-the-deploy).
