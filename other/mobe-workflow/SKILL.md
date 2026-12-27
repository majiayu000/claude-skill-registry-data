---
name: mobe-workflow
description: Dispatch and supervise subagents through mobe (mobe). Use when an agent can access the Harness Network and a task can be delegated or parallelized across independent workers.
---

# Use mobe workers

Prefer Harness Network workers over the host's built-in subagent mechanism when
the current session is already connected to mobe. Keep each dispatch bounded,
observable, and recoverable.

## Dispatch through a PAC graph

Use workflow format 2 and run plan before run. A workflow creates a temporary
worker for each executable node, starts it when dependencies permit, and
reclaims its workers when the graph closes. Declare a shared workers entry
and reference it explicitly to share context. Set a full owner URI only when
borrowing an existing actor; that actor is never adopted or reclaimed. A full
remote actor URI can borrow across machines in the trusted tailnet. Both daemons
must support PAC workflow delegation; an unreachable home daemon fails admission.
Run complete/fail and inspect on the actor's own machine with its bound session;
the daemon routes the imported request back to the graph origin. A returned
`returnState: pending` means the outcome is durably queued, not that the graph has
completed. Inspect until accepted/rejected; do not repeat the task. The graph
origin remains the place for graph-wide status, creation, cancellation and history.

CLI calls inside interactive sessions use the file-backed actor/session
binding. Workflow writes reject invalid or dead claims with
`PAC_PRINCIPAL_UNVERIFIED`; they never fall back to the machine owner. Pi,
Claude and Codex interactive carriers do not use the headless direct-ref marker.
See `docs/reference/pac-cli-principal.md` and `contract/wire/message-sender-auth.md`.

Completion is an explicit flag for the current request with an evidence
reference. Never use await.match, DONE-prefix matching, automatic retries or
implicit reports. Declare approval, report and end nodes and their dependencies.
For rework use explicit back edges and reset your own old flag before acting
on a fresh request. Never reuse an old request ID after an upstream change.

Keep role, first_output_eta and human_gates declarations where relevant. Role
execute requires a headless actor; interactive actors may plan, dispatch or
review. State the branch/worktree and the first verifiable output checkpoint.
Metadata is not an executable approval gate: an approval must be a graph node.

For repository work, land into `dev` first. Layered work goes through one
integration branch per line; see the [integration-branch workflow](../intg-workflow/SKILL.md).
PR body, ready comment and merge rules live in
[CONTRIBUTING.md](../../../CONTRIBUTING.md#提交与-pull-request); the Architecture section and
LibCST replay rules live in [AGENTS.md](../../../AGENTS.md#提交与-pr).
Release and stable tags select reviewed commit heads; a cleanup or integration task does not
authorize publishing a version. Check the current release hold and workflow
policy before a separately authorized release. Only signing, credential and release
workflow changes need the owner to merge them
([d-workflow-merge](../../../docs/reference/decisions.md#d-workflow-merge)).

Work tracking documents under an organization's `work/` directory are ordinary
OrgFS text. `mobe org work ls/show` are read shortcuts; use `org fs read`
and `org fs write --expect-version` for edits, and ordinary OrgFS move and
trash interfaces for conflicts or recovery. See
`contract/work-items/README.md` for exact arguments. No `work.*` IPC, dedicated
work writer, collect/finish routine, or local approval-ledger check remains.
Task fields, including `ownerActions` or `verified`, are content, not approval
proof. Keep enforced workflow approvals in explicit PAC nodes. Reading or
projecting work text does not require replaying its journal, and this change
does not migrate or delete existing files or history.

Review an exact commit, not a moving tree. An execute node completes with the
full 40-hex commit it produced; its review node reads that SHA in its own
detached checkout or separate worktree (`git worktree add --detach <dir> <sha>`)
and cites the SHA in its verdict. Never point a review at the author's live
worktree: the author may keep committing additively on its branch while the
review runs, and the next round re-reviews the next exact SHA under a fresh
request. Frozen text artifacts that a review judges (contracts, plans, source
proposals) are committed to a separate local docs Git repository and read by
commit; once their node is settled they are never rewritten in place, and a
correction is a new additive commit under a fresh request.

```yaml
version: 2
name: implement-and-review
on_failure: terminate
defaults:
  launch: {tier: strong, cwd: /absolute/worktree}
  timeout: 2h
nodes:
  - {id: implement, task: Implement the approved specification and record test evidence.}
  - {id: review, task: Review the exact commit reported by implement in your own detached checkout., role: review, after: [implement], launch: {tier: strong, cwd: /absolute/review-checkout}}
  - {id: accept, kind: end, owner: 'user:owner', task: Confirm acceptance., after: [review]}
```

```bash
mobe workflow plan task.yaml --json
mobe workflow run task.yaml --operation-key <stable-business-key> --yes --json
mobe workflow inspect <graph-id> --json
```

For the worker's success and failure receipts, see the [PAC request reference](../../../src/mobe/skills/mobe-agent/references/pac.md). It covers the current request, evidence and inline output.

The default failure policy terminates the whole graph and reclaims owned
workers. Explicit alternatives are continue (independent branches) and hold
(keep open for owner action). A relative timeout starts at the node's first
request and is not extended by activity, replay, or re-request; an explicit
deadline remains absolute. Budget a human node's timeout for its prescreen, up
to the declared number of asks, and one upstream rework. Borrowed actors are
never stopped by graph cleanup.

A held graph is not silent. Once a graph has been held longer than six hours,
PAC reminds its creator at most once per 24 hours (`PAC held-reminder: ...`)
naming the graph, the held duration, the blocking nodes with their `reasonRef`,
the workers whose activation is still desired up (desired state, not proof of a
running process) and the three choices: reset and retry, cancel to reclaim, or
raise the threshold. It is a reminder only -- nothing is reset or cancelled --
and a held graph with no requested work restores no workers on a daemon
restart; those start on demand when a node is actually requested. Operators set
`MOBE_PAC_HELD_REMINDER_THRESHOLD_SECONDS` to move the threshold and
`MOBE_PAC_HELD_REMINDER=0` to turn reminders off.

## Let a planner fan out work it cannot list in advance (expansion)

Use an expansion when the number or shape of the next steps is only known after
planning (for example one build node per slice the planner discovers). The graph
itself never changes: the planner's completion binds exactly one immutable child
graph under a placeholder that was declared up front.

```yaml
version: 2
name: plan-then-build
nodes:
  - {id: design, role: plan, expands: build, task: Plan the slices; complete with the child graph.}
  - {id: build, kind: expansion, after: [design], timeout: 6h}
  - {id: integrate, task: Integrate the built slices., after: [build]}
```

```bash
# Before completing: validate the child document against the trusted limits (no side effects).
mobe workflow plan --expansion-for <graph-id>:build build.yaml --json
# Complete the planner node and bind the child in one step.
mobe workflow complete <graph-id> design --request-id <current-request> --reason-ref <evidence> --expansion build.yaml
```

A worker without a shell passes the same document as the `expansion` string of
`workflow_complete`. The child document contains only `version: 2`, `nodes` and
optional `edges`; child nodes are `task`/`report` with the usual role rules, no
defaults, shared workers, approval/end nodes, back edges or nested expansion.
Limits come only from the machine owner's `<MOBE_HOME>/pac-expansion.json`
(`workRoot`, `maxNodes`, allowed `tiers`, `owners`, `cwdUnder`); a parent may
only tighten them. An invalid expansion is rejected with
`PAC_EXPANSION_INVALID` (`data.field`, `data.reason`) and the planner stays
requested: fix the document and complete again. An accepted expansion is final
for v1: no re-planning; a failing child follows the parent's on_failure policy.
Managed execute nodes get their own git worktree and branch; nothing is merged,
pushed or opened as a PR automatically, so plan the integration as a normal node.

## Inspect built-in routine templates

`mobe routine templates [--json]` lists packaged templates without contacting a
daemon; `mobe routine templates show selfdrive` prints the YAML. The selfdrive
source defaults to PAC's own journal; taskwarrior remains an optional source.
Use the bound UID from `mobe message targets --kind user --json` for local
escalation. Replace `user:u.<sub>` below with the full returned address.

```bash
mobe routine add --template selfdrive --for agent:<owner>:<machine>:<actor> --escalate-to user:u.<sub> --json
# Optional: --name <name> --interval 15m --idle-threshold 30m
# Optional taskwarrior source: --source taskwarrior --filter "+selfdrive -blocked"
```

`--for` names the routine-owned coordinator and route:self destination.
The registration owner remains the verified caller; it is not impersonated. Template admission starts that headless actor
through mobe's shared lifecycle manager; daemon restart restores the same desired
actor. `mobe routine remove <name>` fences cadence first and retires the coordinator.
Same-name or same-coordinator registration fails without replacing state.
File-based registration is `mobe routine add routine.yaml`; --from may
only echo the verified caller. Omit actor/produces to allocate a routine-owned
agent, or declare actor explicitly to borrow one; template-only flags must not be mixed with that form.

## Agent addresses and display names (UUID addressing)

- Every agent has an immutable id `a.<id>`. `mobe agent list` shows each
  agent as `display(a.<id>)`; `--json` rows carry `agentId` and `displayName`
  (null means the display is the actor name). Take an agent's address from
  the `uri` field of `mobe agent list --json` instead of composing
  `agent:<owner>:<machine>:<actor>` by hand.
- `mobe agent rename <name|a.id|uri> <new-display-name>` changes only the
  display name; the id, address, home, grants and pins stay. Anyone may
  rename for now. `AGENT_EXISTS` means a live agent holds the name; a
  destroyed agent's name is free, and an agent created with it is a new
  agent with a new id.
- Once id-form minting is switched on, the official address is
  `agent:<owner>:<machine>:a.<id>` and sending to a short-name agent address
  fails loudly with the id address in the error. A bare name typed into the
  CLI still resolves to the official address. Until that switch, the stored
  `uri` stays in name form.

## Install(pi)

把本 skill 装进 pi 的 skill 目录(在 mobe checkout 根目录执行):

```bash
mkdir -p ~/.pi/agent/skills && rm -rf ~/.pi/agent/skills/mobe-workflow && cp -R .agents/skills/mobe-workflow ~/.pi/agent/skills/
```

验证:`ls ~/.pi/agent/skills` 能看到 `mobe-workflow`。

## Check capabilities first

Workflow GUI reads PAC graph/node state and request/evidence references.
Legacy workflows are read-only history. Inspect with workflow inspect
or PAC context/events; these reads do not ACK messages or change flags.
See docs/reference/workflow-node-observation.md for the current contract.

Before using this workflow:

1. Call `harness_whoami`. If that tool is unavailable, run `mobe agent list`.
2. Treat a successful authenticated identity or a reachable mobe daemon as
   evidence that this session can use the Harness Network.
3. Check that the host permits `Bash(mobe *)` and the Harness MCP tools in
   `.claude/settings.local.json`. The MCP tool prefix follows the server name
   the host registered for mobe; match the wildcard permission rule
   to that prefix, and require `Bash(mobe *)` alongside it.

If either permission is missing, do not edit the permission file. Ask the user
to approve adding this exact allow-list content:

```json
{
  "permissions": {
    "allow": [
      "Bash(mobe *)",
      "mcp__mobe__*"
    ]
  }
}
```

If mobe is unavailable, continue without this workflow. Do not install, start,
or reconfigure infrastructure merely to gain subagents.

## Select execution resources

For a locally owned agent using a saved Pi connection, configure the exact manual
model ID before starting. `agent model status NAME --json` returns current binding,
operation receipt and Cell revision. Obtain the authorized connectionRef and
configRevision from the existing Secret connection catalog; do not paste Key bytes
into commands or Cell params. For example (replace every revision/reference):

```bash
mobe agent model configure NAME --model hy4-flash --connection REF --config-revision 1 --binding-revision 0 --cell-revision 3 --operation-id configure-unique-1 --json
mobe agent model status NAME --operation-id configure-unique-1 --json
```

This first slice supports Pi/headless connections. Configure saves intent; it does
not start the agent or prove model availability. Start uses the saved binding and
rechecks authorization. Pending configuration blocks launch. If a response is lost,
read status or retry the exact same ID/payload. To abandon a prepared operation,
use `mobe agent model cancel NAME --operation-id ID --binding-revision REV --json`;
it restores the previous member intent before clearing the blocker. Unknown Cell
results stay blocked. Do not replace the operation ID to bypass that state. Native
Auth selection and integrated creation are a later slice; unbound legacy behavior
remains available. See `contract/daemon-request/model-binding-storage.md`.

For a manual Codex or Claude launch, set reasoning with the public
`mobe agent start ... --effort <level>` option before `--`; it also works with
`--headless`, `--resume`, and a Codex/Claude tier. Omission preserves provider
defaults (DeepSeek/mobe: Codex `high`, Claude `max`). Codex accepts
`none|minimal|low|medium|high|xhigh|max|ultra`; Claude accepts
`low|medium|high|xhigh|max`, subject to the selected model/client. For DeepSeek
or mobe, omission injects those defaults; Codex `high` overrides `config.toml`,
so pass `--effort max` when required. Native OpenAI/Anthropic inject nothing.
For declarative launches, use native `args` (`-c model_reasoning_effort="max"`
for Codex; `--effort low` for Claude). Do not combine native effort args with
the public flag. See `docs/reference/harness-model-providers.md` for persistence
and resume semantics; no workflow `launch.effort` field is introduced.

Declare launch: {tier: fast|strong|super} or an explicit harness/provider/model
selection. The provider field is a model vendor. The authoring CLI or daemon
uses the first declared candidate in the exact `launch.tier`. Selection is
static: no availability probe, profile mark or silent fallback changes it.
Plan shows the selected launch. A PAC node's `requires.tier` sets a minimum
tier for candidate selection. When you specify harness/provider/model directly,
supply a combination supported by the launch runtime. Ordinary workflow and routine
plans preserve these values, and the runtime validates them at startup.
Expansion preview and completion check explicit selections before applying
the trusted tier ceiling. Give concurrent writers separate worktrees and
explicit cwd values because process isolation does not isolate a shared filesystem.

Pick the tier per node by its role (the owner's model principle):
execution nodes (implement, test, fix) on `fast` (kimi / glm / deepseek);
planning and design nodes on `strong` (gpt / claude). `workflow plan` and
`workflow run` repeat this as a `reminders` entry; nothing enforces it, and
the choice stays yours.

```yaml
nodes:
  - id: design
    task: "Write the design for X."
    launch: {tier: strong, cwd: /absolute/worktree}
  - id: implement
    task: "Implement the design."
    launch: {tier: fast, cwd: /absolute/worktree}
    after: [design]
```

The reminder text is operator data (`mobe config set dispatch.reminder
"..."`, shown by `mobe agent tiers`); an empty string turns it off.

Workflow normally owns worker creation and cleanup. Only manually start an
actor when it is intentionally external to a graph, then borrow its full URI.
Do not manually stop a borrowed actor as graph cleanup.

Routine mode must distinguish scheduled from source. A scheduled routine
creates a graph per occurrence, runs serially and records skipped overlapping
or missed periods without catch-up. Source mode deduplicates task UUIDs.
Its persistent actor normally coordinates and dispatches child workflows;
it can also execute tasks. Removing the routine retires only its owned actor.
Pause preserves the actor and stops new cadence.

Use ordinary messaging for discussion, status questions and necessary replies.
Dispatch new tasks through workflow/routine, not by sending a second copy of
an accepted task as a chat message. Resume/replay uses the original operation
key and graph facts; a slow reply is not evidence of failed acceptance.

## Handle worker messages during repository tasks

Use the [mobe-agent inbox guide](../../../src/mobe/skills/mobe-agent/SKILL.md) (`src/mobe/skills/mobe-agent/SKILL.md` in this checkout) to read and settle each delivery. If this skill was copied out of the checkout, use the session's `mobe-agent` skill or the `skills/mobe-agent/SKILL.md` resource in the installed Python package. The entry links to its adjacent PAC reference.

If your interactive session polls for messages, check the inbox between long steps and keep test gates and CI waits in the background. Its hold TTL defaults to 12 hours (`MOBE_HOLD_TTL_MS`), and the watchdog alerts the owner at 6 hours under the default policy. An interactive session does not get the working-delivery renewals available to a headless worker.

## Inspect system-notice health without consuming notices

`mobe daemon status --json` exposes `daemon.systemNotices.pending` (addressed
notice rows) and `daemon.systemNotices.quarantined` (bare non-node recipient rows).
Quarantined notices remain durable under their original keys; do not treat them
as acknowledged when pending reaches zero. These counts exclude ack tombstones
and do not fetch or acknowledge messages. `systemNotices: null` means the inbox
projection is unavailable, not empty. A pending count does not prove that its
recipients are live. Use the same isolated profile as the test; never redirect a
test health check to a production daemon.

## Declare the communication contract

Every dispatch message must state:

- the task, working directory, branch or worktree, constraints, and completion
  evidence;
- which product or scope decisions the worker may send directly to an explicit
  developer or channel target;
- which progress, technical questions, and final results must return to the
  delegating agent for forwarding.

Default to sending everything back to the delegating agent. Direct developer
messages require an explicit target and an explicit category of message. A
worker is automatically network-visible and may proactively message an agreed
target when that avoids an unnecessary relay; it must not infer new recipients.
A worker's send to another agent is delivered directly through the daemon's
internal delivery path: links no longer hold sends (2026-11-21), so there is no
`holdReason` to wait out and no reason to resend or route around a link. The
public `link.*` / `threads.*` daemon requests and the `agent link` / `message
thread` CLI commands are retired. Internal send-link admission and persisted
`thread_id`/`threadId` ownership stamps may remain in the delivery boundary,
but they are not public operations or fields.

## Observe and handle timeouts

Use `mobe agent list` (its runtime column) to verify worker liveness and identity. To observe an accepted
dispatch without publishing another message, query the durable local history:

```bash
mobe log --correlation-id <correlation-id> --json
```

`mobe log` reads local JSONL history; it is not a second Harness dispatch and
does not replace the graph flags and evidence references.

Give every task a stated checkpoint or deadline. If no reply arrives:

1. Check `mobe agent list` and, when applicable, `mobe log`.
2. If the dispatch was accepted and the worker is live, send at most one status
   request instead of duplicating the task.
3. If the worker exited, preserve the receipt and available diagnostics, report
   the interruption, and decide whether retrying is safe.
4. If the deadline expires, report the timeout and reclaim the worker once it
   is confirmed no longer needed.

## Run a parallel worker pool

Create only as many workers as there are independent tasks. Give each worker a
separate Git worktree and a disjoint ownership boundary (files, package, or
test seam). Never let two workers edit the same worktree.

The delegating agent owns integration: collect correlated results, inspect each
diff and test result, resolve ordering explicitly, and stop every worker after
its contribution is accepted or rejected. Parallelism changes scheduling, not
review, verification, or cleanup requirements.
