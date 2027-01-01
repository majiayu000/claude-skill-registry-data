---
name: ktn
description: 'Health-and-heal for the ktn-linter stack: binary version, its own command hooks
  (hook install, then hook doctor), the MCP entry, the per-user daemon (`daemon status --json`), the licence
  (`license status`) and the phase config. Delegates every write to ktn-linter itself; idempotent; asks for a session
  restart only when the hooks changed.'
when_to_use: Use when a session cannot reach ktn-linter, its hooks misbehave, a fresh container
  starts, or you want a one-command sanity check of the ktn stack.
argument-hint: '[--check] [--phases <spec>] [--scope <diff|full|show>] [--restart] [--uninstall]'
model: inherit
effort: low
allowed-tools:
- Read(**/*)
- Glob(**/*)
- Grep(**/*)
- Edit(.ktn-linter.yaml)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/ktn/scripts/ktn-check.sh:*)
- Bash(ktn-linter:*)
- Bash(claude mcp get:*)
- Bash(claude mcp add:*)
- Bash(claude mcp remove:*)
- Bash(jq:*)
- Bash(command -v:*)
- Bash(curl:*)
- Bash(tar:*)
- Bash(sha256sum:*)
- Bash(shasum:*)
- Bash(awk:*)
- Bash(readlink:*)
- Bash(uname:*)
- Bash(dirname:*)
- Bash(mktemp:*)
- Bash(cp:*)
- Bash(chmod:*)
- Bash(mv:*)
- Bash(mkdir:*)
- Bash([:*)
---

# /ktn — ktn-linter stack, checked and healed

$ARGUMENTS

State of the stack, read by `scripts/ktn-check.sh` (read-only; exit 0 healthy, 1 drift, 3 not a Go project; `actions` lists what to run). With no JSON below, run that script yourself, from the folder of this skill:

!`bash "${CLAUDE_PLUGIN_ROOT}"/skills/ktn/scripts/ktn-check.sh || true`

`/ktn` checks the stack around `ktn-linter` and lets ktn-linter heal itself: it
complements `kodflow-review:lint`, which runs scans. ktn-linter owns its hooks
(`hook install|uninstall|doctor`), its per-user daemon (`daemon
ensure|start|stop|status`) and its licence; `/ktn` calls them and adds nothing
of its own. No agent is needed.

## Guardrails

- **NEVER** write a hook entry into any `settings.json` by hand: `ktn-linter
  hook install` is the one writer of ktn-linter's hooks, `hook uninstall` the
  one remover, `hook doctor` the one judge.
- **NEVER** kill a process by port or by pattern (`kill`, `pkill`) and never
  start `serve` yourself: the per-user daemon is `ktn-linter daemon
  ensure|stop`, the only daemon there is.
- **NEVER** run `license create` or `license update`: enrolment belongs to the
  user. Print the action `license status` gives, as is.
- **NEVER** overwrite an MCP file wholesale; the uninstall `jq` deletes one key
  and keeps every other server.
- **NEVER** delete `.ktn-linter.yaml` while it holds another key than `version`
  and `linter_version`.
- **NEVER** run `/ktn` over a binary that reports `dev`: warn, and skip the
  upgrade (a developer rebuilding locally does not want a release asset over it).
- **NEVER** register the MCP server without the user's yes, and never while the
  licence is not valid: report "MCP: waiting for the licence".
- **NEVER** print the restart prompt unless `hook install` or `hook uninstall`
  wrote the user settings (`(written)`), or the MCP server was just added.
- **NEVER** run scans here: that is `kodflow-review:lint`. `/ktn` owns the lifecycle.
- **`--phases show`** and **`--scope show`** only print: they win over every other option,
  `--check`, `--uninstall` and `--restart` included. Name the options left out, and stop.
- **`--check`** is read-only and wins over every option but `show`: no `Write`, no
  `Edit`, no `hook install|uninstall`, no `daemon ensure|stop`, no `claude mcp
  add|remove`. It reports the drift, names the options it left out, and stops.

## Arguments

| Pattern | Action |
|---------|--------|
| _(none)_ | Full reconcile |
| `--check` | Read-only diagnostic; no process started or stopped |
| `--phases <spec>` | Set the active phases in `.ktn-linter.yaml`, then reconcile |
| `--scope <diff\|full\|show>` | Set `review_scope` in `.ktn-linter.yaml` (`show` prints it, writes and heals nothing, whatever the other options) |
| `--restart` | `ktn-linter daemon stop`, then `daemon ensure` |
| `--uninstall` | Hooks, MCP entry and daemon removed; binary and phase file kept |
| `--help` | Print this section and the two tables below, then **STOP** |

| `--phases` spec | Meaning |
|---|---|
| `default` | Remove the `phases:` key (back to 1-7) |
| `all` | 1-9 (`1-8` leaves out the health advisories) |
| `1-7`, `1,3,6`, `structural,logic` | Range, subset, aliases |
| `+tests`, `-comment` | Add phase 8 to / remove phase 7 from the current set |
| `show` | Print the resolved set and its source, then stop |

| `--scope` | Meaning |
|---|---|
| `diff` | Only issues on code changed against the default branch (default) |
| `full` | Every issue across the project |
| `show` | Print the resolved scope and its source, then stop |

The daemon, the MCP scan and the hooks honour `review_scope`; `ktn-linter run`
and `make lint` always run `full`. The daemon refuses a rescan beside a live
per-project daemon (exit 42): do not add `--force` to a project's `make lint`.

## Steps

`--phases show` or `--scope show`, whatever the other options: steps 1, 2 and the `show` of step 4 only. Otherwise `--check`, with any other option: steps 1 to 3 only. `--uninstall`: do step 7 only, no Go question, no healing. `--restart` alone: do
step 6 only.

1. **Go gate.** `go` false in the state above: with `--check`, ask nothing,
   report the machine-level state and mark phases and MCP "not applicable";
   otherwise read `gating.md` and ask. A "no" stops the skill.
2. **Read** the state: `binary`, `license`, `phases`, `hooks`, `daemon`, `mcp`
   and `warnings`. An exit code or a text the script passes through is shown
   as is; no remedy is invented for an unknown one. `root` is the project for every step.
3. **`--check`** (without `show`): print the report (below) with `actions` as the drift, and stop.
4. **`--phases` / `--scope`:** `show` prints the value and its source from the state, then stops: no healing. Otherwise read `phases.md`, apply, then continue.
5. **Heal**, each `actions` entry in this order, then run `ktn-check.sh` again (with `--confirmed` after a "yes" to the Go question). `run: tell` means: give the user its `why`, run nothing.
   1. `binary`: run its command. When the binary is missing or `upgrade` fails, read `install.md`. Then run `ktn-check.sh` again and go on with its new `actions`: without a binary it could not see the licence, the hooks nor the daemon. Do this once: an install that fails, or a `binary` action that comes back, is reported and ends the healing.
   2. `license`: print its action to the user; run nothing. Not read is not "invalid": say which.
   3. `hooks`: `ktn-linter hook install`, then `hook doctor --json` must report `ok`. A defect `hook install` cannot fix (`hooks_path`, `unreadable_file`), a timeout or an unknown answer comes as `tell`: report it, never patch it by hand.
   4. `mcp` (`run: ask`): ask first; on yes run `claude mcp add ktn-linter --scope user -- ktn-linter serve` and say the session must restart. When `via_super_claude` is true and the session was not started with `super-claude`, say so instead. With `tell`, the server is declared but the session cannot use it: a pending approval is given in `/mcp`, a failed connection there too, with the status text. Run `ktn-linter mcp install` only when something passes its `mcp.json` with `--mcp-config`.
   5. `daemon`: `ktn-linter daemon ensure`; a status that gave no report comes as `tell`.
6. **`--restart`:** `ktn-linter daemon stop`, then `daemon ensure`.
7. **`--uninstall`:** `ktn-linter hook uninstall`; from `root`, `claude mcp remove ktn-linter --scope user`, then the same with `--scope local` (`No MCP server named` means that this scope has none); run the block below, with `root` for `<root>`; `claude mcp get ktn-linter` must then find none, else name the scope that is left; `ktn-linter daemon stop`. Name each file the block could not change. When the binary is missing or `hook doctor` exits 40, still do the MCP part and say `ktn-linter hook uninstall` is left to run with a current binary.

Delete the `ktn-linter` key, and an old `project-linter` one, from the MCP files of the project. A file that `jq` cannot read stays as it is:

```bash
for f in "<root>/mcp.json" "<root>/.mcp.json"; do
    [ -f "$f" ] || continue; n=""
    while [ -L "$f" ]; do t=$(readlink "$f"); case "$t" in /*) f=$t ;; *) f=$(dirname "$f")/$t ;; esac; done
    jq -e '[.servers, .mcpServers] | any(. != null and (has("ktn-linter") or has("project-linter")))' "$f" >/dev/null 2>&1; rc=$?
    [ "$rc" -eq 1 ] && continue
    if [ "$rc" -eq 0 ] && n=$(mktemp "$f.XXXXXX") && cp -p "$f" "$n" &&
        jq 'del(.servers["ktn-linter"], .mcpServers["ktn-linter"], .servers["project-linter"], .mcpServers["project-linter"])' "$f" > "$n" &&
        mv "$n" "$f"; then echo "entry removed: $f"; else [ -z "$n" ] || rm -f "$n"; echo "NOT CHANGED, edit it by hand: $f"; fi
done
```

## Writing in the project

If the main thread may not write in this repository (kodflow-hooks refuses with
[motif:root], or the session context says that code in a repository goes to a
subagent, in whatever language), do not retry. Hand the exact text, the file names
and the commands to the running subagent of the epic, or dispatch one (model
sonnet, effort low) with its own worktree. The text goes in the pull request of the
change it explains; only a text with no change under way gets its own. Otherwise
write directly, on a branch.

## Report

Healthy, nothing written:

```text
✓ ktn-linter healthy — nothing to do.
    binary    {version} ({path})
    hooks     hook doctor ok ({hook_binary})
    mcp       {registered | pending approval | not connected | waiting for the licence | not applicable}
    daemon    {level}
    license   {status}
    phases    {active}  scope={diff|full}  (source={default|yaml})
```

Otherwise one line per concern with what changed (`before → after`, the action,
`wrote=true|false`). In `--check`, a doctor defect, an unhealthy daemon or an
invalid licence is drift, shown with the codes and the `level`, `degraded` and
`detail` the commands give. The remedy is the one those commands give.

Print the restart prompt only under the rule of the Guardrails:

```text
⚠ Restart the Claude Code session to activate the new hooks.
  (settings.json is read at session start — the current session is unhooked.)
```

Phases hot-reload through the daemon watcher and `daemon ensure` acts in place:
no prompt for them.

A second run from a clean state writes nothing: the hooks report `(unchanged)`,
`hook doctor` is `ok`, the daemon exits 0, the licence is `valid`, the version
is the latest tag. A file written twice in a row is a bug in the drift
detection: fix the detection, not the write.

## Boundaries

| Command | Use |
|---|---|
| `/lint-setup [path]` | Typed by the user: no model tokens, asks before each fix, one Go module |
| `/ktn` | Claude can run it itself; also phases, scope, restart, uninstall |
| `kodflow-review:lint` | Scans and fixes |
| `/ktn-view` | Shows the daemon's state and findings in a pane; touches nothing |

Binary missing and the user is present: suggest `/lint-setup`.

## Links

No schedule: ktn-hook's SessionStart hook already briefs each session, and
`ktn-check.sh` is cheap enough to run when something looks wrong.
`gating.md` (the Go question), `phases.md` (phase file and scope), `install.md`
(the binary).
