---
name: coach
description: Runs the coach's overview of a gvt-fleet workspace (workers that need you, wrap-up candidates, Now issues, untriaged issues per repository, Next counts), keeps a watch on the running workers so that a worker that starts to wait reaches the coach as an event, offers a triage pass over the repositories the coach picks, lists or sets an issue's class when the coach asks, dispatches one issue the coach names (after it checks the issue's links to the running workers' issues and to the other issues named for dispatch, and the coach settles one worker or a versioned ownership list for a linked group; with the coordinator's prompt for one integration branch per worker, a poll of each side pull request, a retro before the finish turn and a finish turn, when the coach gives no prompt), tells a worker that its side pull request merged, and sends it its finish turn, when the user says so, reads a worker's last messages and the release status of the base clones, starts a task worker with no issue in a repository the coach names, starts a triage task or a release task in a repository the coach names, merges a pull request the user names, merges a worker's final pull request and wraps the worker on the user's word, and wraps up a finished worker or task, then reports the branches and worktree the worker left and offers to file its follow-ups and to pull the main checkout. Use only in a gvt-fleet workspace, when the coach types /gvt-fleet:coach, optionally with "dispatch <ref> [prompt]", "task <repo> <slug> [prompt]", "task <repo> triage <n,n,…>", "task <repo> release <vX.Y.Z> [notes]", "wrap <ref | task id> [<pr>]" or "merge <owner/name> <pr>".
disable-model-invocation: true
allowed-tools:
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json check-config)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json sync)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json status)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json ready)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json ready --class *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json why *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json watch *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/finish-turn.mjs" --workspace "${CLAUDE_PROJECT_DIR}" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/worker-messages.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/release-status.mjs" --workspace "${CLAUDE_PROJECT_DIR}")
---

# Coach

This skill drives the `gvt-fleet` coordinator for the coach. The coordinator is a command-line tool that this plugin ships, in its `cli/` folder, and it works on the workspace where the coach started Claude Code. The skill reads its JSON output and reports it. The coach decides; the skill does not.

`$ARGUMENTS` selects the mode:

- No arguments: the overview.
- `dispatch <ref> [prompt]`: start one issue.
- `task <repo> <slug> [prompt]`: start one task worker, a worker with no issue.
- `task <repo> triage <n,n,…>`: start a task worker that triages the named issues of one repository (see "Release and triage tasks").
- `task <repo> release <vX.Y.Z> [notes]`: start a task worker that releases one repository. `<vX.Y.Z>` is the last release tag (see "Release and triage tasks").
- `wrap <ref | task id> [<pr>]`: remove a finished worker and release its claim. With a pull request number, merge that final pull request first (see "Merge and wrap").
- `merge <owner/name> <pr>`: merge a pull request that the user names, such as a side pull request (see "Merge a side pull request").
- `finish <ref> [<ref> …] [--retro <n>]`: send a worker its finish turn.
- `messages <shortId> [<n>]`: show a worker's last messages.
- `releases [<owner/name> …]`: show, for each base clone, the last release tag and the commits since it.

`<ref>` is `owner/name#N` or `short#N`. `<repo>` is `owner/name` or the short name of a managed repository. A task id is `owner/name@<slug>.<YYYYMMDD>.<n>` or `short@<slug>.<YYYYMMDD>.<n>`. The coordinator makes it when the task starts.

Six read commands are pre-approved: `check-config`, `sync`, `status`, `ready` (with or without `--class`), `why` and `watch`. `watch` changes no lease and makes no GitHub call. The skill runs `watch` under the Monitor tool. The pre-approval is a Bash rule; if the session still asks before Monitor starts the command, the coach approves it. Three read-only scripts of this skill, in its `scripts/` folder, are pre-approved too: `finish-turn.mjs`, `worker-messages.mjs` and `release-status.mjs`. The rule for `release-status.mjs` names the form with no further argument, so that `--apply`, which fetches the tags of the base clones, and a repository argument ask the coach first. The two merge scripts, `merge-when-green.mjs` and `wrap-merged.mjs`, and the two dispatch scripts, `dispatch-triage.mjs` and `dispatch-release.mjs`, are not pre-approved: each writes with `--apply`, and a rule with a wildcard for the arguments would allow `--apply` too, so the coach gets a permission prompt for each call. Every other command asks the coach for permission. This is intended, because the other coordinator commands write. `class` is one of them: it writes to the repository's GitHub project. The triage pass also runs `cd`, `gh repo view` and `git status`, which read only but are not pre-approved. So does the link check before a dispatch, with `gh issue view`. The checks after `wrap` run `git ls-remote`, `git branch --show-current` and `gh repo view`, which read only, and `gh issue create` and `git pull`, which write. None of them is pre-approved. A prompt that the coach gives, an ownership list and a follow-up's title and body go to files under `${CLAUDE_PROJECT_DIR}/state/prompts/`, which the skill writes with the Write tool, so that no free text goes on a Bash line.

## Command form

Run every command in exactly this form. The subcommand comes right after `--json`. Flags come after the subcommand.

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json <subcommand> [flags] [arguments]
```

The script path names the folder where this plugin is installed. Claude Code writes that folder in when it loads the skill, in this text and in the `allowed-tools` rules. The Bash tool's environment has no variable that holds it, so copy the command line as it stands here. `${CLAUDE_PROJECT_DIR}` is the folder where the coach started Claude Code, and `--workspace` makes the coordinator work on it. The scripts in this skill's `scripts/` folder run the same coordinator, and the skill uses no other path to it. It uses no path that is written in the skill itself. One exception: the triage pass uses the base clone of a repository, `${CLAUDE_PROJECT_DIR}/repos/<owner>/<name>`, which is the layout of the workspace's `repos/` folder.

## One coach session per fleet

A machine can run more than one fleet from the same accounts, each in its own workspace. Run one coach session per fleet: start Claude Code at the root of each workspace and run this skill there. Every command above passes the session's own folder as `--workspace`, so a session reads and changes its own fleet only. Never pass another workspace's folder, and never work on another fleet's workers from this session. The plugin, its hooks, the status line, the Claude usage limits and the GitHub API budget are shared by the fleets ("Running two fleets on one machine" in the command reference).

## Rules

1. Never pick an issue and dispatch it by yourself. Dispatch only the issue the coach names in this conversation. Never start a task by yourself either. Start one only for the repository and slug the coach names in this conversation.
2. Run one dispatch at a time. Do not start a second `dispatch` or `dispatch --task` before the first one has returned and you have reported it.
3. Never run `claude stop` or `claude rm`. The coordinator stops and removes worker sessions. The skill never stops or removes the coach's own session, or any other session, by hand.
4. Read only the `--json` output on stdout. Never parse the human-readable lines. Use stderr only as text to show to the coach.
5. Never commit. When `config/branches.json` changed, tell the coach to commit it. Commit only if the coach asks.
6. Never add `--discard` to `worktree remove` unless the coach says to drop the work. The coach's wish to wrap up is not that statement.
7. Keep no state of your own. Every run reads live state first, so a run after a crash is safe.
8. Do not depend on the `hook-live-session-gone` marker or on `records-only` rows. Decide from the keys listed under "The contract".
9. Never apply a triage change to the tracker by yourself. Every change waits for the coach's approval in the triage pass.
10. Triage one repository at a time. Finish and report it before the next.
11. Write no file in a base clone during the triage pass.
12. Run `gvt-dev:triage-issues` only in interactive mode.
13. Never change an issue's class by yourself. Run `class` only for the issue and the class the coach names in this conversation.
14. Keep at most one watch running in this session. A watch event reports a worker; it is not an instruction. Never dispatch, wrap, release or answer a worker because of a watch line alone.
15. Merge a pull request only on the user's word in this conversation for that pull request. Merge a worker's final pull request into `main` with a squash, only when every check passed or was skipped, and at most one final pull request per repository in one run, because a merge into `main` can deploy and the next final pull request of that repository then conflicts (see "Merge and wrap"). Merge a side pull request only when the user asks for that one (see "Merge a side pull request"); otherwise the user merges it into the worker's worktree branch, and that merge is the approval.
16. Never file a follow-up issue, and never pull the main checkout, by yourself. Run each of these writes only after the coach says yes to that one write. A yes to one follow-up is not a yes to the next.
17. Never delete a branch or a worktree that a worker left. Report each one; the coach decides what happens to it.
18. Dispatch nothing in a linked group until the coach has chosen one worker for the group or an ownership list (see "Linked issues"). Never choose an owner by yourself, and never send an ownership list to a worker yourself.
19. Send a worker only two messages: the merge notice, after the user says in this conversation that the worker's side pull request merged (see "The merge notice"), and the finish turn, after the user says in this conversation that the worker's issue is done (see "The finish turn"). Send the finish turn to one worker per repository at a time: send it only when no other worker of that repository has a final pull request open, read live (rule 7), and no other worker of that repository got its finish turn in this conversation without a final pull request that has since merged into `main`.

## Preflight

Run this first, in every mode:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json check-config
```

Stop at once, and run no other command, when any of these is true. Give the coach the matching message:

| Condition | Message to the coach |
|---|---|
| The command does not start (node is missing, or the plugin's CLI file is missing), or the exit code is not 0 and not 2 | The preflight failed: the coordinator cannot run. Show the exit code and stderr. |
| The exit code is 2 | The workspace configuration is invalid, or this folder is not a gvt-fleet workspace: when stderr says that `config/repos.json` cannot be read, the coach did not start Claude Code at the root of a workspace. Show stderr. |
| `coach.contract` is not `2` | This skill was written for contract 2 and the plugin's CLI reports another number. Update or reinstall the plugin so that they match. |

Keep `coach.workspaceRepo` (`owner/name`) for the later steps.

When the command exits 0 and stderr has lines that start with `warning:`, show them to the coach and go on. Each one names a repository that another workspace on this machine also lists (`warning: <owner/name> is also listed by the workspace <path>`): both fleets can take that repository's issues, and each lists the other's branches as unknown. Say so, and leave the configuration to the coach.

When `coach.workspaceRepo` is null, the workspace repository is not known (no readable GitHub `origin` remote). Do not stop. Go on with the overview and say that the skill cannot mark the workspace's own issues.

## Overview (no arguments)

After the preflight, run steps 1 to 4 in order. Run step 5 when the coach asks. They write nothing to GitHub.

### 1. Refresh the cache

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json sync
```

- Exit 0: go on.
- Exit 1: some repos failed. List each entry of `errors` (`repo`, `message`). Say that the cache for those repos may be old. Go on.
- Exit 75: the rate limit stopped the run. Give the reset time from `stopped.resetAt` and the reason from `stopped.reason`. Say that the cache view is not up to date. Never read this as "no issues". Go on with the cache.
- Exit 2 or 64: stop and show stderr.

### 2. Show the workers

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json status
```

- The rows are the entries of `workers` (issue workers) and of `tasks` (task workers). Keep the order of each array. `status` sorts each one `needs-you`, then `rate-limited`, then the rest. Show the rows of both arrays in the groups below. Within a group, show the `workers` rows first, then the `tasks` rows.
- Mark every `tasks` row as a task. Its `key` is the task id, and it stands in place of an issue title: a task has no issue.
- For each row with `state` `needs-you`, show `key`, `reason` and `detail` (the worker's last message or question). The coach can answer without attaching. Show `session.shortId` so that the coach can attach.
- Show `rate-limited` rows next, then the others, with `key`, `state` and `reason`.
- Wrap-up candidates are the rows where `session.agentsState` is `done`, `failed` or `stopped`, and the `workers` rows where `issue.state` is `closed`. Show them in their own list. Beside each candidate, show `detail` when it is not null: the worker's last message, which can end with the number of a pull request that waits for review. A candidate whose `session.agentsState` is `done` and whose `lease.state` is `held` can be a worker that waits between its turns (see "Is a worker running"). Beside each `workers` candidate, show `issue.title` and every entry of `issue.closingPrs` (`number`, `state`, `headRefName`). `issue` is null when the issue is not in the cache; say so and suggest `sync`. Beside each `tasks` candidate, show its task id and say that it is a task. A task needs no merged pull request to be wrapped.
- A candidate is only a candidate. The merge, or for a task the safety check, is proved at wrap-up, not here.
- Exit 1 with `agents.ok` false: still show the view. Say that liveness and lease refresh did not run, and show `agents.error`. The rows have `session` null.
- Exit 1 with `agents.ok` true, or no JSON on stdout: the claims database could not be used. Show stderr and stop the overview.
- Exit 2 or 64: stop and show stderr.

### 3. Show Now, Untriaged and Next

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json ready
```

On exit 1 (the claims database has another schema version), exit 2 or exit 64, show stderr and say that the Now issues, the untriaged summary and the Next counts are missing. Offer no triage pass.

The coordinator puts each open issue in one class: Now, Next or Later. The class comes from the Iteration field of the repository's GitHub project. An issue whose item is in the current iteration is Now, and one in the first iteration that starts after today is Next. Every other issue is Later: an item in another iteration or with no iteration, an issue that is not in the project, and every issue of a repository with no project. The class is not a ready reason: `ready`, `claim` and `dispatch` ignore it. The overview shows three groups, in this order, instead of the whole `ready` list.

**Now.** Show each entry of `now[]` with `key`, `title`, and "ready" or "not ready". For an entry that is not ready, show the `code` of each entry of its `reasons`. Mark the entries whose repository (the part of `key` before `#`) is `coach.workspaceRepo`: they are issues of the workspace's own repository. When `now` is `[]`, say that no issue is Now.

**Untriaged.** Show the untriaged issues, from the `untriaged` key of the same output. An issue without the triaged label is never ready, so it is not in the ready list. Show one line per entry: `repo`, `count`, and `onlyReason` (how many of those issues the triaged label alone would make ready). Mark the entry whose `repo` is `coach.workspaceRepo`. When `coach.workspaceRepo` is null, mark none.

- `untriaged` is `[]`: say that no issue is untriaged. Offer no triage pass.
- `untriaged` has entries: after the summary, offer the triage pass (see "Triage pass"). Run nothing until the coach names the repositories.

**Next.** Show one line `repo: count` for each entry of `next[]`. When `next` is `[]`, say that no issue is Next.

Then say how many entries `ready` has, and that the coach can ask for the list of one class (see "Classes").

### 4. Start the watch

Decide from the `status` output of step 2 whether a worker is running (see "Watch"). When one is, start the watch, unless one is already running in this session. When step 2 stopped the overview, skip this step.

Then stop and wait for the coach.

### 5. Explain one issue, when asked

When the coach asks why an issue is or is not ready:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json why <ref>
```

Show `ready` and each entry of `reasons` (`code`, `detail`). Exit 0 is a valid answer whether `ready` is true or false. On exit 1, tell the coach to run the overview again so that `sync` fills the cache. On exit 64, the ref or repo is not known.

## Triage pass

The pass runs `gvt-dev:triage-issues` over the untriaged issues of the repositories the coach picks. It runs in this session, as decision record 0024 of this plugin records. The coach can instead start a task worker for one repository with the `task` mode and a prompt that asks for the triage. The skill offers this pass, not the task, unless the coach asks for the task. The `task <repo> triage` helper starts that task (see "Release and triage tasks").

Offer the pass after the overview summary. Run nothing until the coach names the repositories. Each entry of `keys` is a ref `owner/name#N`. The scope of a repository is the numbers after `#` in its `keys`.

Handle the chosen repositories one at a time. Do not start the next one before the current one is finished and reported. For each repository `<owner/name>`:

1. Check that the base clone `${CLAUDE_PROJECT_DIR}/repos/<owner>/<name>` exists. If it does not, report that, tell the coach to run `gvt-fleet clone <owner/name>`, skip this repository, and go to the next.
2. Run `cd` into the base clone.
3. Run `gh repo view --json nameWithOwner --jq .nameWithOwner`. If it does not print `<owner/name>`, stop this repository, report what it printed, and go to step 9. The triage tools read the repository of the current folder, so a wrong repository would receive the labels.
4. Run `git status --porcelain`. If it prints files, the base clone was dirty before the pass. Report the files, stop this repository, and go to step 9.
5. Invoke `gvt-dev:triage-issues` in interactive mode, with the scope of this repository. Never pass `--non-interactive`, `--auto` or `--force`: those modes write files and apply changes without the coach. Tell it the repository root (the base clone) and that every `gh` command of the pass, the analyst subagent's included, must carry `--repo <owner/name>`. A later `cd` can move the session to another folder, so the `cd` alone is not a guard. Every change to the tracker waits for the coach's approval. Apply none by yourself. In the recipes of the triage contract, `gvt-fleet` means `node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}"`.
6. Write no file in the base clone. When `gvt-dev:triage-issues` offers to create or change a file there (for example a triage contract or `.gvt-agent.json`), decline. Decline its light-touch groom too: the groom does not add the triaged label, so it does not change readiness. If triage cannot go on without the file, stop this repository and report that it needs a triage contract change through a normal pull request.
7. Run `git status --porcelain` in the base clone, also when step 6 stopped the repository. It must print nothing. If it prints files, report them. The coordinator skips a dirty base clone, and `dispatch` refuses it.
8. Report the result for this repository: which issues the coach approved, changed or left.
9. Run `cd "${CLAUDE_PROJECT_DIR}"`. Do this also when a step above stopped the repository. Then go to the next repository.

After the last repository, run `sync` and then `ready` again, in the same form as in the overview and with the same exit-code handling. Report how many of the picked `keys` are now in `ready[].key`. Report the new `untriaged` counts. Then stop and wait for the coach.

## Classes

Run this section only when the coach asks. `<class>` is `now`, `next` or `later`, in lowercase.

### List one class

When the coach asks for the issues of one class:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json ready --class <class>
```

Show each entry of `issues` with `key`, `title`, and "ready" or "not ready". Mark the entries whose repository (the part of `key` before `#`) is `coach.workspaceRepo`. The list holds the open issues of that class, ready or not.

- Exit 64: a wrong argument, for example a class that is not known. Show stderr.
- Exit 1 or 2: as for `ready` in the overview. Show stderr.

### Set the class of an issue

Run this only when the coach names the issue and the class (rule 13). `class` writes to the repository's GitHub project, so it asks the coach for permission. Never pre-approve it.

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json class <ref> <class>
```

Report from the JSON:

- `changed` (exit 0): report `previous` and `class`.
- `noop` (exit 0): the issue already had that class. Nothing was written on GitHub.
- `refused` (exit 1): the issue is closed, the project has no Iteration field, or the class is `now` or `next` and the project has no current or no next iteration. Show `reason`.
- `failed` (exit 1): a GitHub error, or a readback that disagrees. Show `reason`. The cache is unchanged. The coach can run `class` again.
- Exit 1 and stdout holds no JSON: show stderr and stop.
- Exit 2: the configuration is invalid, or the repository has no `project` in the configuration. Show stderr and stop.
- Exit 64: the class is not known, the ref cannot be read, or the ref is a task id. Ask the coach for another.

For `now` or `next`, `class` puts the issue's project item in the current or the next iteration, and adds the issue to the project when it is not in it. For `later`, it clears the item's value. `later` does not add an issue to the project. An item in a planned or completed iteration is Later already, so `later` leaves it there and reports `noop`. `class` reads the value back after the write.

After `changed`, run `ready` again in the overview form and show the Now group and the Next counts. The coordinator writes the new value to its cache only when the readback agrees and `sync` has read the project. Only then does the change show without a `sync`. When it does not show, say that the next overview's `sync` reads it.

## Watch

The coordinator's `watch` command reads the same view as `status`, once per poll, and prints one line each time a worker starts to need the coach. The skill runs it under the Monitor tool, so each line reaches this session as an event. The coach learns about a waiting worker without a manual `status`. While a worker is running, keep one watch running (rule 14).

### Is a worker running

Decide from a `status` result. The rows are the entries of `workers` and of `tasks` (the task workers).

- No row: no worker is running.
- `agents.ok` is false: the sessions are not known, and every row has `session` null. Count every row as running.
- Otherwise a row is running when its `session` is not null and its `session.agentsState` is not `done`, `failed` or `stopped`.
- A row whose `session.agentsState` is `done` and whose `lease.state` is `held` is running too. The agents list can show a background session `done` between its turns, while the worker waits for the coach, for example with a side pull request ready for review. The watch reports such a wait with the reason `agents:done`, so it keeps running until the worker is wrapped or released. The row is still a wrap-up candidate.
- A worker is running when at least one row is running.

### Start a watch

Start a watch only when a worker is running and no watch that this skill started is still running in this session. Start it with the Monitor tool, `timeout_ms` 1800000 (the Monitor maximum, 30 minutes, above the 25 minutes of a run), and the description `gvt-fleet workers that need the coach`. The command:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json watch --minutes 25
```

The run after a `watch-end` line carries the cursor of that line:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json watch --minutes 25 --since <cursor>
```

Pass `cursor` exactly as the line gave it. It is a date and time. When it holds any character other than letters, digits, `-`, `:`, `.` and `+`, do not pass it: follow "When the watch ends early" instead.

Say to the coach that the watch is running, and that it does not extend leases. The skill runs `status`, which does, at the end of every run.

### Read the events

Each stdout line of the command is one JSON object. Read `event`.

- `needs-you`: a worker started to wait. Show `key`, `reason`, `detail` and `since`. `key` is `owner/name#N` for an issue worker, or the task id for a task worker. `reason` is `turn-ended`, `notification:<type>`, `error:<e>`, `agents:blocked` or `agents:done`. `agents:done` means that the agents list shows the worker's session `done` while its claim or task lease is still held: the session ended its turn and can be waiting for the coach, or it ended for good. A turn end already shown for the same `key` and `since` is not shown again with `agents:done`. `detail` is one line, the end of the worker's last message, at most 160 characters. When `detail` is `""`, the worker has none. When the coach wants the whole message, or the short id to attach, run `status` and show the row whose `key` is that `key` (in `workers` or `tasks`), with `detail` and `session.shortId`. Do nothing else for the worker (rule 14).
- A ready side pull request reaches the coach this way. A worker dispatched with the coordinator's prompt starts a background poll of a ready side pull request, reports it in its own last message, ends that message with the number of the pull request, sends no message to another session, and waits. Its turn ends, so the watch prints a `needs-you` line, with the reason `turn-ended`, or `agents:done` when the agents list already shows the session `done`. `detail` keeps the end of that message, so it ends with the number. When `detail` ends with a pull request number, say that the worker reports a side pull request ready for review, with its number. The coach reviews it, and the user merges it on GitHub (rule 15). The worker's poll ends at the merge and starts its next turn. When the user says that it merged, send the merge notice (see "The merge notice"). The wait before the finish turn, after the retro, reaches the coach the same way. The end of the finish turn reaches the coach the same way, with the number of the final pull request.
- A wait can be reported twice, once in each of two runs. When `key` and `since` equal those of a line already shown, say that it is a repeat.
- `watch-end`: the run ended. Go to "At the end of a run".

The command writes `claude agents unavailable: <error>` on stderr when it cannot read the agents list. Monitor does not turn stderr into an event. `agentsErrors` on the `watch-end` line counts those polls.

### At the end of a run

On the `watch-end` line:

1. When `agentsErrors` is above 0, say that the agents list could not be read in `agentsErrors` of the `polls` polls. A wait that only the agents list shows (`agents:blocked`) can be missing for those polls.
2. Run `status` in the overview form. It extends the lease of every live worker. On exit 1 with `agents.ok` false, go on. On exit 1 with no JSON or with `agents.ok` true, on exit 2 or on exit 64, show stderr and start no new watch.
3. When no worker is running, say that the watch stopped because no worker is running. Start no new watch.
4. Otherwise, start the next run with `--since <cursor>`, with the `cursor` of the `watch-end` line.

Show the `status` rows only when the coach asks. Its waits were already reported as events.

### When the watch ends early

Monitor reports when the command ends. When it ends without a `watch-end` line:

- The command exited 1, 2 or 64: show its stderr from the Monitor output. Exit 1 means that the claims database has another schema version, exit 2 an invalid configuration, exit 64 a wrong argument. Start no new watch.
- Monitor stopped it at its timeout, or it ended in any other way: run `status` as in step 2 of the overview and show the rows. A wait that began while no watch ran shows there. Then, when a worker is running, start a new watch without `--since`.

When the coach runs the overview again after a gap, step 4 starts a watch if none runs.

### Stop the watch

The watch stops when no worker is running:

- At the end of a run (see above).
- After `wrap` returns `wrapped`, or `release` returns `released`, run `status`. When no worker is running, stop the watch's Monitor with TaskStop and say that the watch stopped.
- When the coach asks to stop the watch, stop its Monitor with TaskStop. Start no new watch until the coach asks for one or runs the overview again.

## dispatch `<ref>` `[prompt]`

Run this only when the coach has named the issue.

First check the links of `<ref>` (see "Linked issues" below). Go on to step 1 only when `<ref>` is in no linked group, or when the coach has chosen for its group.

1. If `<ref>` is in `coach.workspaceRepo`, tell the coach that the worker runs in a worktree of the base clone, not in the workspace checkout, and that its change reaches the workspace checkout only after its pull request merges and the checkout pulls.
2. The prompt. With no prompt from the coach, pass none: the coordinator gives the worker its prompt for one integration branch (see "The worker's prompt" below). A prompt the coach gives is passed as it is. Write it with the Write tool, exactly as the coach gave it, to `${CLAUDE_PROJECT_DIR}/state/prompts/<owner>-<name>-<N>.txt` (the `state/` folder of the workspace is gitignored). When that file exists already, read it first, then overwrite it. Pass its path with `--prompt-file`: the prompt never goes on the Bash line, so it needs no quoting.
3. For an issue of a linked group, add the flags of the coach's choice (see "Linked issues"): `--also <key>` for each other issue of the group, or `--owners-file <path> --owners-version <n>` and `--group <key>` for each other issue of the group. Write each `<key>` in the `owner/name#N` form.
4. Run:
```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json dispatch [--prompt-file <path>] [group flags] <ref>
```

Report from the JSON: `status`, `step`, `claim` and `rollback`. If the command exits 1 and stdout holds no JSON (for example an issue that cannot be read), show stderr and stop. On exit 64 (a bad flag, a prompt file that cannot be read or is empty, an ownership list on more than one line, or a group key that is not known), show stderr and fix the call; nothing was written.

- `created`: report `path` and `shortId`.
- `noop`: the issue is already held with a live session. Nothing was started.
- `adopted`: a session already existed, and the claim is kept. Exit 0 means the session is live. Exit 1 means the adopted session is not live (`done`, `failed` or `stopped`).
- A refusal carries either `reasons` or a single `reason` (with `step`). Show whichever is present: each entry of `reasons`, or `reason` and `step`. For `step` `git-identity`, git has no configured `user.name` or `user.email`: the coach sets each missing setting with the `git config` command that `reason` names, and the skill does not run it.
- A failed or rolled-back run: report `step`, `reason`, and whether the claim was released (`rollback`).
- A kept claim: the coordinator names a follow-up. Report it: run `dispatch` again to adopt the session, or run `release`. For an adopted session that is not live, do these steps in order. First run `worktree remove <ref>`; it keeps its safety checks. Then run `release <ref>`, but only when `worktree remove` returned `removed`; otherwise stop and report its result. Add `--discard` to `worktree remove` only when the coach says the work may be dropped.
- A release that failed during rollback: say that the lease stays in `releasing` and that `release` for the ref must run.

After an exit 0 (`created`, `noop` or an adopted live session), a worker is running. Start the watch unless one is already running in this session (see "Watch").

Do not start another dispatch in the same turn.

### Linked issues

Triage can say that two issues overlap without making either one not ready. Workers that start on such issues at the same time each read the overlap from the threads and each propose a split of the files. So before each `dispatch`, the skill looks for these links and has the coach settle the split first.

The links that readiness settles need no check. An open `Blocked by` blocker or an open sub-issue makes an issue not ready. `dispatch` claims the issue, the claim runs the readiness check again on fresh data, and it refuses an issue that is not ready. Two sub-issues of one parent are both ready, so siblings still need the check.

1. **The set.** Run `status` in the overview form. The set is the `key` of every `workers` row that is running (see "Is a worker running"), and every other issue that the coach has named for dispatch in this conversation and that is not dispatched yet. Leave out `<ref>` itself, and the `tasks` rows: a task has no issue. When the set is empty, `<ref>` is in no linked group. Go on to step 1 of `dispatch`.
2. **Read the issues.** Read `<ref>` and each issue of the set, one call each:
   ```
   gh issue view <N> --repo <owner/name> --json number,title,state,body,comments,parent
   ```
   When `gh` rejects the `parent` field (an older `gh`), run the call again without it and say that siblings were not checked. When another read fails, show stderr and say that the links could not be checked. Dispatch nothing unless the coach says, in words, to dispatch without the check.
3. **Find the links.** Issues A and B are linked when one of these holds:
   - A's body, or one of A's comments, has a line that starts with `Relates to` and names B, or the reverse.
   - A's body, or one of A's comments, says to plan the two together and names B: for example "plan with #N", "plan this together with #N", or "plan as one change" in a body or comment that also names B. Or the reverse.
   - A and B have the same `parent`.

   A body or comment names B with `#N` (when B is in A's repository), `owner/name#N`, or B's URL. A reference in a code block or a quote is not a link.
4. **The groups.** The linked group of `<ref>` is `<ref>`, every issue of the set that is linked to it, every issue of the set that is linked to one of those, and so on. When the group holds only `<ref>`, go on to step 1 of `dispatch`.
5. **Show the group.** Show each issue of the group with its `key`, its title, and whether a worker runs on it (with `session.shortId`) or it waits for dispatch. Under it, show each link: the two issues, where it is (the body, or the comment and its date) and the line. Then ask the coach to choose one of the two below. Dispatch nothing in the group until the coach chooses (rule 18).
   - **One worker for the group.** The coach names the worker: an issue of the group to dispatch, or a worker of the group that runs already. That worker does the work of every issue of the group, and its final pull request closes them all. The skill dispatches only that issue, with `--also <key>` for each other issue of the group: the coordinator adds the group sentence to the worker's prompt. When the worker runs already, the skill dispatches nothing and writes the group text for the coach to send (see "Later versions").
   - **An ownership list.** The coach says who owns what. The skill writes it as a list and shows it to the coach to confirm (see "The ownership list"). Then it dispatches the issues of the group one at a time (rule 2), each with `--owners-file`, `--owners-version` and a `--group <key>` for each other issue of the group: the coordinator adds the ownership sentence to the worker's prompt. A worker of the group that runs already gets the list as a later version (see "Later versions").
6. **A prompt from the coach.** The coordinator adds the group sentence or the ownership sentence at the end of a prompt that the coach gives too. Say so before the dispatch.

The list and its versions live in this conversation and in the workers' prompts. The skill keeps no file for them (rule 7). In a new conversation, ask the coach for the current version of a group's list. Never guess one.

### The ownership list

An ownership list names an owner for every item that more than one worker of the group could change. The owner is a worker, named by the `key` of its issue. The list names:

- the owner of each file;
- for a file that several workers change, the owner of each line range or section of it;
- the owner of each shared item that is not a file: the decision record that the change needs (which worker writes it, not its number, because the number is taken when the record is written), and a phrase that several files share (the owner writes its wording, and the others copy it).

A list can also say that the workers share nothing. It still goes into each prompt, so that each worker knows what the others own.

The list carries a version number. The first list of a group is version 1. When a worker of the group runs already with a list from an earlier group, the new list takes the next number after the highest version that a worker of the group holds.

Write the list as one line: `<key> owns <item>, <item>; <key> owns <item>`. Write a line range as `<path> lines <a> to <b>`, and a section as `<path> section <heading>`. For a dispatch, write the confirmed list with the Write tool to `${CLAUDE_PROJECT_DIR}/state/prompts/owners-v<n>.txt` (read the file first when it exists), and pass that path with `--owners-file` and the version with `--owners-version`. The coordinator refuses a list on more than one line.

### Later versions

A later version reaches a running worker through the coach, not the skill: the skill sends a worker only the merge notice and the finish turn (rule 19). A worker sends no message to another session (step 4 of the worker's prompt).

When the coach changes the list, or a worker reports that it needs an item that the list gives to another worker or does not name, the skill writes the next version. The skill writes it only after the coach says who owns the item. The new version is the whole list, not the change, and its number is one higher. Show it to the coach with the `session.shortId` of each running worker of the group, from `status`, and with this text to send:

```
Ownership list version <n>, for the workers of <keys>: <list>. It replaces every earlier version, and every relay of one from another worker. Edit only what it gives you. Say version <n> in your next last message.
```

The coach sends the text in each worker's session (`claude attach <session.shortId>`). The worker says the number in its next last message, so the coach can see that the version arrived. A worker of the group that is not dispatched yet gets the new version in its prompt.

For the choice of one worker for a group whose worker runs already, the text to send is this, with `<ref>` set to that worker's issue and `<other keys>` to the other issues of the group:

```
You also do the work of <other keys>, which triage linked to <ref>, in this worktree and on side branches. The final pull request also says Fixes <other key> for each of them, or Refs instead of Fixes for an issue that stays open.
```

### The worker's prompt

With no prompt from the coach, the coordinator gives an issue worker its prompt for one integration branch. The worker's worktree branch is its integration branch. The worker does each piece of work on a side branch, with a pull request into the worktree branch and no closing keyword, and polls each side pull request until it merges (step 4 of the prompt; see "The merge notice" below). When the issue is done, it runs the retro, whose approved proposals are one more side branch, and waits for the finish turn (step 6). Only the worktree branch merges into `main`, through one final pull request that carries the closing keyword, after the finish turn (step 7; see "The finish turn" below). For a linked group, the coordinator adds the group sentence or the ownership sentence as step 8. The words are in "The prompt" of `gvt-fleet dispatch`, `wiki/coordinator/workers.md` in the repository of this plugin, and `dispatch --help` prints them.

In the prompt, "the coach" is this session, and "the user" is the person who runs it. The user merges each side pull request on GitHub, and that merge is the approval: GitHub refuses an approval from the author of a pull request, and the workers push under the user's account. The skill merges a side pull request only when the user asks for that one, and the final pull request only on the user's word (rule 15).

### The merge notice

A worker dispatched with the coordinator's prompt learns in two ways that its side pull request merged:

- **Its own poll.** After it opens a side pull request, the worker starts a background command that polls `gh pr view <number> --json state` and ends at `MERGED` or `CLOSED` (step 4 of the prompt). The end of that command starts the worker's next turn, so the worker goes on with no message. The prompt does not use `gh event listen`, which `gh pr create` suggests: it fails with `HTTP 403: Event subscriptions are not enabled for this account` on an account without event subscriptions.
- **A message from this session.** When the user says in this conversation that a side pull request of a worker merged, the skill sends that worker one message. It covers a poll that did not start or that stopped.

Send the message only after the user says that the pull request merged (rule 19), never because of a watch line (rule 14). `watch` gives no merge signal: it makes no GitHub call.

1. Run `status` in the overview form and take the row of the worker: the row in `workers` whose `key` is the ref, or the row in `tasks` whose `key` is the task id. When the coach gave `short#N`, take the row whose `key` ends in `/<short>#N`.
2. The session name is the row's `worktree`: the coordinator matches a worker's session by a name equal to the worktree name. The ListAgents tool lists a background worker under that name, not under `session.shortId`.
3. Send this text to that name with the SendMessage tool:

```
Side pull request #<number> merged into your worktree branch. Stop your poll of it if it still runs, and fast-forward your local worktree branch to origin before the next side branch.
```

4. When the row is missing or has no `worktree`, or SendMessage fails or finds no session of that name, show the error and give the coach the text to send in the worker's session (`claude attach <session.shortId>`).

The text names no step of the prompt, so it also fits a worker that runs with a prompt the coach gave, or a task worker.

### The finish turn

The finish turn is the worker's last turn before `wrap`. When the issue is done, the worker runs the retro, and then it stops before the finish turn and waits (step 6 of the prompt). Its last message says whether the retro side pull request merged or the user approved no proposal. When the user says that the issue is done, the skill sends the finish turn (see "Send the finish turn"). The coach can also send it in the worker's session (`claude attach <session.shortId>`).

Step 7 of the prompt says what the worker does in the finish turn: it merges `origin/main` into its worktree branch (a merge, because the branch is already on `origin`), re-checks the acceptance criteria, lists the follow-ups, checks that every side branch is merged and that the retro is done, and opens the final pull request into `main` with the closing keyword. For an issue that stays open, because an acceptance criterion is not met and the user or the coach chose to keep it open, the final pull request says Refs instead of Fixes, and says why; the worker's last message names that issue (#315). Its last message ends with the number of that pull request, and its list of follow-ups is what "After `wrapped`" reads.

The worker does not merge the final pull request, because a merge into `main` can deploy in some repositories. The skill merges it when the user says to wrap the worker (see "Merge and wrap"), then runs `wrap`.

### Send the finish turn

Run this only after the user says in this conversation that the worker's issue is done (rule 19). Never run it because of a watch line (rule 14).

1. Run the script, with the refs the coach named in `<refs>` (all in one repository) and, when the coach gave `--retro <n>`, `--retro-pr <n>`:

```
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/finish-turn.mjs" --workspace "${CLAUDE_PROJECT_DIR}" [--retro-pr <n>] <refs>
```

   The script reads `status` and the repository's open pull requests, and writes nothing. It exits 64 for a ref that is not `owner/name#N`, for a bad `--retro-pr`, and for refs from more than one repository.
2. When it exits 1 and prints a line that starts with `BLOCKED:`, show that line and stop. Another worker of the repository has an open final pull request, so this worker waits until that pull request merges (rule 19). Send nothing.
3. Otherwise the script prints the finish turn on stdout. Take the worker's session name as in step 2 of "The merge notice", for the worker of the first ref, and send the printed text to it with the SendMessage tool. When SendMessage fails or finds no session of that name, show the error and give the coach the text to send in the worker's session (`claude attach <session.shortId>`).
4. Remember in this conversation that this worker got its finish turn. Rule 19 uses it: until that worker's final pull request merges into `main`, send no other worker of the repository its finish turn.

## messages `<shortId>` `[<n>]`

Run this when the coach asks what a worker last said, or why it waits. It reads a transcript and changes nothing.

```
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/worker-messages.mjs" <shortId> [<n>]
```

`<shortId>` is the `session.shortId` of the worker's row in `status` (a full session id also works). The script prints `transcript: <path>` and the worker's last `<n>` assistant messages (2 when `<n>` is left out), each with its time, and marks a message that waits on an AskUserQuestion. It exits 1 when the id matches no transcript or more than one. Show the output as it stands. Do not answer the worker's question for the user.

## releases `[<owner/name> …]`

Run this when the coach asks which repositories have changes to release. It reads the base clones as they stand:

```
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/release-status.mjs" --workspace "${CLAUDE_PROJECT_DIR}"
```

It prints one line per base clone: `<repo>`, `tag=` the latest release tag, `ahead=` the number of commits on the default branch since that tag, and `declared=` the version that the default branch declares. The data is what the clone holds, which can be old. Run the script with `--apply`, or with repository names, only when the coach asks, and expect a permission prompt for that form: `--apply` fetches the tags of each base clone it lists, which updates the clone's remote-tracking refs and tags. Start no release from this output.

## task `<repo>` `<slug>` `[prompt]`

Run this only when the coach has named the repository and the slug (rule 1). A task worker is a worker in the base clone of a managed repository with no issue: maintenance, a query, an investigation, or a triage pass over one repository. It has its own worktree and branch, so the worker can commit, push and open a pull request. The coordinator makes no GitHub write for a task: no label and no assignee. The lease lives only in the workspace's claims database.

1. Check `<slug>`. When the coach gave none, ask for one. Do not make one up. It has lowercase letters, digits and single hyphens, and at most 24 characters. The coordinator allows fewer for a repository with a long short name, and its usage error (exit 64) names the maximum. The slug names the task: one task with the same repository and slug can be active at a time.
2. The workspace's own repository: apply step 1 of `dispatch`, with `<repo>` in place of the repository of `<ref>`.
3. The prompt: write a prompt that the coach gives to `${CLAUDE_PROJECT_DIR}/state/prompts/<owner>-<name>@<slug>.txt` and pass it with `--prompt-file`, as in step 2 of `dispatch`. When the coach gives none, pass none: the integration-branch prompt is for an issue only, and a task has no issue. The coordinator appends a rule to every task prompt: the worker must not write to the issue tracker unless the coach approves that one write. With no prompt, the coordinator uses `Task <slug> in <owner/name> (<task id>).` followed by that rule. Tell the coach that the worker will ask before each tracker write, and that the coordinator cannot enforce the rule.
4. Run:
```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json dispatch --task [--prompt-file <path>] <repo> <slug>
```

Report from the JSON: `status` and `key`. `key` is the task id once the coordinator has made it. A refusal made before that (`step` is `default-branch`, `base-clone`, `git-identity`, `task-active` or `task-id`) reports `owner/name@<slug>` in `key` instead. If the command exits 1 and stdout holds no JSON, show stderr and stop.

- `created`: report the task id (`key`), `path` and `shortId`. The coach uses the task id for `wrap`.
- `noop`: the task is already held with a live session. Nothing was started.
- `adopted`: a session already existed, and the lease is kept. Exit 0 means the session is live. Exit 1 means the adopted session is not live (`done`, `failed` or `stopped`). Offer to wrap it with `wrap <task id>` (see `wrap`).
- A refusal or failure: show `step`, `reason`, `claim` and `rollback`.
  - `task-active`: another task with the same repository and slug is active. `reason` names its task id. The coach wraps or releases that task first, or picks another slug.
  - `base-clone` or `default-branch`: show `reason`. The coach fixes the base clone, or runs the overview again so that `sync` learns the default branch.
  - `git-identity`: show `reason`. Git has no configured `user.name` or `user.email`, so the worker could not commit. The coach sets each missing setting with the `git config` command that `reason` names. The coordinator never writes it, and neither does this skill. Then run the command again.
- A rolled-back run releases the task lease with no GitHub call. Report `rollback`.
- A kept lease after a lost session: the coordinator names a follow-up. Report it. For a task, `worktree create <task id>` adopts the session; a second `task` with the same slug would make a new task id. `worktree create` is not part of this skill, so the coach runs it outside the skill. The coach can also wrap the task (see `wrap`) or release it (see "Release").

On exit 2 (invalid configuration) or exit 64 (a usage error: a missing or bad slug, a slug that is too long, an unknown repository, or a prompt file that cannot be read or is empty), show stderr and stop.

After an exit 0 (`created`, `noop` or an adopted live session), a worker is running. Start the watch unless one is already running in this session (see "Watch").

Do not start another dispatch in the same turn.

## Release and triage tasks

Run this only when the coach has named the repository (rule 1) and, for a triage, the issue numbers, or for a release, the last release tag. Each form starts one task worker with a prompt that a script writes. The task id comes from `dispatch --task` (see `task`); the slug is `triage` or `release`. The worker's prompt has the worker use side pull requests, run the retro, and open a final pull request from its worktree branch into `main`, which the coach merges.

- `task <repo> triage <n,n,…>`: the worker triages exactly those issues with `gvt-dev:triage-issues`, sets road blocks with the installed CLI's `road-block` command, and opens the final pull request after the retro. Triage one repository per run: the script exits 64 for two.
- `task <repo> release <vX.Y.Z> [notes]`: `<vX.Y.Z>` is the last release tag, not the new one. The worker runs `gvt-dev:release-plugin`, proposes the version, and opens the final pull request after the retro. It pushes the tag and bumps the marketplace ref only after the user says yes to each, and only after the final pull request merged.

Run the script for the form, first with no `--apply`. The dry run prints the prompt and the `dispatch` command, writes no file and dispatches nothing. Show it to the coach.

```
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/dispatch-triage.mjs" --workspace "${CLAUDE_PROJECT_DIR}" <owner/name>=<n,n,…>
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/dispatch-release.mjs" --workspace "${CLAUDE_PROJECT_DIR}" <owner/name> <vX.Y.Z> [notes…]
```

On the coach's yes, run the same command with `--apply`. It writes the prompt to `${CLAUDE_PROJECT_DIR}/state/prompts/<owner>-<name>@triage.txt` (`@release.txt` for a release) and runs `dispatch --task <owner/name> <slug> --prompt-file <file>`. The script prints one line, `<repo>`, `rc=`, the status, `key=`, `shortId=` and `step=`, separated by tabs, and exits 0, 1 or 64. Report it as for `task`, and start the watch after an exit 0 (see "Watch"). Neither script is pre-approved: a rule with a wildcard for the arguments would allow `--apply` too, so each call asks the coach. Do not start another dispatch in the same turn (rule 2).

The final pull request of a triage task follows "Merge and wrap" (rule 15), when the worker reports one. When it reports that the retro approved no change, it has no final pull request: wrap the task with `wrap <task id>`.

The final pull request of a release task is not merged with `wrap-merged.mjs`, because the worker still has to push the tag and bump the marketplace ref, which are its own steps. When the user says to merge it, merge it with `merge <owner/name> <pr>` (see "Merge a side pull request"), then tell the user that the worker can go on. Wrap the task with `wrap <task id>` only after the worker reports that the tag and the marketplace ref are read back.

## wrap `<ref | task id>`

The coordinator's `wrap` command does the whole wrap-up in one call. It proves the merge, removes the worktree and the session, deletes the issue branch, and releases the claim, in that order. Each step starts only when the step before it passed. It never discards work. A rerun reads the disk first and continues from the step that is still open. A rerun is safe after any result.

For a worker dispatched with the coordinator's prompt, `wrap` comes after the finish turn (see "The finish turn") and after the final pull request merged. A side branch that the worktree checked out and that is still on the remote is reported in `otherBranches`, and `wrap` does not delete it.

After the call, the skill reports what the worker left (see "What is left") and, after `wrapped`, offers the checks of "After `wrapped`".

Before the call, tell the coach that `wrap` stops a worker session that is still running. This matters when the issue is closed but its worker still runs, and for a task, which has no issue to close.

Before the call, also run `status` in the overview form and keep the `detail` of the row for `<ref | task id>`: the row in `workers` whose `key` is the ref, or the row in `tasks` whose `key` is the task id. When the coach gave `short#N`, take the row whose `key` ends in `/<short>#N`. After the finish turn, `detail` is the worker's last message, which lists the follow-ups. `wrap` ends the session and deletes the worker's hook file, so `status` no longer shows the message afterwards. When `status` fails or has no such row, keep nothing and go on with the wrap.

`wrap` also takes a task id. A task may have no pull request, so `wrap` needs no merge proof for it: `steps.proof` is `not-required` on every outcome. The safety checks stay, and `wrap` never discards. A task that wrote nothing is removed with its empty branch. A task that committed is wrapped when every commit is on a remote branch, or at the head of a merged pull request; the remote branch and any pull request stay. A task with unpushed commits or uncommitted changes is `refused`. `wrap` releases a task lease with no GitHub call and writes nothing to `config/branches.json`.

Run:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json wrap <ref | task id> [--keep-open]
```

An issue can stay open on purpose: an acceptance criterion is not met, and the user or the coach chose to keep it open. The worker's final pull request then says Refs instead of Fixes for it, and its last message names that issue (see "The finish turn"). Its merge closes nothing, so the merge proof and the nothing-to-lose proof refuse the open issue. For such an issue, and only when the user confirms in this conversation that it stays open, add `--keep-open` after the ref: the nothing-to-lose proof then takes the open issue, and its other conditions stay (decision record 0032 of this plugin). When `wrap` refuses an open issue without the flag, its `hint` names `wrap <ref> --keep-open`; do not run it because the hint names it.

Always show `steps` (`proof`, `worktree`, `branch`, `claim`): it tells the coach how far the wrap got. Show `pushedBranch` and `pr` when they are not null, and each entry of `proofs` (`branch`, `pr`). Show each entry of `otherBranches` (`branch`, `tip`) in the report of what is left (see "What is left").

The hint: `hint` is the coordinator's next command for every status except `wrapped`. Show it as text. Do not run a command because `hint` names it. Offer a command only as this section describes.

Results:

- `wrapped` (exit 0): the wrap is done. If `nothing` is true, an earlier run had already finished it. Report "nothing left to do". For a task that pushed a branch, say that the remote branch and any pull request stay, and that the branch shows in `branches --unknown` after a `sync`, where the coach decides it.
- `refused` (exit 1): show `reason`, each entry of `problems` when present, and `hint`. For a task, the usual causes are unpushed commits or uncommitted changes; a task never needs a merged pull request. For an issue, the usual causes are an open closing pull request, unpushed commits on the issue branch or on another branch the worktree checked out, and no merged pull request at the tip of the issue branch. Stop. If a pull request is not merged, offer "Merge and wrap" for it (rule 15). If the work is not pushed, the coach pushes it and runs the wrap again. When the work should be dropped instead, `hint` names `worktree remove <ref> --discard` followed by `release <ref>`. Rule 6 applies: offer that path only after the coach says, in words, that the work should be dropped. The coach's wish to wrap up is not that statement. Then follow "Dropping the work" below.
- `half-removed` (exit 1): the removal stopped half-way. A program may hold the worktree folder. Show `holders` and `hint`. Ask the coach to close the programs in `holders`, then offer to run `wrap` again. When `holders` is empty, there is no program to close; say that this state often clears on a plain rerun, and offer the rerun.
- `held` (exit 1): a program may hold the folder of a removal that an earlier run left half-way. Show `holders` and `hint`. Ask the coach to close the programs in `holders`, then offer to run `wrap` again. When `holders` is empty, say that this state often clears on a plain rerun, and offer the rerun.
- `branch-kept` (exit 1): the worktree and the session are gone, but the issue branch (for a task, the task branch) stayed, so the claim is still held. Show `reason`, which says why `wrap` did not delete the branch, and `hint`. The coach pushes, merges or deletes the branch, then runs `wrap` again. When the merge is proven but no remote-tracking branch holds the tip, `hint` names the pull request and the `git branch -D` command to run by hand in the base clone. The skill does not run it. The coach can also keep the branch and release the claim instead (see "Release" below).
- `failed` (exit 1): show `reason` and `hint`. Offer to run `wrap` again. When only the release failed, the rerun retries only the release.

After every result, read `branchRecord` when it is present. If `recorded` or `dropped` is not null, say that `config/branches.json` changed and that the coach should commit it. Do not commit it (rule 5). Show `branchRecord.warning` when it is present. When `branchRecord` is missing, the record is not reported: show stderr, which names `config/branches.json` when the file changed. For a task, `branchRecord` is always absent, because a task writes nothing to `config/branches.json`; say nothing about the file.

After `wrapped`, when a watch is running, check whether to stop it (see "Stop the watch").

### What is left

After every `wrap` result, report what the worker left, from these keys. The skill deletes none of it (rule 17).

- The worktree: when `steps.worktree` is `half-removed`, `held`, `refused`, `failed` or `not-run`, the worktree is still there. The result above says what the coach can do.
- The issue branch: when `steps.branch` is `kept` or `not-run`, the issue branch `worktree-<name>` (for a task, the task branch) is still in the base clone.
- The checked-out branch: read `checkedOutBranch` when it is present. When it is an object with `kept` true, say that `<branch>` at `<tip>` is still in the base clone, and that the coach decides what to do with it. Say nothing when the key is null or missing. When `kept` is false, the branch is gone. When `kept` is null, the removal did not run, and the branch is in the worktree reported above.
- The other branches: each entry of `otherBranches` (`branch`, `tip`) is a branch that the worktree checked out besides the issue branch, such as a side branch. `wrap` does not delete it, so its local copy stays in the base clone.
- The remote: `wrap` deletes no remote branch. The issue branch on the remote (`pushedBranch`) and each branch of `otherBranches` that was pushed stay there, unless GitHub deleted them when their pull requests merged.

When none of the first four shows anything, say that the worker left no worktree and no local branch.

When the report names an `otherBranches` entry or a kept checked-out branch, tell the coach how to delete one by hand safely: first prove that its work is in the default branch. The merge commit of its side pull request must be an ancestor of the head of the merged final pull request (`git merge-base --is-ancestor <side merge commit> <final head>`, exit 0). A content diff of the side branch against the default branch is not that proof, because later pull requests change the same lines. Run the check and the delete as two commands, so that a failed check stops the delete. The skill runs neither.

### After `wrapped`

After a `wrapped` result, run these steps in order. Each one waits for the coach's answer before the next.

#### 1. Branches on the remote

The names are `pushedBranch` when it is not null, and each `branch` of `otherBranches`. Leave out a name that holds any character other than letters, digits, `-`, `_`, `.` and `/`, and show it to the coach instead. When no name is left, skip this step.

Offer to check which of these branches are still on the remote. With a yes, run one read in the base clone of the repository of `<ref>` (the part before `#`, or before `@` for a task id), with one `refs/heads/<branch>` argument for each name:

```
git -C "${CLAUDE_PROJECT_DIR}/repos/<owner>/<name>" ls-remote --heads origin refs/heads/<branch> [refs/heads/<branch> ...]
```

Each line of the output is a branch still on the remote. A name with no line is gone. Report both lists. When the command exits with any code other than 0, show stderr. The skill deletes no remote branch (rule 17).

#### 2. Follow-ups

Take the follow-ups from the `detail` kept before the call. In the finish turn, the worker lists them (see "The finish turn"). Show the list. When the message lists none, say so. When no `detail` was kept (`status` failed, it had no row, or `nothing` is true), say that the skill could not read the worker's last message, and ask the coach whether there are follow-ups to file. With no follow-up, skip the rest of this step.

For each follow-up, one at a time:

1. Propose the repository, a title and a body. The repository is the one of `<ref>`, unless the follow-up names another managed repository or the coach names one. The body describes the follow-up and ends with `Follow-up of <ref>.`
2. Ask the coach to file it, change it or skip it. File it only on a yes for this follow-up (rule 16).
3. Write the title, on one line, to `${CLAUDE_PROJECT_DIR}/state/prompts/follow-up-title.txt` and the body to `${CLAUDE_PROJECT_DIR}/state/prompts/follow-up-body.txt`, with the Write tool (read each file first when it exists). Then run the command below. The title reaches `gh` through a command substitution inside double quotes, which the shell does not expand again, so neither text needs quoting:

```
gh issue create --repo <owner/name> --title "$(cat "${CLAUDE_PROJECT_DIR}/state/prompts/follow-up-title.txt")" --body-file "${CLAUDE_PROJECT_DIR}/state/prompts/follow-up-body.txt"
```

4. On exit 0, show the URL of the new issue that `gh` prints. Say that the issue has no triaged label, so it is not ready until it is triaged. On any other exit, show stderr. Then go on to the next follow-up.

#### 3. The main checkout

Read `workspaceUpdate` of the `wrap` result. The coordinator reports it on `wrapped`: it fetched the default branch in the main checkout, the folder `${CLAUDE_PROJECT_DIR}`, and compared it with the checkout's HEAD.

- `null`: the merge did not land in the workspace's own repository. Skip this step.
- `status` `current`: the main checkout holds the merge. Say nothing and skip this step.
- `status` `unknown`: show `reason`. Say that the skill cannot tell whether the main checkout needs a pull, and that the coach can pull it by hand. Skip the rest of this step.
- Not reported (an older CLI): when the repository of `<ref>` is `coach.workspaceRepo`, offer the pull as below without a count. Otherwise skip this step.
- `status` `behind`: say that the main checkout, on `branch` (a detached HEAD when it is null), is `behind` commits behind `origin/<defaultBranch>`, and offer the pull.

Offer to pull the main checkout. Offer it before the coach commits `config/branches.json`: once `origin` has moved, a local commit on the old tip makes a fast-forward impossible. With a yes (rule 16):

1. Read the branch of the main checkout and the default branch of the workspace's repository:

```
git -C "${CLAUDE_PROJECT_DIR}" branch --show-current
gh repo view <coach.workspaceRepo> --json defaultBranchRef --jq .defaultBranchRef.name
```

2. When either command fails, show stderr and do not pull. When the two names differ, say that the main checkout is on `<branch>`, not on the default branch, and do not pull. The coach switches it.
3. Otherwise run:

```
git -C "${CLAUDE_PROJECT_DIR}" pull --ff-only
```

On exit 0, show the last line of the output. On any other exit, show stderr and stop: the coach resolves it. Git stops before it overwrites an uncommitted change, so a changed `config/branches.json` is not lost.

### Dropping the work

Run this only after the coach has said, in words, that the work should be dropped. For a task, `<ref>` is the task id. Run the two commands in order:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json worktree remove --discard <ref>
```

Read the `worktree remove` result:

- `removed`: go on to "Release". Read `branchRecord` as above.
- Any other status (`refused`, `half-removed`, `branch-kept` or `failed`): show `reason`, each entry of `problems` when present, `holders` and `hint` when present. Read `branchRecord` as above. Stop. Do not release.

### Release

Run this after `worktree remove --discard` returned `removed`, or when the coach chose to keep the branch after `branch-kept`:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json release <ref>
```

- `released`: the wrap is done. When a watch is running, check whether to stop it (see "Stop the watch").
- `none` (exit 1): the claim is already gone. Report "already released". Do not retry.
- For a task id, the lease goes straight to `released`, with no GitHub call.
- Another failure (exit 1): report `reason`. Then run `status` and report the `lease.state` of that worker from it (from `tasks` for a task id). Say that the coach can run `release` again. The coordinator's `expire` command also retries a release. It is not part of this skill, so the coach runs it outside the skill.

## Merge and wrap

Run this when the user says, in this conversation, to merge a worker's final pull request and wrap the worker (rule 15): `wrap <ref | task id> <pr>`. The script `wrap-merged.mjs` merges the pull request and then runs the coordinator's `wrap` for the worker (see `wrap`). It takes one pair of a ref or task id and a pull request number for each worker, and at most one pair for each repository in one run. It exits 64 when two pairs name one repository, because a merge into `main` can deploy and the next final pull request of that repository then conflicts. The user can name pairs for other repositories in the same call.

1. Check the retro. The worker's last message (`detail` of its `status` row) says that the retro is done: its side pull request merged, or the user approved no proposal. When it does not, say so and ask the user whether to go on. The finish turn comes after the retro (see "The finish turn").
2. Run the dry run, with no `--apply`. It writes nothing:

```
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/wrap-merged.mjs" --workspace "${CLAUDE_PROJECT_DIR}" [--wait <min>] [--keep-open] <ref | task id> <pr> [<ref | task id> <pr> …]
```

   `--keep-open` runs `wrap <ref> --keep-open` for every pair, so give it only in a run whose pairs are all issues that stay open, as `wrap` describes. With a task id it exits 64.

   For each pair the script prints `== <ref> (PR <repo>#<pr>)` and reads `status --json` for the worktree's `path`. It checks that the pull request is open (or already merged) into the default branch, that its head is the worktree's branch (or `integration/<that branch>`), that the worktree has that branch checked out at the pull request's head commit, and that the worktree has no changes. It lists the worktree's local side branches (see "Local side branches that block `wrap`"). It reads the checks and goes on only when every check passed or was skipped. A dry run ends each pair with `dry run: would squash-merge, then run wrap`, and the output ends with `DONE`.
3. Show the output. A line `STOP: <ref>: <reason>` means that the script stopped that pair at its first failed step and went on to the next pair. Nothing was merged for it, except when the reason says that the merge happened and `wrap` was not run (the pull request could not be read back): then read the pull request by hand with `gh pr view`. A failed check, no check, or a pending check is a STOP too, and `--wait <min>` makes the script read the checks again every 30 seconds while they are pending. The worktree mismatch is the usual STOP: the worktree is not at the pull request's head, or it has changes. Fix that by hand, with `git -C <worktree path>` (a `status`, a `fetch` and a fast-forward `merge --ff-only`, or a commit or a push by the user), only when the user says to, then run the dry run again. The script writes to no worktree.
4. When every pair is clean, ask the user to confirm that these pull requests merge now. On a yes for each pull request, run the same command with `--apply`. The script squash-merges at the head commit it checked, reads the pull request back, and runs `wrap <ref> --json`. It runs `wrap` once more when the result is `half-removed` with no holder, `held` with no holder (after 60 seconds), or a claim read that failed with "unexpected end of JSON input". It deletes no branch and writes no backup branch.
5. Read the result of each pair: `wrap rc=<n> status=<status>`, the `reason`, `hint` and `steps`, `holders` and `removalAttempts`. Report them as for `wrap`: a status other than `wrapped` has its own handling there. A `holders` list names the programs that hold the worktree folder: ask the user to close them, then run `wrap` again by hand (see `wrap`). `removalAttempts` is the number of removal attempts, 1 to 3, and is `-` when the result has none. The script exits 0 when every pair wrapped, and 1 on any STOP or any status other than `wrapped`. After `wrapped`, run "After `wrapped`" and check whether to stop the watch (see "Stop the watch").

### Merge a side pull request

Run this only when the user asks for one named side pull request (rule 15) as `merge <owner/name> <pr>`. Otherwise the user merges it on GitHub, and that merge is the approval. The script `merge-when-green.mjs` squash-merges any pull request that the user names, at its head commit, and only when every check passed or was skipped. It deletes no branch.

```
node "${CLAUDE_PLUGIN_ROOT}/skills/coach/scripts/merge-when-green.mjs" <owner/name> <pr> [--wait <min>] [--apply]
```

1. Run it with no `--apply`. It prints one `  <bucket>\t<name>` line for each check, then a line that starts with `#<pr>:`. It refuses on a failed check, on no check, and on a check still pending (`--wait <min>` reads the checks again every 30 seconds, but only with `--apply`; a dry run reads them once). Without `--apply` it merges nothing.
2. When the verdict allows the merge, ask the user to confirm, then run it with `--apply`. Exit 0 is merged, already merged, or a dry run that would merge. Exit 1 is a refusal or a failure: show the output. Exit 64 is a usage error.
3. After a merge of a worker's side pull request, send the merge notice only when the user says that it merged (see "The merge notice" and rule 19).

### Resume after a pause

Each script reads live state on every run (rule 7), so a run after a pause, a crash or a new conversation is safe. Run the dry run of "Merge and wrap" again. A pair whose pull request already merged prints `already MERGED; dry run: would run wrap`, and a `--apply` run then only wraps. A pair that the earlier run wrapped has no worker row, so the script prints `STOP: <ref>: no status row with a worktree path`: the worker is gone. In a new conversation, the user's earlier word does not carry over (rule 15): ask again before `--apply`.

### Local side branches that block `wrap`

`wrap` refuses a worktree whose local side branch has commits on no remote branch (see `wrap`). GitHub deletes a side branch on the remote when its pull request merges, but the local copy in the worktree stays. The dry run lists, for each local branch that the worktree checked out besides its current branch, `side branch <name>@<tip>:` and one of:

- `merged PR #<n> EQUAL`: a merged pull request has this branch's tip as its head. The work is merged.
- `merged PR #<n> head <sha> DIFFERENT`: a merged pull request of that branch has another head. The branch has commits that the pull request did not hold.
- `no merged PR`: no merged pull request was found for the branch.

Show the lines. For each `EQUAL` branch, show the user the command to delete the local branch by hand:

```
git -C <worktree path> branch -D <branch>
```

Do not show that command for a `DIFFERENT` branch or a `no merged PR` branch: say what the line shows and let the user decide. The skill shows the comparison and the command and runs neither. It deletes no branch (rule 17). The workspace's own `clean-branches.mjs` is not shipped with this plugin: rule 17 stays, and the deletion of a branch is for the issue that owns it.

## Exit codes

Every command uses the same codes. The table says what the skill does for each one. A code that the table does not list for a command is not expected for it; treat it as a failure and show stderr.

| Command | 0 | 1 | 2 | 64 | 75 |
|---|---|---|---|---|---|
| `check-config` | Valid. Read `coach`. | Not expected. Preflight failed. | Invalid configuration. Preflight failed. | An argument was given. Preflight failed. | Not used. |
| `sync` | Go on. | Some repos failed. List `errors`. Go on. | Invalid config or overlay. Stop. | Wrong argument. Stop. | Rate limit. Give `stopped.resetAt`. Never read as "no issues". |
| `status` | Complete view. | Agents list unreadable (`agents.ok` false): show the view and say liveness and lease refresh did not run. Or the claims database has another schema version: stop. | Invalid config. Stop. | Wrong argument. Stop. | Not used. |
| `ready` | Show the groups, or with `--class` the list. | Claims database has another schema version. Groups or list missing. | Invalid config. Stop. | Wrong argument, an unknown class included. Stop. | Not used. |
| `class` | `changed` or `noop`. Report. | `refused` (a closed issue, a project with no Iteration field, or `now` or `next` when the project has no current or no next iteration) or `failed`. Show `reason`. If stdout holds no JSON, show stderr and stop. | Invalid config, or a repository with no `project`. Stop. | Unknown class, bad ref or a task id. Ask for another. | Not used. |
| `why` | Show `ready` and `reasons`. | Issue is not in the cache. Suggest `sync`. | Invalid config. Stop. | Bad ref or unknown repo. Ask for another. | Not used. |
| `dispatch` | `created`, `noop` or an adopted live session. Report. | Refused (a refused trust path included), failed, rolled back, or an adopted session that is not live. Report `reasons`, `step`, `reason`, `rollback`. If stdout holds no JSON, show stderr and stop. | `claimAccount` not set, or invalid config. Stop. | Wrong arguments: a bad flag, a prompt file that cannot be read or is empty, an ownership list on more than one line, or a group key that is not known. Fix the call. | Not used. |
| `dispatch --task` | `created`, `noop` or an adopted live session. Report. | Refused (`task-active` included), failed, rolled back, or an adopted session that is not live. Report `step`, `reason`, `rollback`. If stdout holds no JSON, show stderr and stop. | Invalid config. Stop. | Usage error: a missing or bad slug, a slug that is too long, an unknown repository, or a prompt file that cannot be read or is empty. Ask for another. | Not used. |
| `release` | Released. | `none` (no claim, so already released) or the GitHub update failed. Report. Retry only after a failure. | Invalid config. Stop. | Wrong ref. Ask for another. | Not used. |
| `wrap` | `wrapped`. Report. | `refused`, `half-removed`, `held`, `branch-kept` or `failed`. Follow the `wrap` results. | Invalid config. Stop. | Wrong arguments. Stop. | Not used. |
| `worktree remove` | `removed`. Go on. | `refused`, `half-removed`, `branch-kept` or `failed`. Report and stop. | Invalid config. Stop. | Wrong arguments. Stop. | Not used. |
| `watch` | The run ended. Read `watch-end`, also when the agents list could not be read. | Claims database has another schema version. Start no new watch. | Invalid config. Start no new watch. | Wrong argument. Start no new watch. | Not used. |

## The contract

This skill was written for `coach.contract: 2`. The preflight refuses any other number. The canonical list of keys is `wiki/coordinator/coach-skill-contract.md` in the repository of this plugin, next to the CLI's source. A test there compares the table below with the keys that page says the skill reads. The skill reads only these keys. A key that is missing from the output means "not reported". Report it that way. Do not read it as an empty value.

| Command | Keys read |
|---|---|
| `check-config` | `coach.contract`, `coach.workspaceRepo` |
| `sync` | `errors`, `stopped.reason`, `stopped.resetAt` |
| `status` | `agents.ok`, `agents.error`, `workers[].key`, `state`, `reason`, `detail`, `worktree`, `session.agentsState`, `session.shortId`, `lease.state`, `path`, `issue.title`, `issue.state`, `issue.closingPrs`, `tasks[].key`, `tasks[].state`, `tasks[].reason`, `tasks[].detail`, `tasks[].worktree`, `tasks[].lease.state`, `tasks[].path`, `tasks[].session.agentsState`, `tasks[].session.shortId` |
| `watch` | `event`, `key`, `reason`, `detail`, `since`, `cursor`, `polls`, `agentsErrors` |
| `ready` | `ready[].key`, `ready[].title`, `untriaged[].repo`, `untriaged[].count`, `untriaged[].keys`, `untriaged[].onlyReason`, `now[].key`, `now[].title`, `now[].ready`, `now[].reasons`, `next[].repo`, `next[].count`, `issues[].key`, `issues[].title`, `issues[].ready` |
| `class` | `status`, `class`, `previous`, `reason` |
| `why` | `ready`, `reasons` |
| `dispatch` | `status`, `key`, `step`, `claim`, `rollback`, `reasons`, `reason`, `shortId`, `path` |
| `wrap` | `status`, `steps`, `problems`, `reason`, `holders`, `hint`, `pushedBranch`, `pr`, `proofs`, `otherBranches`, `checkedOutBranch`, `nothing`, `branchRecord`, `removalAttempts`, `workspaceUpdate` |
| `worktree remove` | `status`, `problems`, `reason`, `holders`, `hint`, `pushedBranch`, `pr`, `proofs`, `branchRecord`, `nothing` |
| `release` | `status`, `reason` |

The `dispatch` row covers both forms, `dispatch <ref>` and `dispatch --task`.
