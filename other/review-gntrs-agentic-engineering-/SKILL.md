---
name: review
description: Fresh eyes, a cold subagent predicts the user's "no" on a plan, diff or demo. Invoke on /review, "is this the best outcome", "second pair of eyes", "review the plan".
---

# review

the reviewer did not watch the work happen, which is the point: it gets the artifact and the bar, never the story. its one job: predict what the user will say no to, before they see it.

## what goes to the reviewer

one subagent, read only, on cook's table: the lane review row for a plan or one lane, the final review row for the whole or a demo. its prompt holds only:

1. **the target.** a plan: its path (on the build lane, the `plan:` block in `## cooking` and nothing else of that entry). one lane: its diff and its brief. the whole: the pr number, or the branch name and `git diff <from> <fingerprint>`, one diff with every commit going out, the uncommitted changes and the new files in it. most work is not committed yet when it is read, so a range that ends at `HEAD` misses it. `<fingerprint>`: [the command](../preship/SKILL.md#the-reviewed-line), run as the read starts. `<from>`: `git fetch`, then `git merge-base origin/<default> HEAD`, the repo's default branch (no remote: the local one). a push to another branch that deploys: that branch for `<default>`, the branch it lands on, once the remote has it. a pr already up with nothing here to push: its head on the host for `HEAD` and for `<fingerprint>`, fetched, its base for `<default>`. a release or a deploy: the last tag, or the commit that is live. empty while work goes out: the wrong range, never a read. a demo (from `/bbq`): the running url and the demo path, walked, not read. the caller's app runs from this folder, or will during the read: its url, and `no build here, no suite that shares its port or data: list them under not checked`.
2. **the user's words, verbatim**, from the `## cooking` entry or the plan's first section, plus any reaction to an earlier round. never a summary.
3. **where to read the bar:**
   - `~/.claude/RULES.md`
   - `design` for anything visual, `write` for anything a person reads
   - `playbook` for how the user works
   - the repo's `.claude/CLAUDE.md`
   - the taste file and, with the brain, the repo hub ([where](../playbook/references/notes.md#where))
4. **the question:** predict the user's no. is this the best outcome for what they asked, or just a working one.

nothing else: no transcript, no "here is what we tried", no defence of choices. if the reviewer needs the why, the code or the plan should already say it.

## what the reviewer is told to do

- run it, do not just read it: tests, the build, each unless your prompt says not here, the app if it can start (its own port and data, or the caller's running one when the folder takes only one), by RULES.md's line on test runs: nothing real gets mail, a charge, a deploy or a write. say which. a plan is read against the code, never prototyped: no browser, no sweep, no copy of the app.
- check the ask against the result line by line. missing, extra, or misread.
- hunt the edge case most likely to bite: empty, twice, offline, phone width, the slow path, a save that worked and a reload that failed. and for whom: another user, another company, logged out.
- check taste: does it look and read like what the user ships, or like a generic ai page. what can still go.
- check every rule in RULES.md against the result. the hand tests, the notes and the sweep run beside this read or after it inside a cook run: missing is not a finding.
- a plan: also whether the exit predicate would catch the failure, and whether the riskiest phase runs first.
- return, with every finding in it, no word cap. anything your own run showed wrong (a 5xx, a stack trace, a wrong answer) is a finding, however small. on main too: say so, never leave it out:

```
read: <from>..<fingerprint>, <n> files, <n> lines
verdict: ship | fix these | redo
the user's likely no: one line, in their register
why: one or two lines
fix:
1. file:line, what is wrong, what right looks like
2. ...
not checked: what it could not run and why
```

the `read:` line is counted by the reviewer from what it opened, never copied from its prompt (a plan: the path, a demo: the url). no `read:` line: not a read. the caller puts it in the log, under the `reviewed:` line.

`redo` means the approach is wrong, not the code. it says what approach instead.

## then

the reviewer changes nothing: no edits, no commits.

- **inside a cook or bbq run:** the caller does not stop on the verdict. each finding goes to the builder that owns those files, unasked: a fault a user would meet is fixed (`/bbq`: what breaks the demo path), the rest fixed or argued. and the verdict goes into [the `reviewed:` line](../preship/SKILL.md#the-reviewed-line). a `redo` on the whole diff is the exception, during the work too: `/preship` shows it and stops, with no chain until the user, having seen it, still asks.
- **called by the user alone:** show the verdict as returned, one line on top only if you disagree, and why. start no fix: the user picks the items, then it goes through `/cook`.
