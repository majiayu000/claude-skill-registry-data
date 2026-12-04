---
name: session-coordination
license: Apache-2.0
compatibility: Uses host-native child sessions (subagents) and, for visible workers, Herdr-managed sessions with the separately installed herdr skill.
description: Delegate work to subagents or visible Herdr workers, choosing the kind of agent, model and effort for each assignment. Use when a task has quick self-contained pieces or independent work that can run in parallel, when the user requests coordination or model selection, or when a coordinator agent is selected.
---

# Session Coordination

Keep scope, assignments, decisions, and accepted results in the coordinator's conversation or existing task list. Use Herdr for live identity and state rather than maintaining a second session registry in files.

## Split The Work

- Keep small reads and tightly coupled work in the current session. Look for pieces to hand off at task intake and when implementation reaches verification; do not keep separable work in one session simply because it already has context.
- Delegate without asking first, unless the user or host says otherwise. Say in the conversation (and the shared progress thread, when there is one) what you launched, for what, and on which model, so the split stays visible.
- Pick the kind of agent by the job:
  - **Native subagent** for quick, self-contained work: read a repository and scope the work, web research, read logs, run prescribed checks, mechanical edits with exact instructions. It starts with only the brief, can run on a smaller model configured for that agent, reports back by itself and needs no cleanup. It is not visible as a terminal pane.
  - **Herdr worker** for long work, disjoint implementation running in parallel, or anything the user should be able to watch or take over. It is visible, but the coordinator has to wait on it, read it and close it.
- Don't go overboard: open only the agents the work needs, one per independent unit, and close settled Herdr workers before starting more. Reuse a worker for the same task and its fixes rather than opening another.
- During planning, workers may investigate but must not implement; keep each worker within the current phase and the user's scope.

## Assign

- Load `changeset-scope` and pass the same boundary to each worker. Give it the objective, repository, allowed files, dependencies, applicable skills, required checks, and a concise result format: outcome, changed paths, checks, blockers, and the sources it looked at (files with lines, URLs, commands) so the user can check its claims.
- Keep decisions with the coordinator. If Herdr is unavailable for work that needs a visible worker, say so rather than silently using a subagent instead.
- Progress reporting is shared, not per worker: when the coordinator reports to a progress thread (such as an inbox thread), give each worker that thread's name and tell it to post there or report back to the coordinator, never to start its own. Separate work, such as another repository or another pull request, gets its own thread.
- Load `herdr` before controlling Herdr workers. It owns CLI syntax, topology, lifecycle, targeting, and safety. Concurrency is the user's call; follow any number they give.
- Keep overlapping file edits sequential. Give unrelated work a fresh session. Apply `staged-implementation` only when separate reviewable stages need sequencing.
- Name created agents with a unique `coord-` name and retain their returned pane IDs in this conversation. A name prefix alone does not establish ownership of panes from another run.

## Choose Models By Assignment

Treat model capability and effort as separate choices. Honour explicit user selections and host preferences. Otherwise propose a model for the assignment rather than copying the coordinator's model into every worker. Runtime and version still follow the launch policy below.

| Assignment | Starting point |
| --- | --- |
| Subtle correctness, security, concurrency or compatibility review | Strong reasoning model, high effort |
| Architecture decisions or diagnosis with competing explanations | Strong reasoning model, high effort |
| Bounded implementation with a settled design | Capable coding model, medium effort |
| Mechanical edits with exact instructions and independent files | Smaller model, low effort |
| Collect source references, logs or prescribed check results | Smaller model, low effort |
| Design regression checks for complex behaviour or investigate a flaky test | Stronger model, medium or high effort |
| Run a known command without interpretation | Background shell; no model needed |

- These are starting points, not model rankings or guarantees. Resolve current provider/model IDs and supported variants from the runtime. Use observed task results and host preferences to choose between candidates; do not infer speed or quality from a model's name alone. Keep personal model shortlists in the host's private configuration, not these shared skills.
- Include the model, effort and reason when you report what you launched. Do not default to maximum effort. Higher effort is useful for unresolved reasoning, not merely because a command takes a long time to run.
- Examples of independent work: frontend and backend tracing; implementation in disjoint modules; collecting primary-source evidence while another worker analyses the contract; a review and prescribed checks against a stable diff. A checker must report the revision or working-tree state it verified. Do not claim results from changing files as verification of the final changeset.
- For a justified independent review, a different model can provide another perspective. It is not proof of correctness: the coordinator still verifies each finding. Do not launch a reviewer after every edit or create voting loops.
- Escalate when a worker identifies unresolved ambiguity, cannot explain a failure, or repeats an unsuccessful approach. Pass its evidence to a stronger model or raise effort using the supported session switch within the task's scope. Keep the same worker for the same task; open a fresh session for genuinely independent work, not merely to change a model.
- Keep design, regression-test design and failure diagnosis separate from routine test execution. A smaller worker may run checks and collect failures without being authorised to weaken tests or make speculative fixes.

## Launch

Honour the requested runtime; otherwise match the coordinator's runtime and version. A runtime is separate from its internal agent profile. Herdr's `agent start --kind` selects the integration's default executable.

For a repository workspace, use the host's repository-launch skill when configured. Prefer its shared opener to recreating workspace selection and agent startup. Check live state to reuse the right workspace, retain the target pane ID, and distinguish newly created panes from reused shells for cleanup. Follow the opener's focus behaviour and restore the caller for background work when needed. When a model or effort variant is requested, use the host opener's selection options if it supports the requested runtime. Resolve ambiguity before starting the worker, and verify the selected model and variant before delivering the brief. Validate variants against that model's current catalogue rather than assuming names such as low or high are universal. For an existing worker, use the host's supported session-model switch only after confirming its live identity and the user's requested model; do not start a replacement worker merely to change models. For an effort-only change, retain its current provider and model and select the requested variant explicitly.

For an alternate runtime, verify the configured exact launcher in the coordinator before creating a pane. Use the host opener when it verifies that runtime and delivers the prompt after readiness. Otherwise launch without a prompt through the opener or `herdr pane run`, then verify the foreground `argv` with `herdr pane process-info` against the launcher or its documented exec target before prompting. Do not substitute a same-named executable from `PATH` or discover launchers inside the target pane. Keep machine-specific launcher paths in the host's configuration.

## Work And Collect

- After a server restart, Herdr reopens the exact session for agents that reported a resume command. Check live state and recent output before launching a replacement or re-sending a prompt.
- If the verified host opener already delivered the brief, do not send it again; wait for the agent when its result is needed. Otherwise prompt it directly, waiting for a dependent result. Use the `herdr` Code Mode tools (`agent_prompt`, `agent_wait`, `agent_get`, `agent_read`) when the host has them, or `herdr agent prompt` (with `--wait`) and `herdr agent wait`. Bound every wait with a timeout. For parallel work, run the waiting command through the host's background shell facility when it provides completion notifications, since a Code Mode wait blocks the turn; continue other ready work and inspect the result on notification.
- If the host lacks that facility, submit without waiting, do independent work, then wait for the agent when the result is needed. Avoid sleep/poll loops.
- Read state with `agent get` and results with `agent read --source recent-unwrapped`. A settled state is not proof the assignment succeeded. Check the returned work against its acceptance criteria and verification evidence.
- After a timeout, stalled prompt, blocked state, or unknown state, inspect the target before acting. A failed wait does not prove the prompt was not delivered; do not blindly resend it. Ask the user before answering approval/question UIs.
- When present, retain `agent_session` from get/list responses for the runtime's supported history or resume tools. It is optional and is not itself a transcript. If terminal reads miss output, use available native history; otherwise follow `herdr`'s temporary-file fallback. Do not require every worker to write a report.
- Use a separate read-only review only when requested or justified by a concrete risk. Give it `code-review` and the scoped evidence, verify findings, and return fixes to the owner without an automatic reviewer-fixer loop.

## Finish Or Continue

- When work moves to a successor session, send it the current scope, decisions, changed paths, checks, blockers, and exact session references directly. Use `handoff` only when work needs durable project notes beyond the live sessions.
- Before closing an owned pane, capture its useful result in the conversation and check its current identity, state, and outstanding work. Close only settled topology created by this run, unless the user asks to keep it. Leave blocked, ambiguous, or still-needed sessions open and report why. Verify closure through Herdr; no lifecycle-file write/read/delete cycle is required.
- Use `herdr-workflows` for recovery and worktree transfers. Pane cleanup is not permission to remove a checkout or discard uncommitted work.
- Keep consequential actions within the user's explicit authorisation, including commits and pushes. Resolve conflicting findings and verify changed behaviour before reporting accepted results, remaining blockers, and retained sessions.

Reference: [Herdr agent automation](https://herdr.dev/docs/agent-automation/) and [socket API](https://herdr.dev/docs/socket-api/). Use the installed CLI for syntax.
