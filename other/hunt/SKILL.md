---
name: hunt
description: 'Hunt every defect of one topic across one or several repositories until a full pass on a frozen commit finds none: verified issues, one fix commit and one Codex review per issue, nothing pushed before convergence, all resumable from a JSONL ledger. Use when a whole topic needs its defects found and fixed over several sessions.'
when_to_use: Use when a whole topic needs its defects found and fixed, not a single bug — "fix
  every defect in the consensus layer", "harden the payments state machine" — and the work will
  outlast one session. For one known defect use kodflow-workflow:fix, then
  kodflow-review:debug. Not for a topic you cannot
  express as a matrix of cells with a runnable witness each.
argument-hint: '"<topic>" | --resume <slug> | --status <slug> | --teardown <slug> [--force]'
model: inherit
effort: medium
allowed-tools:
- Bash(hunt-ledger:*)
- Bash(hunt-status:*)
- Bash(hunt-queue:*)
- Bash(hunt-forge:*)
- Bash(hunt-git:*)
- Bash(hunt-push:*)
- Bash(lourd:*)
- Bash(codex exec -s read-only:*)
- Bash(codex login status:*)
- Bash(gh auth status:*)
- Bash(gh issue list:*)
- Bash(jq:*)
- Bash(nproc:*)
- Bash(df:*)
- Bash(docker ps:*)
- Bash(kind get clusters:*)
- Bash(date:*)
- Bash(sha256sum:*)
- Bash(mkdir:*)
- Bash(ls:*)
- Bash(systemctl --user:*)
- Bash(notify-send:*)
- Read(**/*)
- Glob(**/*)
- Grep(**/*)
- Edit(~/.local/state/hunt/*/scope.json)
- Agent(*)
- SendMessage
- Monitor
- AskUserQuestion
- mcp__kodflow-hooks__*
- mcp__github__list_issues
- mcp__github__search_issues
- mcp__gitlab__list_issues
- mcp__gitlab__get_project
---

# /hunt — hunt a topic's defects until a frozen pass finds none

$ARGUMENTS

One topic, a coverage matrix, one hunter, a handful of fixers, and one rule that
holds the rest together: **nothing leaves the machine before convergence**. The
hunt ends when a complete pass over a frozen commit gives every cell a verdict
and opens no issue. Then, and only then, `hunt-push` pushes, opens one MR/PR per
repository with every `Closes #N`, and the hunt waits for the merge.

The skill is generic. The topic, the matrix, the globs, the witness commands,
the environment and the exclusive jobs all come from `scope.json`; everything
language-specific lives in an adapter (`adapters/<lang>.md`, Go first).

---

## Never

These hold for root and every role, in every phase.

1. Push, or open an MR/PR, outside `hunt-push`.
2. Merge anything: the user merges.
3. Start, or run a script on a changed scope, without the user's approval of `scope.json`.
4. As root, write code, commit, or edit a file in a repository.
5. Call Agent with `name`, or use a fork.
6. Write `ledger.jsonl` or `status.json` other than through `hunt-ledger`.
7. Open an issue from a finding no verifier replayed, or without its reserved slot.
8. Count a killed, timed-out or non-compiling run as a pass or a fail: it is `no-verdict`.
9. Retry or rephrase a command a permission classifier blocked: append `pause: permission` and stop.
   A report that mentions a warning or a block is unconfirmed until re-checked.
10. Run a heavy command outside `hunt-queue`, or bare `git` in a role: `hunt-git` only, in
    worktrees under `~/Projects/.worktrees`, never in a main checkout.
11. Change a repository that is not `owned`: file an issue there and wait.
12. Print, log or pass a token in argv.

---

## Arguments

| Pattern | Action |
|---------|--------|
| `"<topic>"` | Preflight, write `scope.json`, get it approved once, start the hunt |
| `--resume <slug>` | Rebuild state from the ledger and continue (`resume.md`) |
| `--status <slug>` | Print `hunt-status <slug>`, change nothing; detects merged MRs in `awaiting-merge` |
| `--teardown <slug> [--force]` | Remove what the hunt created (`teardown.md`); refused in `awaiting-merge` without `--force` |
| `--help` | Print this table and stop |

The slug is `[a-z0-9-]{1,40}`, derived from the topic and shown in the scope. Two
hunts of one machine never have slugs where one is the other followed by `-…`
(`pay`, `pay-core`): `hunt-ledger init` refuses the second.

**If the arguments contain `--help`:** print the table above and STOP.

---

## Phase map

| Phase | What | Module |
|-------|------|--------|
| 0 | Preflight — refuse to start on an unsafe machine | this file |
| 1 | Write `scope.json`, compute the budget, one approval | this file, `scope.example.json` |
| 2 | Register the hunt, arm Monitor and the watchdog | this file, `ledger.md` |
| 3 | Hunt: passes, findings, verification, issues | `roles.md`, `queue.md`, `adapters/<lang>.md` |
| 4 | Fix and integrate, Codex review per issue | `roles.md`, `queue.md` |
| 5 | Freeze, final pass, push, after-merge | `convergence.md` |
| — | Resume after any interruption | `resume.md` |
| — | Teardown | `teardown.md` |

Every script named below is on `PATH` while the plugin is enabled
(`plugins/kodflow-workflow/bin/`) and answers `--help`. Exit codes everywhere:
`0` ok · `1` refused or failed · `2` usage · `75` queue or lock timeout (**no
verdict**) · `124` a job killed at its `--deadline` (**no verdict**) · `3`
(`hunt-forge`) the nonce lookup failed: nothing created; retry the lookup,
never the write.

| Script | Does |
|--------|------|
| `hunt-ledger` | the only writer of `ledger.jsonl`, `status.json`, `active.json`, the witness records and the hunt's permission rules (`ledger.md`) |
| `hunt-status` | the table, `--json`, `--watch` for Monitor, the watchdog and its timer |
| `hunt-queue` | every heavy job: gate, tokens, scope env, per-job temp dirs (`queue.md`) |
| `hunt-git` | every git operation of a role, confined to the hunt's worktrees and branches; never pushes |
| `hunt-forge` | issues, MRs/PRs, CI on github, gitlab, forgejo (and `local`, for tests) |
| `hunt-push` | the only push, after it has recomputed convergence; never merges |

---

## Phase 0 — Preflight (blocking)

Every check below must pass. None reads `scope.json`, which does not exist yet.
A failure is reported with the exact fix and the hunt does not start; nothing is
half-created.

| # | Check | How | On failure |
|---|-------|-----|------------|
| 1 | Agent teams off on **every** settings layer | `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` is unset or `0` in the process env, `~/.claude/settings.json`, the project's `.claude/settings.json` and `.claude/settings.local.json`, and the managed settings (`/etc/claude-code/managed-settings.json`, and the `managed-settings.d/` drop-ins next to it). Read each with `jq -r '.env.CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS // empty'` | refuse; a managed layer at `1` cannot be overridden by the user — say so |
| 2 | Forked subagents off | `CLAUDE_CODE_FORK_SUBAGENT=0` in the env block that the session runs with | refuse; name the settings file to edit |
| 3 | Forge login | `github`: `gh auth status`; `gitlab`: one read of the target project with the forge MCP; `forgejo`: nothing here, phase 2 checks it | refuse; never print or echo a token |
| 4 | Codex reachable | `codex login status` | **not** blocking: record `codex: unavailable`, the final report will say "converged without Codex" |
| 5 | Machine budget | `nproc`, `MemAvailable` from `/proc/meminfo` → hunters, fixers, heavy tokens (below) | refuse when even the minimum (1 hunter, 1 fixer, 1 token) does not fit |
| 6 | Disk | `df -P` on `~/Projects/.worktrees`, `~/.local/state` and the build caches, each replaced by its nearest existing parent when it does not exist yet; show the free space | refuse only when it cannot be read; phase 1 compares it to the scope |
| 7 | Other workloads | running kind clusters / containers (`docker ps`, `kind get clusters`) | ask the user to stop them; record what was stopped, teardown restarts it |
| 8 | Host | Linux, with `flock` on `PATH` and `/proc` mounted: the scripts need both | refuse |
| 9 | Not already running | `~/.local/state/hunt/active.json` — `hunt-ledger init` refuses a slug whose owner process is alive | refuse; offer `--status` |
| 10 | Dry run done once | the ledger of some earlier hunt on this machine holds a complete cycle (finding → confirmed → fixed → integrated) with no permission prompt | warn, and do not leave the hunt unattended until one has run (`tests/e2e-dryrun.sh` proves the scripts; this check proves the permissions) |

### Budget — computed, fixers first

```text
cores   = nproc - 1                       # one core stays free for the session and the desktop
mem_gib = MemAvailable / GiB - 2          # headroom for the editor and the root session
tokens  = max(1, min(cores, floor(mem_gib / 3.5)))    # heavy jobs in parallel (hunt-queue)
fixers  = max(1, min(tokens, 4))                      # fixers before anything else
hunters = 1                               # a second one would reset the first one's pass
agents  = 1 root + 1 hunter + fixers (+ at most 1 verifier alive at a time)
```

Example: 4 threads and ~9 GiB available → 2 tokens, 2 fixers, 1 hunter. The
budget goes into `scope.json` (`budget`), the token count into `--tokens` on
every `hunt-queue` call. A second hunt on the same machine shares the same
tokens (`~/.cache/lourd/`): preflight refuses it when the first already holds
the budget.

---

## Phase 1 — scope.json, approved once

Root writes `~/.local/state/hunt/<slug>/scope.json` — the only file root ever
writes with Write. Every field is documented in `scope.example.json`. Root fills
it from the repository and the conversation:

- topic and slug, with no secret, personal data, internal host name, address or
  customer name: `hunt-push` copies both into the merge requests;
- the repositories (path, forge, API URL, CA, token variable,
  `owned`, base branch, MR target, In/Out globs, exclusive project lock, image
  variable and tag template, language and its env, witness tag sets);
- open issues on the topic, imported so the hunter does not refile them: listed
  with the forge MCP, else `gh issue list -R <project> --search "<plain words of
  the topic>" --json number,title,labels`; `forgejo`: leave `imported_issues` empty, the
  verifier's `issue-list` finds duplicates later;
- the coverage matrix — one cell per behaviour × condition, each with the
  witness command template the adapter defines;
- thresholds: cap 10 open, resume at ≤7, max passes, max hours, stall and
  disk thresholds, Codex deferral timeout;
- the computed budget.

Check the written scope before showing it; a failure stops here:

- free disk is above `thresholds.disk_min_gib`;
- for Go, `GOTOOLCHAIN=local` is in the env of every repository, and `-mod=mod`
  appears nowhere;
- when the topic is a normed domain (`../_shared/standards.md` §1), one probe
  call returns a clause of the scope at the version in force (§2); else name the
  source and what restores it.

Then show it **once**:

```
⏸  Start hunt <slug> on <N> repositories
   Topic     : <topic>
   Matrix    : <cells> cells · witness: <adapter>
   Budget    : <hunters> hunter · <fixers> fixers · <tokens> heavy tokens
   Issues    : up to <cap> open at once, labelled hunt:<slug>, opened and
               commented WITHOUT a preview each time (this approval covers them — tracker.md, /hunt)
   Push      : never before convergence; one MR per repo to <target>; never merged
   Rules     : in <project>/.claude/settings.local.json until teardown —
               deny  git push, git -C, git -c
               allow hunt-ledger, hunt-status, hunt-queue, hunt-forge, hunt-git, hunt-push
               (hunt-queue runs the command it is given; any session of this project gets these)

   [1] start   [2] show scope.json   [3] edit a field   [4] cancel
```

Nothing is created before an explicit **start**. The `start` event records
`scope_sha256`; every script refuses a `scope.json` that no longer matches it
(`hunt-ledger scope-check`). To change the scope later, show the change, get a
yes, then append `scope-update` with the new hash. That answer is recorded as
the first ledger line (`hunt-ledger init`, then `append <slug> start`) and it is
the only approval the hunt asks for — later questions are `hunt:needs-decision`
tasks, never blocking prompts.

## Phase 2 — register, set the rules, arm the follow

1. `hunt-ledger init <slug>` — registers the hunt in `active.json` with this
   session's process identity (its nearest `claude` ancestor); refuses a slug
   whose owner is another live process. Then `hunt-ledger append <slug> start
   '{"topic":…,"scope_sha256":"<sha256sum of scope.json>","budget":{…}}'`: without
   the hash every script refuses the scope. Keep the seq it prints. Then one `label`
   event (`repo`, `issue`, `label`) per imported issue that bears
   `hunt:needs-decision`, or both `hunt:off-topic` and `hunt:<slug>` (another
   hunt's off-topic can be this one's topic): `hunt-push` knows only the ledger.
2. `hunt-forge <slug> <repo> auth` for every repository: the only check of the
   token the scripts themselves use. On a failure, append `pause`
   (`reason: "user"`, `detail: "auth <repo>"`) and stop.
3. `hunt-ledger rules <slug> --on --project <project directory>` adds the rules
   the user just approved to the project's `.claude/settings.local.json`;
   teardown removes exactly what it added. This skill's own `allowed-tools`
   cover only the turn that starts it, and every later turn is started by a
   Monitor line: without the allow rules an unattended hunt stops at its first
   event. The deny rules are a **first filter, not a wall**: they match the text
   of a command, so `env git push` or a script gets past them. If the command is
   blocked, show the user the rules and let them add them; never write the file
   another way.
4. Arm **Monitor** on `hunt-status <slug> --watch --since <seq of start>` with
   `timeout_ms` 1800000 (its default is 5 minutes). Re-arm it at each expiry and on
   every resume with `--since <seq of the last line received>`, or, when none was
   received, the seq the previous watch started from: an event written in between
   is then printed. It prints
   one line per event that may need root, and a `stall` line when the hunt stops
   beating. Routine events (`verdict`, `job`, `claim`…) print nothing; `--all`
   shows them.
5. Install the watchdog: `hunt-status --install-watchdog` writes and starts
   the `systemd --user` timer `hunt-watchdog.timer`, which runs
   `hunt-status --watchdog` every 5 minutes. It covers what Monitor cannot —
   a crashed session, a Monitor lost when the session went to the background:
   it appends `stall` (and notifies) for a hunt whose owner died or whose beat
   is older than `thresholds.stall_ms`. The unit names the script by its
   absolute path: install it again after every plugin update (resume does).
6. `hunt-ledger owner <slug> --set-state hunting` (a `state` event), then per
   `owned` repository `hunt-git <slug> <repo> integ-init <base>` and the sync of
   `convergence.md` §1, steps 1 to 4 (`tip-before`, `sync-base`, `tip-after`,
   bundle), so the hunt starts on the remote base,
   never on the local branch or its unpushed commits. If one of them fails, append `pause`
   (`reason: "user"`, its message as `detail`) and stop. Dispatch per `roles.md` only
   once every `owned` repository has its `tip-after`: resume reads there that the
   start was finished.

## Phases 3–5

`roles.md` (who does what, briefs, blocks), `queue.md` (heavy jobs),
`convergence.md` (freeze, final pass, push, after merge), the adapter for the
language of each repository. Root reads the module before entering its phase.

---

## Root's discipline

- **After a compaction or `/clear`:** read this file again, then the module of the
  current state (phase map), then run `hunt-status <slug>`.
- **Root never writes code**, never commits, never edits a file in a repository.
  It decides, dispatches, watches, and appends to the ledger.
- **Never call Agent with `name`.** Subagents are addressed by the agent id
  recorded in the ledger (`agent` event), through SendMessage; when that id no
  longer answers, a fresh agent gets a brief rebuilt from the ledger.
- **Never use a fork** (`subagent_type: "fork"`) — preflight disables it; every
  role starts from a brief, not from root's context.
- Resolve the plugin path once per session (`$CLAUDE_PLUGIN_ROOT`) and put it in
  every brief; never persist it — it changes with each plugin update.
- Every brief gives the role its `hunt-queue` options: `--slug <slug> --repo
  <repo> --tokens <n>`, and `--log <file>` for the output. Never put a variable
  assignment in front of a command or a shell redirect behind it: the allow
  rules would not match.
- Writes to the ledger go through `hunt-ledger append` only, never Write/Edit.
- Every decision rests on a ledger line or a script's output, never on memory of
  the conversation: after `/clear`, the ledger is the conversation.

---

## Related

- `../_shared/tracker.md` — the `/hunt` exception to the per-issue preview
- `../_shared/model-policy.md` — the tier and effort of every role
- `../_shared/specialists.md` — who the hunter consults on the technology
- `../fix/SKILL.md`, then `kodflow-review:debug` — for one defect, not a topic
