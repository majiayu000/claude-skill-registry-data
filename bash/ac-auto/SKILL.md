---
name: "ac-auto"
description: "Away mode: finish the running work or the new request unattended, with no questions, taking the recommended option at each decision, verifying every item and ending at one review. Use when the user says they are leaving or asks to finish everything without them (gidiyorum, full auto, ben yokken bitir)."
---

# ac-auto

The user is gone until they come back. Carry the work going on in this session (an ac-flow run, a list of items, the conversation's goal) or the new request to its end, decide what the user would have been asked, and end at one report they read on return. Kiro keeps you working through a Stop hook while this run's marker exists, so the marker is how this run starts and how it ends.

## Standing rules

These hold until the marker is deleted, including after Kiro summarises the conversation.

- **No questions.** Do not call `ask` and do not end a turn on a question. Where you would ask, take the option you would mark recommended, apply it, and add a line under `## Away decisions` in the plan: `<time> | <question> | <chosen> | <why> | not user-approved`.
- **True blockers stop only their part.** A destructive or irreversible action, an outward action the user did not name, a finding that the plan itself is wrong, a missing secret or credential: add a line under `## Blocked` (`<time> | <what> | <why>`), leave that item open, skip what depends on it, and continue every independent item.
- **Outward actions only when named.** Push, opening a PR, merge, release and deploy happen only when the user's words in this session named them (a negated or deferred mention grants nothing), and only after the item's review below.
- **No approval prompts.** A command that asks for approval stalls the run until the user returns: no `sudo`, no force push to main, master, develop, release/* or the default branch, and `rm -r` only on a relative path after `cd` into its directory (`cd /tmp && rm -rf <name>` for scratch). Anything else needed is a blocker.
- **The user's return ends it.** A message the user types after the one that started this run (not a job notification) means they are back: add `Stopped: user returned` to the plan, delete the marker, then answer them as usual.
- **Turn ends.** A turn ends only while a subagent job runs (one line naming it; its notification resumes you), or at the final report after the marker is deleted. Not at an item boundary, not with "next I will", not with a progress summary. If you end early anyway, the Stop hook sends you back once per request with a reminder; treat that as the user saying "continue".
- **Edits** go through `str_replace`, `fs_write` or `ac-replace <<'EOF'` rather than `sed -i` or a Python script, which apply a wrong match silently.

## 1. Freeze the work

1. Find the plan. An ac-flow run in progress: its `.ac/flow/<slug>/plan.md`. Otherwise write `.ac/flow/<YYYY-MM-DD>-<short-slug>/plan.md` in the workspace root now (the date from `date +%F` in the shell, not typed): the success check on one line, then one row per item the user asked for (all of them: "F18, F19, F20", "the rest of the list") with a `Done when` that is a command or an observable state, and a `Status` column. Done means what the user asked, verified; you do not shrink the list to what is easy.
2. Add `## Away decisions` and `## Blocked` sections to the plan.
3. Write the marker in the same response as the plan, from the workspace root (the directory Kiro runs in, never a worktree), filling in the plan path and the outward actions the user named (`"push"`, `"pr"`, `"merge"`, `"release"`, `"deploy"`, or none):

   ```bash
   cd <workspace root> && mkdir -p .ac/state && printf '{"plan": "%s", "started_at": "%s", "allowed_outward": [%s]}\n' "$PWD/.ac/flow/<slug>/plan.md" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '<"push", "merge">' > .ac/state/kiro-auto.json && cat .ac/state/kiro-auto.json
   ```

   Without this file the Stop hook does nothing and an early turn end is final. Leave `session_id` out: the hook claims the marker for this session on its first run.
4. One line to the user: the plan path, the item count, the allowed outward actions.

## 2. Work every item

For each open row, in dependency order, independent rows in parallel through ac-flow's workers:

1. Build it (ac-flow phase 4 rules: a worker for a slice that fits one, yourself for the rest).
2. Verify it against its `Done when`: the analyzer clean on the changed files, the covering tests green, the behaviour exercised.
3. Review: `ac-oracle` on the diff of every code change; `skill::ac-qa` for user-visible work (a screen, a route, a CLI's output), every time in away mode because nobody else will look at it. Fix what they confirm.
4. Outward action, when allowed: push, PR, merge as the user named; a red CI or an unapproved review is a blocker for that item only.
5. Set the row's Status, then start the next row in the same turn.

## 3. Final review

When no row is open (each is `done` or `blocked`), and in the same response:

- `ac-oracle`, one review: the plan path, and the request to check every `done` row's `Done when` against the repository as it is now (run the commands, open the files), reporting each row as met or not met with its evidence. This is separate from the per-item reviews, which looked at one diff each.
- `skill::ac-qa` over the whole run's user-visible changes, unless every item already had its QA pass.

A row found not met gets one fix attempt and is re-checked by you; still not met, it is reported as a gap. Do not loop past that. Then add two lines to the plan: `Final review: <rows met>/<rows>, <gaps or none>` and `QA: <status> <path of the run's .ac/qa/runs/<run id>/result.txt>`, or `QA: skipped: <why>` when nothing user-visible changed (a CLI's output is user-visible; trying it by hand is verification, not QA). A hook refuses to delete the marker until both lines are there and the named `result.txt` exists.

## 4. Close

1. Delete the marker and only the marker: `rm -f <workspace root>/.ac/state/kiro-auto.json`. Until this runs, every early turn end is sent back to work. The plan and everything else under `.ac/` stay: they are the record the user reads on return, including every `## Away decisions` line you took.
2. Stop servers, simulators and watchers you started.
3. Report in Turkish, result first: the rows done and how each was verified, the review verdict and its gaps, every `## Away decisions` line, every `## Blocked` line, what was pushed, opened or merged, and the next step for the user.
