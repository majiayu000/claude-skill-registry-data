---
name: worktree-isolation
description: "Give every change its own git worktree, never edit main. Triggers: git worktree, 改代码前先建 worktree, 并行做两个版本, 改共享仓库, 被隔离闸拒绝, 合并后清理 worktree 和分支."
---

# Worktree Isolation

A request to start over (redo from scratch, 推倒重来) goes to `product-rd-workflow` first; it comes back here for the worktree.

## The idea

The main checkout is a **clean baseline and integration point. Nobody develops there.** Each iteration or task gets **its own worktree**, so two parallel iterations never touch the main checkout or overwrite each other.

**Never develop on main.** Create a branch and a worktree before you change anything, even one line. This holds for one person working alone, for concurrent work, and for skill repositories. Worktrees are cheap, so there are no exceptions; concurrent work only makes breaking the rule costlier.

**A worktree isolates git state, not what lives outside the repository.** Parallel lanes cannot clobber each other's tracked files, index or branches. They still share everything else:

- **Services and ports**: test databases, message queues and caches on the same machine, listening ports such as `:3000`, docker compose project names and volumes.
- **Files**: a shared `.env`; a mutable `node_modules`, `.venv`, build output or generated directory used by several worktrees; fixed `/tmp` paths.
- **Machine-wide configuration and credentials**: tool configuration and auth profiles under `$HOME`, `KUBECONFIG`, the current gcloud or kubectl context, cloud and registry credentials, `~/.npmrc`, browser and device profiles. A switched context can send another lane's migration, deployment or install to the wrong target, so here the damage goes beyond data to **permissions and targets**.

When two worktrees run `pytest`, a migration, a dev server or a deployment at the same time, one lane's migration or fixture reset can wipe the other's data, a port can already be taken, caches can mix, or a command can reach the wrong cluster. So before working in parallel, give each lane its own:

- database, schema or namespace; ports; compose project and volumes;
- **mutable** dependency install, build and output directories;
- `KUBECONFIG` or configuration profile, passing the context explicitly instead of relying on the global current one.

For what stays shared:

- Caches that are safe to share (content-addressed or read-only, such as the pnpm store or the Go module cache) can stay shared. For cargo, only the cache of dependency archives (`.crate` files) is safe to share, **never** the config, credentials, `bin`, crate index or `target` under `$CARGO_HOME`. Separate only what concurrent writes can corrupt.
- **When a shared surface cannot be isolated, do that part of the work one lane at a time**, as `multi-agent-delegation` says for shared state, migrations and generated files.

One person working on one lane at a time rarely hits this, but dirty data in a shared database or a leftover global context can still leak from one lane into the next; reset them when needed.

**Never rely on the current directory.** With several worktrees, the harness can silently reset the shell's cwd **between two tool calls**, often with an echo like `Shell cwd was reset to <path>`. What gets reset is the directory you reached with `cd`. A working context set by the host's own `EnterWorktree` or `--worktree` is not affected, and `git -C` is still a useful second safeguard there. So whenever an operation **has to land in one particular checkout**, name the checkout:

- **Git changes** (`add`, `commit`, `merge`, `branch` and so on): always `git -C "<abs-worktree-path>" …`. `-C` runs git as if started in that directory and resolves pathspecs from it, so pair it with absolute file paths.
- **File writes**: absolute paths. The host's own Write and Edit already require them.
- **Commands that need a working directory**: one single `cd <abs> && <cmd>`, which sets the directory **at the moment of the call**; never assume it survives until the next call. This covers `pytest`, builds and dev servers inside a worktree, and this skill's own commands that depend on cwd: `worktree-status.sh` in Step 0, and `git worktree remove/prune` and `worktree-sweep.sh`, which cleanup runs from the main checkout.

Checking the cwd first is not enough, because it can be reset after the check. A bare `git commit` or a relative path then lands wherever the cwd points, usually the main checkout, and puts the commit on **the wrong branch**. That surfaces only at the `ff-only` merge; it is the wrong-branch merge described under "The merge direction must be readable" in the cleanup section. A command that lands in a non-git directory or an empty index fails loudly. The dangerous case is an `add` and `commit` that both succeed silently in the main checkout. A path that is reused after its worktree was deleted breaks the cwd in the same way (cleanup section, "The path of a deleted worktree is dead").

## Step 0: check yourself first (the first step of every implementation task; the agent does it unprompted)

Run the read-only check:

```bash
bash skills/worktree-isolation/scripts/worktree-status.sh --slug <task-slug>
```

- Edit only when the result is `SAFE` and the default or base branch has been confirmed. On `UNSAFE`, do not edit: create a feature worktree with the `git worktree add -b ...` command the script prints, then move into it. If the script says `default/base branch not confirmed`, pass `--base <ref>` explicitly, or confirm the default branch with the manual check below.
- Add `--json` for a machine-readable gate and `--base <ref>` for a fixed baseline. The script only reads: it never creates, deletes or checks out anything, or changes git state.
- `.work/worktrees/<slug>` is the **default and recommended path for a new lane**, with the lane's local metadata in `.work/lanes/<slug>.json`. It is not a safety condition. An existing worktree elsewhere is still `SAFE` when it meets the hard conditions: an independent worktree, a named feature branch, not a submodule, not detached, a clean tree, a confirmed baseline. The script then only prints a non-blocking warning that suggests `.work/worktrees` for new lanes. This skill does not use a `.slim/worktrees/` directory and does not require `.slim/worktrees.json`.
- `.work/` is a local working directory that `.gitignore` should ignore. If the repository does not ignore it, put the worktree beside the repository (`../<repo>-<slug>`), or leave `.work/` untracked when the host allows writes only inside the repository. Do not write `.git/info/exclude`: hosts that protect `.git` refuse it together with the rest of the command. The script only prints the suggested path, the metadata path and a metadata snippet (or exposes them as JSON). It writes no metadata; you create the worktree by copying the `git worktree add -b ...` command it prints.

When the script is not available, check by hand:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
# Rule out a submodule:
SUPER=$(git rev-parse --show-superproject-working-tree 2>/dev/null)
BRANCH=$(git symbolic-ref --quiet --short HEAD 2>/dev/null)   # current branch
```

- `GIT_DIR != GIT_COMMON`, not a submodule, **and `BRANCH` is a named feature branch (not empty, not main or the default branch, not detached)** → you are on a feature branch in an independent worktree. Go ahead.
- Otherwise (you are in the main checkout, **or in a worktree that is still on main or the default branch, or detached**) → create a **feature branch and a worktree** for this task before you start. Being in a worktree is not enough: with main checked out you are still developing on main, and detached does not qualify either.
  ```bash
  PRIMARY_ROOT=$(cd "$(dirname "$(git rev-parse --git-common-dir)")" 2>/dev/null && pwd -P)
  git worktree add -b <iter-or-feature-name> "$PRIMARY_ROOT/.work/worktrees/<iter>" <base>
  cd "$PRIMARY_ROOT/.work/worktrees/<iter>"
  ```
  Derive the branch name and path from the task itself (iteration number, feature name). In Claude Code the native `--worktree` or `EnterWorktree` works too. This `cd` only places your **first action**. **Do not count on it surviving until the next tool call**; later git changes still name the checkout with `git -C "<abs-worktree-path>"`.
- **The same path in two checkouts is two different files.** In a worktree you have just entered, treat every file as unread until this session has read it **at its path in this worktree**. Never edit from memory of another checkout or an earlier session; read this worktree's copy first.
  - A host with a read-before-edit gate refuses the edit, and retrying only burns turns. A host without one is riskier, because the edit may be based on old content.
  - Take edit anchors such as `old_string` from **the target region as you have just read it**. Having read another part of the file does not vouch for the bytes of this region, and layout guessed from a grep or a summary does not count; a file-level read gate cannot catch that mismatch.
  - Read the target region again when the file was rewritten after you read it (rebase, formatter, codegen, a concurrent process), or when the session resumes after an interruption or sleep, during which the path may have been deleted and recreated (cleanup section: reusing a path does not preserve its identity).
  - When the identity of the worktree itself is in doubt, verify that before reading: `git branch --show-current` must equal this task's feature branch. If it does not, the worktree is a different one; stop and start again from Step 0.
  - An old anchor that still matches is the most dangerous case. It writes a change based on the old version into new content, or even into a worktree another task has recreated at the same path.

## Two iterations in parallel (driven by agents, no human involved)

```
Main checkout = clean baseline (nobody develops in it)
Iteration A → session A: Step 0 → worktree-A (branch iterA) → work there
Iteration B → session B or background: Step 0 or bgIsolation → worktree-B (branch iterB) → work there
```
The harness isolates background and secondary sessions by default through `worktree.bgIsolation`, which forces them into a worktree.

## When the isolation guard refuses an edit

A PreToolUse guard refuses the edit and names the command to go on: create a worktree, or switch the worktree you are in to a feature branch. **Run it and make the change there**; nobody has to be asked.

The guard refuses edits in every main checkout, whatever its branch, and in a worktree that has the default branch checked out. It lets through only what a worktree cannot serve: a repository without a first commit, a file git ignores, a file with an unresolved merge conflict in that checkout, and personal configuration kept in git (the home directory itself, one of its dot-directories, or a repository directly under `~/.config`); in a main checkout with a `.worktree-only` marker or another live worktree, not even those; in a worktree on the default branch, only the ignored and the conflicted file. Create a worktree in a command of its own before writing to it. It also refuses a shell command when it can read from it which source file is written; other shell writes pass unseen and break the same rule. Do not reword a command to get past a refusal.

## Push, merge and cleanup: read the reference when you get there

These steps come after the work has started, so each has its own reference in the same directory; Step 0 does not need them. When another part of this skill, the always-on layer or a merge hook mentions the "cleanup section" or the canonical "Merge protocol", they are both in `references/merge-and-teardown.md`.

| When | Read first | What you must do (recipes, commands and exact criteria are only in the reference) |
| --- | --- | --- |
| Before a push, before creating or updating an MR/PR, before a merge | `references/pre-merge-landing-checks.md`; before setting remove-source-branch, "Remote branches" in `references/merge-and-teardown.md` | Make sure that what you land contains every intended change. Uncommitted work in the worktree and an unpushed local tip are both omissions; compare the head SHA of the ref that will really be merged with the tip you expect, and do not trust `@{u}` alone. Update a branch that is behind its target before merging. A branch that is pushed or has an MR/PR takes the target in by merge or by the platform's update; do not rebase it without thinking. After the merge, read the full diff of the collision set; `--stat` is not enough. When creating the MR/PR, set remove-source-branch by purpose: only for a temporary source branch created for this delivery that nobody uses after the merge. Never set it for a branch that stays in use, such as `dev` in dev→main, and never judge by the name |
| Before performing or reporting any merge, platform merges included | "Merge protocol" in `references/merge-and-teardown.md` | Judge authorization by the user's goal; an MR/PR is not authorization. No auto-merge, merge queue or `--admin`, and no direct push to the default branch. The direction, source → target, must be readable. Item 3 of the protocol covers how to run the command: merge immediately, as a one-off command, name the MR/PR explicitly, preferably pass the head SHA as a guard, and take flags from the local `--help` |
| Cleaning up a worktree or branch after integration | The cleanup section of `references/merge-and-teardown.md` | Delete only after confirming the integration: for the default branch, look for the platform's record that the MR/PR was merged at the current head SHA, and keep the branch when a squash merge leaves no ancestry to test. Before deleting any worktree directory, run `git -C <path> status --ignored -s`; it must exit 0, and outputs that are costly to recreate are rescued first. No `--force` on `git worktree remove`, and `git branch -d`, not `-D`. Keep the default branch and any branch still used after the merge, judged by use and not by name. Keep the local tree and branch while another session or process uses the tree or an external effect is unfinished. This session cleans up its own tree, also after it has handed over the remaining work: this session runs `scripts/worktree-self-cleanup.sh`. Under Orca, run it right after the merge; three minutes after everything in the session is done it closes this pane and removes the workspace, and a message from the user interrupts it. On other hosts, make it the last command of the turn |

How to update a branch that is behind stays on this page, because it governs a destructive rewrite (rebasing a shared branch) and the source register links to this exact text. Pinning `$TARGET`, resolving conflicts and verifying the content after the merge are in `references/pre-merge-landing-checks.md`.

To bring a branch up to the latest target, **first establish whether the branch is shared**:

- **Private or unpushed branch**: `git rebase "$TARGET"` is fine.
- **Pushed, has an MR/PR, or others may be working on it**: merge the target in, or use the platform's "update branch", by default. **Do not rebase it without thinking.** "The merge direction must be readable" in the cleanup section covers the direction, the report, and why the message is passed with `-F`. Before a rebase you **must read** `references/shared-branch-rebase.md`, then:
  1. Refresh the target with `git fetch origin`. Then fetch this branch once, with either `git fetch origin <branch>` or `git fetch origin <branch>:refs/remotes/origin/<branch>`, and save `remote_oid=$(git rev-parse FETCH_HEAD)`. Never read `origin/<branch>` instead, and do not fetch this branch again before the push.
  2. Run exactly `git rev-list --left-right --count <branch>...$remote_oid`. If the right-hand count (commits only the remote has) is not `0`, merge and do not rebase. `git diff` does not prove topology. Rebase only on `0`.
  3. Push with `--force-with-lease=<branch>:$remote_oid`. Never use `--force` or a bare lease.
  4. After the push, fetch and check all six again: threads, approvals, mergeable state, CI, commits and line anchors. When a tool rewrites and publishes in one step, verify every layer again after it returns. Do not merge until everything is green.
