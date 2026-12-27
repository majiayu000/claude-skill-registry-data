---
name: mxp-usage
description: How to work through MXP (his model extension protocol gateway) instead of plain shell and one-off tools - mem0 for memory, graphify to read code, codemode for bash and TypeScript runs and saved snippets, forge for git, bstruct for skills, the adapters (web search, licence, Gmail and so on), the sandbox limits, the nudges, and how to log friction. Use for any task in the MXP repo, whenever a mcp__mxp__* tool is connected, or when he says MXP, codemode, graphify, mem0, snippet, adapter, nudge, "uzywaj MXP".
metadata:
  priority: "1"
  tags: "#mcp #mxp #codemode #graphify #memory #agents #workflow #tokens #domain-meta"
  requires: "mcp:mxp ?skill:workflow ?skill:code ?skill:rules"
---

# mxp-usage

His standard (2026-12-24, said six times: "0 sztywno basha, tylko codemode bash+ts i wszystkie te adaptery",
"powinienes serio uzywac tego MXP, szczegolnie pamiec, codemode i graphify, to nasz standard"): everything goes
through MXP. Build the adapters, use them, write down every friction so it is clear what to fix.

## The four front tools

`mcp__mxp__search` (find a tool by words) -> `describe` (exact signature) -> `call` (`tool: "server.tool"`, `args: {...}`),
`status` (health, calls, errors per server). Servers start cold on first use. The answer to `call` may end with a
`hint:` line: it names a better tool for what the code did by hand; take it.

## What to reach for

| Need | Use |
|---|---|
| What did I learn or decide before | `mem0.search` (`agent_id: "mxp-dev"`) at the start of every task, before asking him |
| Find or read code, who calls what | `graphify.find`, `show`, `links`, `map`; `project` = a path, required |
| Run bash or TypeScript, build, test, curl | `codemode.run` (`lang`, `cwd`, `net`, `timeout_s`) |
| A command typed twice | `codemode.run` with `save_as`, then `snippet=NAME` and `args` |
| Git reads, commit, push, PR | `forge.repo`, `blame`, `find`; writes only `forge.change` (`path` = local dir, `files`, `msg`, `confirm: true`) |
| Skills, playbooks, hooks as records | `bstruct.find`, `get` (digest, then `part=`), `put`, `rate` |
| Notes that link and cite | `llmwiki` |
| Web search, page text | `adapters.websearch.search` (ddg may hit a bot check: searxng or brave), `mediactx.read` |
| Licence of a package | `adapters.license.ask('MIT')` (not mediactx) |
| Documents, images, video, meshes, fonts | `mediactx` (`read`, `probe`, `edit`, `make`) |

Inside `codemode.run` TypeScript: `tools.server.tool({...})` calls any gateway tool, `await adapters.list()` names the
adapters (async, without `await` it prints `{}`; loaded only when the script names them), `omni.llm.ask` is the model router. Bash has `mx server.tool '{json}'`.

## Start of a task

1. `mem0.search` with the words of the task; read the hits that match, they are earlier frictions and decisions.
2. `graphify.find` for the symbol or file before opening anything; `show` for the body, not `cat` or `sed`.
3. Then act. A step done twice becomes a snippet.

## Sandbox facts (checked 2026-12-24)

- Disk is read-only except `cwd`. Set `cwd` to the folder you write in (the repo root for builds, backups into
  `target-dev/`). `~/.config`, `~/.claude` and the scratchpad are read-only: edit those with the Edit tool.
- Output is cut at 16 KiB per stream: send a long log to a file and grep it.
- No network unless `net: true`. Secrets folders are hidden.
- Do not build `codemode` inside `codemode.run` (it kills the run): `CARGO_TARGET_DIR=target-omni`, or a separate shell.
- `mxp status` in the sandbox says "not running": ask the gateway with `mcp__mxp__status`.
- A client session talks to the daemon it was started with; after a new binary is swapped the live daemon
  (REST 9191, token in `~/.local/state/mxp/rest.json`) is newer than the session's tools until the client restarts.
- A server may call other servers (`tools.x.y`) but not itself, not in a loop, not deeper than 4; the audit shows `via NAME`.

## Plain Bash is left for

The daemon wrapper (`mxp stop|start|restart|status|log`), REST calls to the live daemon from outside the sandbox,
`sudo` (he runs it with `! cmd`), and writes outside `cwd` that no MXP tool can do. Nothing else. The hook
`prefer-mxp` (client) and `hint:` lines (gateway) remind you; both log to `~/.local/state/mxp/nudges.log`.

## Write down friction

Every error or clumsy step with an MXP tool: `mem0.add` with `agent_id: "mxp-dev"`, `kind: "experience"`, facts with
`text` and `trigger` (the words a later search would use), and a line in `docs/ROADMAP.md` of the MXP repo when it
is work to do. Do it when it happens, not at the end. Example (2026-12-24): "codemode showed 0 saved snippets: cargo
test, publish-check and deno test were re-typed every time" -> snippets `ctest`, `pubcheck`, `deno-adapters`.

## Agents

At most two at once. Tell each to use MXP the same way and to log friction to mem0. Verify its report yourself
through MXP (tests, publish-check) before committing; commit explicit paths with `forge.change`.

## Before a public push

`snippet=pubcheck` (publish-check). Accepted findings: the public name `Gucixdev`. Fake secrets are built at runtime
or carry `publish-check: ok`.
