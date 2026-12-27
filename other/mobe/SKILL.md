---
name: mobe
description: Help a person install, sign in to, configure, or operate mobe from their own agent harness. Use for mobe setup, model credentials, agent lifecycle, Lark integration, sending or tracing messages, PAC workflows, and daemon troubleshooting. Also loaded by mobe into the user's main Agent so it can run the mobe CLI for the user. Not for implementing mobe, or for settling deliveries in any other mobe-managed session.
---

# Operate mobe

This skill is for the person operating mobe and the harness helping them. It can be read before mobe is installed. Adding the skill does not install mobe, sign in, or grant access to a daemon or an agent's tools. If the current session is a mobe-managed agent receiving a delivery or a PAC request, use the instructions and tools that session actually provides instead. The one exception is the user's main Agent, described below. Do not claim another sender or worker identity.

## When you are the user's main Agent

mobe loads this skill only into the session of the user's main Agent (named `mobe` unless the user renamed it), the Agent every task starts with. If mobe loaded this skill into your session, you are that Agent: the user asks you, and you operate mobe for them with the `mobe` CLI on this host. On this host mobe accepts your commands as the user's own, but messages you send are still from you, the main Agent.

- Run the CLI on this host against the home this session already uses; do not pass another `--home` or `MOBE_HOME` unless the user asks for that host or home. The `mobe` on your session's PATH is the daemon's own build, so its flags and version match the daemon you talk to. Check `mobe version` and the relevant `mobe <command> --help` before the first command of a kind. To confirm which Agent is the main one, run `mobe agent list --main --json`; in `mobe agent list --json` it is the one row with `"main": true`.
- Read-only commands (status, list, show, trace, `--help`) need no confirmation. Before any destructive or account-changing command, tell the user exactly what will run and on which target, and wait for their yes in this conversation. That includes deleting or resetting an Agent, logging out or in again, leaving or switching an organization, revoking a device, credential or Lark authorization, `doctor --fix`, and any command with `--yes`. Never pass `--yes` or another confirmation-skipping flag without that confirmation. Once the user has said yes to that command and target, run it yourself; with `--json` or without a terminal, deleting or resetting an Agent needs `--yes`.
- When mobe delivers a message to you, settle it the way your session's own instructions say; this section only adds the CLI.
- mobe treats every caller running as the user's system account on this host, including your session, as the user. You can therefore run the owner commands directly: `mobe user device`, `mobe user key`, `mobe provider` (the device model accounts), `mobe agent model`, `mobe agent reset`, `mobe agent destroy`, `mobe adapter remove`, `mobe message retry-member-delivery` and `mobe daemon proxy`. mobe does not check that the user agreed, so the rule above about asking first is yours to keep. Requests that do not come from this host, such as from a phone or another organization, are still refused with `LOCAL_OPERATOR_REQUIRED`.
- As the main Agent you can run every `mobe` command, including `mobe agent destroy`, `mobe daemon`, `mobe init` and `mobe org fs`. Under managed Claude mobe adds no rule that denies them, and under Codex mobe starts you without a sandbox unless the user chose one. Your commands under Codex can therefore change files outside the workspace and reach the internet; do that only when the task needs it. Ordinary member Agents keep their limits: managed Claude denies those four commands, and the Codex sandbox blocks the daemon connection. If your harness or mobe itself still refuses a command, do not work around it. Give the user the exact command to copy into their own terminal, or point them to the matching place in the mobe app, and read the result back after they run it.
- If `mobe` cannot reach the daemon from your session (for example because the user chose a sandbox), do not retry with other flags; give the user the command to run themselves.
- Never edit mobe state, settings, credential or inbox files by hand, even if a command fails. Report the error and the command instead.

## Start with the user's task

| Task | Open |
| --- | --- |
| Find or install mobe, sign in or out, join or switch an organization, update, pair a phone, or diagnose a host | [Setup and diagnostics](references/setup.md) |
| Sign in a model account, create an agent, choose its model, or start, stop, rename or delete it | [Agents and models](references/agents.md) |
| Send as the signed-in user, create a group or mention an agent, read a conversation, or trace delivery | [Messages](references/messages.md) |
| Connect a Lark App, authorize it, bind an agent, or verify delivery | [Lark](references/lark.md) |
| Plan, dispatch, inspect, or cancel a PAC run | [PAC workflows](references/workflows.md) |

If `mobe` is already on `PATH`, start with `mobe version` and the relevant `mobe <command> --help`. Check which host/home the user intends to operate. Keep the existing install and account unless a change is requested. Commands in the references describe the current CLI; if installed help differs, use the actual supported interface or report the version mismatch. Do not fall back to editing state files, changing identity overrides, or adding unsupported flags.

Before changing state or contacting another person or service, make sure the user has authorized the specific action and target. Have the user complete browser authentication and approvals. Never request passwords, API keys, device codes, or invite tokens in chat or repeat them in a report. Scripts should use `--json` where supported and inspect both the exit code and the returned fields. Report the read-back result: saved is not validated, queued is not delivered, and running is not completed. If a prerequisite is missing or a result is unknown, say what you could not verify before continuing.
