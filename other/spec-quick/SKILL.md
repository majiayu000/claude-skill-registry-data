---
name: spec-quick
description: >
  Quick lane for small, low-risk changes (a one-line bug fix, a copy change or a config change).
  It checks that the change fits the lane, writes a short spec (1-3 criteria, files and a test),
  writes a failing test first, makes the fix, then runs spec-verify, spec-review and
  spec-checkpoint, stopping at any failure. Anything bigger or riskier moves to the full pipeline.
  Use when the user says "quick fix", "small change", "just fix this typo", "quick lane",
  "/spec-quick", or when spec-investigate or spec-create suggests it. Does not push (offers
  spec-ship).
license: MIT
---

# Quick lane

The quick lane is for a change so small and so safe that the full pipeline would cost more than the change itself. It keeps the same safety net: a written spec, a test that fails first, then verify, review and a checkpoint commit. It only skips the investigation and the task files.

`quick: check lane → short spec → approve → test first → fix → verify → review → checkpoint → (ship)`

## Project config (read first)

Load `.spec-driven.yml`: walk up from the current directory to the home folder, and the first one
found wins (a `multi-repo` config only applies inside the repos it lists). If none is found, check
`~/.spec-driven/workspaces.json`, which maps each multi-repo config to its repo paths. Use the
config whose repos contain the current directory. Its values beat anything you would detect or
assume. If `{specs_dir}/team.yml` exists, it holds the team's shared rules: read it first, and let
`.spec-driven.yml` override it. This skill uses `layout`, `repos`, `specs_dir`, the test, lint and typecheck commands, and `risk.enabled`.

**No config?** Carry on: a quick fix shouldn't need setup first. Use the git top of the current folder as the
repo and `specs/` as the specs folder, find the test, lint and typecheck commands from the repo's own scripts,
Makefile or CI config, and say what you assumed (repo, specs folder, test, lint and typecheck commands) in the same message as the lane check, before it. Suggest running spec-setup afterwards.

## Step 1: Check the lane

Read only what is needed to judge the change: the request, and the files it points to (grep for the symbol or text). Open the files you need to count accurately: do not guess from file names. Then show this:

```
Quick lane check:
- Files to change: <n> (limit 3, tests not counted): <paths>
- Data (schema, migration, stored format): no
- Trust boundary (auth, permissions, secrets, payments, personal data): no
- Public contract (API, event, interface others use): no
- GitRisk high/critical files: none     <- leave this line out when GitRisk is off or there is no config
<last line, see below>
```

The last line depends on the result. If it fits, end with `Fits the quick lane. Continue?`. If it does not fit (any "yes" or over the limit), show the list, then end with `Doesn't fit: <reason>. This needs the full pipeline: run spec-investigate (or spec-create).` and do not ask "Continue?". Then stop, unless the person says to go quick anyway. In that case log `forced quick lane: <reason>` and continue. If the spec folder already exists when you stop here, set Resume here as in Step 5. If a fact is unclear, ask one question.

## Step 2: Write the short spec

Make the slug from the change in kebab-case, or use the ticket key (`stp-123-fix-rounding`). Create `{specs_dir}/{slug}/` with README.md, requirements.md and log.md from `references/quick-spec-template.md`. Do not create a `tasks/` folder. Show requirements.md and ask "Build it?". Write no code or tests, and run nothing, before the yes. If the folder already exists, ask.

## Step 3: Test first

Write or change the test named under **Test**, run the test command, and confirm that it fails for the reason given in the spec (not a syntax or import error). Log the failing line. If there is no test command, say so, log `no test command: verify checks the criteria`, and go on. You may change an existing test that pins the old, wrong behaviour: log which test changed and why. If the test passes before the fix, the spec is wrong: stop and ask. On this stop, set Resume here to `Stage: stopped, <reason>` and `Next: <how to resume>`, keeping the `- **Lane:** quick` line.

## Step 4: Fix

Make the smallest change that makes the test pass, only in the files listed under **Files** (plus tests). Run the test again and log the passing line. Run lint and typecheck if the project has them.

## Step 5: Escalate when it grows

Stop at once if another file is needed, the limit is passed (a limit the person already forced past in Step 1, logged as forced, does not stop it again, but growing beyond the forced scope does), a restricted area is touched, or the fix needs a design choice that the spec does not cover. Say what happened and offer: "Move to the full pipeline? spec-create continues in this folder from requirements.md." Log it. Do not revert work unasked, and say what is uncommitted. On this stop, set Resume here to `Stage: stopped, <reason>` and `Next: <how to resume>`, keeping the `- **Lane:** quick` line.

## Step 6: Verify, review, checkpoint

Overwrite Resume here with `Stage: fixed, test passing` and `Next: spec-verify`, and keep the `- **Lane:** quick`, Open questions, Last commit and Areas lines. Then follow the installed `spec-verify`, `spec-review` and `spec-checkpoint` skills' own instructions on this folder, always in this order (verify, then review, then checkpoint), whatever each skill's own "Next" line says. In the quick lane, review runs on the uncommitted changes, before the checkpoint. After verify passes, tick the criteria boxes in requirements.md. Stop at any FAIL, SKIPPED criterion, open blocker or failing check, and say where it stopped, why, and how to resume ("fix X, then say 'continue the quick lane'"). On this stop, set Resume here to `Stage: stopped, <reason>` and `Next: <how to resume>`, keeping the `- **Lane:** quick` line. Review fixes need the person's yes, as in spec-review. After a yes, make the fixes yourself in this session, only in the **Files** list (plus tests), then re-run the test and spec-review on the changed lines. A fix that needs another file goes to Step 5. Do not hand fixes to spec-implement. When spec-checkpoint rewrites Resume here, keep the `- **Lane:** quick` line. If review finds nothing to fix, do not ask "fix these now?". Never push.

## Step 7: Report

Print this block as the final message only after the checkpoint commit succeeded. On any stop, say where it stopped, why, and how to resume instead.

```
Quick lane done: {slug}
- Test: <file> failed before (<line>), passes now
- Verify: N/N · Review: B blockers, S should-fix · Commit: <sha> <subject>
Run spec-ship to push and open a PR?
```

## Boundaries

This skill writes only the spec folder, the listed files and tests. It never pushes or posts. It never forces the quick lane itself, and it never skips verify or review.
