---
name: factory-local
description: Serial, unattended delivery of a batch of tickets (keys, URLs, or a query such as "all tickets in Ready to start") through Compound Engineering's `/lfg mode:local-only`, one clean subagent per ticket, onto one local factory branch, with an untracked ledger of tradeoffs, leftover findings, and action items. Never pushes, opens PRs, or writes to the ticket system. Use on "/cortex-ce:factory-local", "run the factory on these tickets", "ship these tickets unattended", "work through the Ready to start column overnight", "lfg all of these one by one", "implement these Jira tickets back to back", or any request to implement several tickets back to back without supervision.
argument-hint: "[-q|--quiet] [-p<N>] <ticket refs | ticket query>"
---

# Factory Local

One command takes a batch of tickets to local commits while nobody watches. The session that runs this skill is the orchestrator: it plans the run, starts one clean worker per ticket, checks each result against git, and keeps the ledger. The workers do the engineering through Compound Engineering's `lfg`.

The user comes back to a branch where every ticket either landed or was cleanly set aside, plus a ledger that tells them what to review before any PR opens. Every rule below protects one of those two things.

## Rules

1. **One ticket at a time.** Never run workers in parallel and never fork this session. Each worker gets a fresh context and the shared branch, so two at once would collide on it.
2. **Local only.** No push, pull request, PR watching, or new branch beyond the factory branch. Delivery is the user's call after they read the ledger.
3. **The ticket system is read-only.** Status changes and comments are suggestions at close-out, applied only after the user's explicit yes, because they change a system other people rely on.
4. **Git is the truth.** A worker's report is a claim. The commit range, branch, and tree state come from git (step 6), never from the report alone.
5. **Every commit left on the branch is shippable.** A ticket that fails is quarantined (step 6), never left half-done on the branch.
6. **Severity belongs to CE.** `lfg` decides what to fix. `-p<N>` only filters which leftover findings reach the ledger.

## 1. Parse the arguments

From the arguments take `-q` or `--quiet` (plain words such as "don't ask, just run" count the same) and `-p<N>` with N from 0 to 3 (default 3: report P0 through P3). Any other `-p` value → stop and name the flag. Everything else is the ticket request: references (keys, URLs, `#123`) or a natural-language query. With no ticket request at all, say there is nothing to do and stop.

## 2. Preflight

Stop with the reason, before touching git, when any of these fails:

- **lfg is available.** `compound-engineering:lfg` is in your skill list. Otherwise ask the user to install Compound Engineering 3.40 or later (the first release with `mode:local-only`): `claude plugin install compound-engineering@compound-engineering-plugin`.
- **A ticket tool is reachable.** Find the tool for the tracker the request implies: an MCP server (Jira, Linear, GitHub), or a CLI such as `gh`. Look for deferred tools before deciding none exists.
- **The tree is clean.** `git status --porcelain` prints nothing. A worker's commits and the quarantine reset would otherwise mix with the user's own edits.
- **The ledger root is valid.** Read `docs_root` from `<repo root>/.compound-engineering/config.yaml`; unset means `docs`. It must resolve to a path inside the repo, not the repo root and not under `.git/`; it need not exist yet. Otherwise stop and name the value.
- **No run was interrupted.** If a ledger under `<docs_root>/factory-runs/` has a `running` row, report its branch and pre-ticket SHA and stop. The user decides whether to reset to that SHA or keep the work before a new run starts.

Workers run CE's own review teams two levels below this session. If the user has set `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` below 3, warn that lfg's reviews may not start.

## 3. Intake

1. Resolve the request into tickets with the ticket tool. For each, read the key, title, status, URL, acceptance criteria, and the blocker or dependency links the tracker records. Take an order the user states in the request as extra dependencies. Infer nothing else.
2. Drop duplicate references to the same ticket. No tickets left → say there is nothing to do and stop.
3. Order the tickets: blockers inside the batch first, otherwise the request's order. A blocker cycle → name the tickets in it and stop.
4. Mark ⚠️ on a ticket with no acceptance criteria, or with a blocker outside the batch that the tracker does not show as done. Both make an unattended run likely to build the wrong thing.

## 4. Plan the run and confirm

- **Base.** `origin/develop` when `git ls-remote --heads origin develop` finds it, otherwise the remote default branch: the name after `ref: refs/heads/` in `git ls-remote --symref origin HEAD`. Use the bare branch name (`main`), not `origin/main`. With no remote, stop: the base must be fresh.
- **Name.** `factory/<YYYYMMDD>-<adjective>-<word>`, for example `factory/20261209-serene-tardis`. Get the `<adjective>-<word>` suffix from `bash "${CLAUDE_SKILL_DIR}/scripts/pick-word.sh"`. If a local branch or ledger with that name already exists, pick again. The run name is the branch name without `factory/`.
- **Show the plan:** the branch name, the base, the ledger path, and a table of tickets in run order (position, key, title, blockers, ⚠️ with its reason).

Without `--quiet`, wait for the user's explicit go-ahead and apply their changes (drop a ticket, keep a ⚠️ one). With `--quiet`, drop every ⚠️ ticket as `skipped` with its reason and continue without waiting.

## 5. Create the branch and the ledger

1. `git fetch origin <base branch>`. A failed fetch → stop. Record `git rev-parse origin/<base branch>` as the base SHA for the ledger header.
2. Create and switch to the factory branch from `origin/<base branch>`. Confirm that `git branch --show-current` prints `factory/<run name>`; otherwise stop. CE skills create their own branch when they find themselves on the default branch, which would split the run.
3. Append `/<docs_root>/factory-runs/<run name>.md` (repo-relative, leading `/`) to the exclude file that `git rev-parse --git-path info/exclude` names, creating its directory if missing. In a linked worktree `.git` is a file, so never write to `.git/info/exclude` directly. This keeps lfg's commits and the quarantine stash away from the ledger.
4. Create `<docs_root>/factory-runs/` if missing and write the ledger at `<docs_root>/factory-runs/<run name>.md` from [references/ledger.md](references/ledger.md).

## 6. Run the line

Create one task per ticket with your task tool when the harness has one. Then take the tickets in order:

1. **Skip a blocked ticket.** A blocker that ended `failed` or `skipped` makes this ticket `skipped`, with that blocker named. `landed-needs-decision` does not block.
2. **Record the start.** `pre` = `git rev-parse HEAD`. Set the ledger row to `running` with `pre`.
3. **Start one worker.** Spawn a fresh `general-purpose` subagent, not a fork, with the brief from [references/worker.md](references/worker.md) filled in for this ticket. Leave the model unset so it inherits this session's model. Wait for it to finish.
4. **Check against git.**
   - The current branch is still the factory branch: `git branch --show-current` prints it. Empty output means a detached HEAD, which fails.
   - `pre` is an ancestor of `HEAD`: `git merge-base --is-ancestor <pre> HEAD`.
   - The tree is clean: `git status --porcelain` prints nothing.
   - The commits are `git rev-list --reverse <pre>..HEAD`.
   - The report has a parseable `yaml` block with every required field.
5. **Decide the status.**
   - `landed`: every check passes, the report says `landed`, there is at least one commit, no action items, and no residual P0 through P<N>.
   - `landed-needs-decision`: the same, but with action items or any residual P0 through P<N>. Filter the residuals yourself; a worker may not have.
   - `skipped`: every check passes and the report says `landed`, but there are no new commits. Record "no changes needed" or the report's explanation.
   - `failed`: anything else. That covers a report saying `failed`, a missing or broken report, a moved branch, a lost ancestor, or a dirty tree.
6. **Quarantine a failed ticket.** Sanitize the key for ref names (keep `A-Z a-z 0-9 . _ -`, replace the rest with `-`).
   1. If a merge, rebase, or cherry-pick is in progress (`MERGE_HEAD`, `rebase-merge`, `rebase-apply`, or `CHERRY_PICK_HEAD` exists under `git rev-parse --git-path`), abort it and note that in the ledger. A stash cannot run in the middle of one.
   2. If the tree is dirty, run `git stash push -u -m "factory <run name>: <KEY> (uncommitted)"`. Use only the sanitized key: a ticket title can carry quotes or `$` into the shell.
   3. Save every tip that moved. If `factory/<run name>` differs from `pre`, run `git update-ref refs/factory/<run name>/<KEY> factory/<run name>`. If HEAD is detached or on another branch and differs from `pre`, run `git update-ref refs/factory/<run name>/<KEY>-head HEAD`, and name that branch in the ledger. Leave the branch itself alone.
   4. `git switch factory/<run name>`, then `git reset --hard <pre>`.

   The commits and edits stay recoverable. Write their restore commands in the shape the ledger template shows.

7. **Record the result.** Update the row and append the ticket's section to the ledger: the commit range, tradeoffs, residuals filtered by `-p<N>`, action items, learnings, suggested status, and for a failure the stop reason plus restore commands. Mark the task done.

## 7. Close out

Finish the ledger (step 4 of its write points). Then show:

1. **A summary table:** ticket, title, status, commit range, and residual and action-item counts.
2. **What needs the user.** Each action item and each P0 or P1 residual, with its ticket. Point to the ledger for the rest.
3. **Advice:** when the ledger has action items, residuals, or failures, read it before opening any PR.
4. **Offers**, recommended one first:
   - Open draft stacked PRs, one layer per landed ticket, cut at the ledger's commit ranges (recommended). The alternative is one PR for the whole branch.
   - Apply the suggested ticket status changes, one per ticket, taken from each report's `suggested_ticket_status`.
   - Commit the ledger, and remove its line from the exclude file.

Do none of the offers without the user's explicit yes in this session: PRs and ticket updates touch shared systems.
