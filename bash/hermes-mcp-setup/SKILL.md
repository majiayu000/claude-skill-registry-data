---
name: hermes-mcp-setup
description: "Connect MCP servers to Hermes (stdio, OAuth)."
version: 0.1.1
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [hermes, mcp, setup, davinci-resolve, oauth]
---

# Connecting MCP servers to Hermes

## When to Use

Load when the user asks to connect, re-connect, add, or repair an MCP server in
Hermes (`davinci-resolve`, Descript, HyperFrames, or any other stdio/OAuth
server), when `hermes mcp list` shows a server missing or disabled, or when MCP
tools the user expects are absent from the session. For Resolve-side tool
selection and safety rules, use `resolve-mcp` alongside this.

`hermes mcp add` is **interactive**. Run it as a PTY background process and answer
prompts with `process_manage`; a plain foreground call times out on stdin that is
never sent. Tools added this way are loaded with `/reload-mcp` in the current
session, or on the next session start.

## Procedure

1. **Inventory first.** `hermes mcp list` and `hermes mcp catalog` — the catalog
   covers a fixed curated set; everything else needs an explicit `--url` or
   `--command`. Check whether the server is already registered before adding
   (a re-add prompts "already exists. Overwrite? [y/N]" and defaults to No).
2. **Launch** (stdio example, global flags before `--args`):
   ```
   terminal(background=true, pty=true,
     command="hermes mcp add <name> --env KEY=VALUE ... --connect-timeout 120 "
             "--command <exe> --args <script.py>")
   ```
   OAuth/HTTP example: `hermes mcp add <name> --url <endpoint> --auth oauth --connect-timeout 600`.
3. **Answer prompts in order** with `process_manage(action="submit", data=...)`:
   overwrite? → `y`; `Enable all N tools? [Y/n/select]` → `Y`. Submit appends
   Enter; `write` with a bare `\n` does not land a line terminator on a Windows PTY.
   Poll with `wait`; a timeout while `process_running: true` means keep waiting.
4. **OAuth servers** print an authorize URL and open the browser, then wait on a
   loopback callback. Tell the user to finish the consent in the browser and keep
   polling; the CLI also accepts the redirect URL pasted into its stdin as a
   fallback, and `skip` abandons that server. Re-open the consent page yourself
   (`python -c 'import webbrowser; webbrowser.open(<url>)'`) when the user says it
   never appeared — `cmd.exe /c start` splits the URL at `&` and silently opens
   nothing.
5. **Hand over the authorize URL, not just "check your browser".** The user acts
   on a URL: print the full `https://.../authorize?...` line in your reply (and
   re-open it) so a mis-click or a stale tab is recoverable in one turn.
6. **Verify** — read the saved block back and probe the tools (see below). Never
   report a server connected on the strength of the CLI's success line alone.

## Pitfalls

- **`--args` is `argparse.REMAINDER`: it swallows every following token.** Put
  `--env`, `--connect-timeout`, `--auth`, `--url` BEFORE `--command/--args`.
  Wrong order silently writes those flags into the server's `args` list and
  drops the `env` block, so the server spawns without its environment — the
  add still reports success because the probe tolerated the extra argv.
- **Always read the `mcp_servers` block back after saving** and confirm `env`
  landed under the server, not inside `args`.
- **`hermes mcp login <name>` only works on a server already registered in
  config.** It looks the name up and exits `Server '<name>' not found in config`
  otherwise, so the first connection must go through `hermes mcp add`, which
  writes the entry; `login`/`reauth` are for token refresh after that.
- **An OAuth add that never reaches consent writes nothing.** `add` saves the
  entry only after the probe succeeds (or after you accept "Save config
  anyway"), so a timed-out callback leaves no server to `login` to.
- **The loopback callback window is finite (default 300 s) even when
  `--connect-timeout` is raised.** `--connect-timeout` bounds the probe, not the
  consent wait; a user who needs longer needs `oauth.timeout`, and an agent-run
  flow should be handed back to the user rather than polled into the timeout.
- **A consent page the user says they approved can still time out: the callback
  carried a `state` from an older flow.** Each retry mints a new `state`, and the
  callback listener records whatever arrives — it is the token exchange that
  rejects the mismatch, so nothing prints and the process just runs out the
  window. Symptom: the user reports "Authorization Successful" (or pastes a
  callback URL) while the flow is still waiting, and a `TIME_WAIT` socket sits on
  the callback port. Fix: kill the flow, re-run it, and tell the user to close
  every earlier consent tab and use only the newest URL. A pasted callback URL
  is only usable if its `state` matches the flow currently listening.
- **Kill a pending agent-run OAuth flow before telling the user to run the CLI
  themselves** — the loopback listener holds its port, so their own `hermes mcp
  add`/`login` cannot bind it.
- **A server that was working can be registered with a stale path** (a moved
  checkout, another user's home). Verify the command and every arg exists on
  disk before adding; `hermes mcp test <name>` after saving.
- **`hermes mcp add` can hang after the tool-selection prompt** (observed on
  Windows with the Desktop app running: the prompt prints, the answer lands,
  then nothing is written and the process never exits). Kill it and write the
  entry with `hermes config set mcp_servers.<name>....`; a completed browser
  flow has already left its token in `$HERMES_HOME/mcp-tokens/`, so the server
  still connects and discovers tools.
- **Do not hand-edit `config.yaml`** for MCP entries; `hermes mcp add` validates
  and writes them.

## Verify before reporting

1. `hermes mcp list` shows the server `enabled` with its tool count.
2. `hermes mcp test <name>` connects and discovers tools.
3. Run the skill's `scripts/verify_mcp_config.py` (spawns each configured stdio
   server, does the MCP handshake, prints tool names) when the CLI output is not
   enough — e.g. after fixing an `env` block.
4. For a Resolve server, `resolve_control get_version` read-only probe.

## Recipes

Exact commands, endpoints, and per-server environment for the servers this
project uses: `references/server-recipes.md`. The reference also carries the
DCR repair recipe for OAuth providers that reject Hermes' CIMD client identity
(Descript and other Stytch-backed servers).

Expected tool counts for the servers in this project (sanity-check
`hermes mcp test`): `davinci-resolve` ~37, `descript` 19, `hyperframes` 18. A
probe that returns a different order of magnitude means the wrong server or an
unfinished auth, not a working install.
