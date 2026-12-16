---
name: re0-squash
description: "Republish a GitHub repository as one signed commit: squash its whole history into one commit with the same tree, then delete the remote and recreate it under the same name and settings, because a force push leaves the old commits reachable by hash, in forks and in pull requests. User-invoked, and the deletion cannot be undone."
disable-model-invocation: true
---
Squash one repository's history into one signed commit with the same tree, then delete its GitHub remote, recreate it with the settings the script records (step 4) and push that one commit.

## Goal & Prerequisites
User-invoked only (remote deletion is irreversible; unlike `re0-work`, nothing is rebuilt or archived on the remote). A force push leaves rewritten commits reachable in forks, caches, and PRs, so deleting and recreating the repo drops them while keeping the tree byte-identical. Requires git commit signing, `gh` with `delete_repo`, a clean checkout on the default branch, a commit message, and person acceptance of each listed loss at the step 4 stop. Run from the repo root using this skill's `scripts/squash.mjs` (`0` done, `1` refused/failed, `2` usage, `3` audit blockers).

## Workflow
1. **Audit:** run `node scripts/squash.mjs audit [--repo <owner/name>]` (outputs `local`, `remote`, `settings`, `blockers`, `notes`; unreadable `gh` lists count as blockers; public forks keep old commits outside reach). Brief every blocker; the person accepts or declines each at the step 4 stop, the run's only stop.
2. **Write message:** if cleaning existing messages first, tell the person to run `/re0-git`. Read repo commit convention/log; write subject (what the repo is), blank line, and single-line `-` bullets per durable capability (drop process history, reverts, renames, co-author trailers). Save it to a new file outside the repository (never over an existing one) and name the file in the report; the person's later correction rewrites it before step 4.
3. **Squash:** run `node scripts/squash.mjs squash --message-file <file> [--bundle <path>]` (writes verified history bundle in home dir unless `--bundle` set; replaces branch with 1 signed dated commit of identical tree). Stop unless `commits === 1` and `signature === "G"`. Name in the report the `old` tip it prints, which undoes the squash (`git reset --soft <old>`); a loss declined at step 4 undoes it and ends the run with the remote unchanged.
4. **Republish (irreversible remote delete):** **Stop:** require explicit request naming `owner/name` in this conversation, verify understanding via the **readback** skill on `owner/name` + accepted losses, re-run `audit` to catch new blockers, then run `node scripts/squash.mjs republish --confirm <owner/name> [--accept-loss] [--repo <owner/name>]` (`--confirm` must match `owner/name` verbatim; `--accept-loss` only after person accepts every blocker).
5. **Close:** watch first CI run (report log and treat incomplete if failed/unstarted). Give the bundle path (only copy of old history), list non-restored items (`secrets`, `variables`, `webhooks`, `rulesets`, `deploy keys`, `collaborators`), and note clones must `git fetch && git reset --hard origin/<branch>`.

## Rules & Verification
- Never delete without explicit named request + exact `--confirm`, accept losses for the person, or alter tree (`git diff <old> <new>` empty). Republishes one branch only; failed steps/drifted settings fail the run.
- Confirm: (1) audit briefed and every blocker accepted; (2) empty `git diff`, 1 commit, signature `G`; (3) bundle verifies (`git bundle verify <bundle>`); (4) `matchesLocal` true, `settingsDrift` empty, `ok` true, first CI green; (5) bundle path, unrestored items, and clone recovery reported.
