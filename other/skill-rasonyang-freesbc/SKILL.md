---
name: freesbc
description: Operate FreeSBC, a SIP/WebRTC session border controller. Load it to change, restart, upgrade, monitor or troubleshoot it, add a carrier, work out why a call failed or dropped, or report a FreeSBC bug. Not for installs.
---

Docs (`cli.md`: commands; `config.md`: every key) are in the binary. `freesbc docs` lists the pages, `freesbc docs PAGE` the sections with their size; this prints one section (no `-c`, no `--json`):

```sh
freesbc docs troubleshooting "A phone cannot register"
```

Scope: what the switch behind it does well (carrier accounts, per-carrier limits, duration caps, toll-fraud rules, CDR, line failover) stays there ("Scope rule" in `edge.md`): say so.

## Rules

- Change the config only with `freesbc config`, `carrier` and `switch`. Never write, copy, move or restore the YAML file. `freesbc run` is the service: never by hand. If it is stopped (`systemctl is-active freesbc`), ask the person, then `systemctl start freesbc`.
- Always pass `-c` (packaged: `/etc/freesbc/freesbc.yaml`) and `--json`. Run as root, or as `freesbc` to ask the running process (`diag` and `drain` too). After `sudo`, use `/usr/local/bin/freesbc`.
- If the config uses `${VAR}` (error `env_undefined`), add `--env-file /etc/freesbc/freesbc.env` to `diag`, `check`, `config`, `carrier` and `switch`. Never open that file.
- The switch's firewall must admit FreeSBC's IP (`private.ip`) and no other source on every SIP port, phones' included ("Switch-side requirements" in `edge.md`). Admitted is not trusted: no ACL may trust that IP on a port phones or browsers use, or their calls, also from it, bypass digest authentication. A carrier-only port (`edge.switch_carrier_port`, or `edge.switch` if only carriers can connect) may skip authentication. Asterisk's `identify` ignores ports: if phones or browsers connect, never match that IP, not even for a carrier port; have no `[anonymous]` or `[anonymous@DOMAIN]` endpoint. A carrier's endpoint must have no `auth=` (or its calls get 401). Never point an `identify` with `match_request_uri` at an endpoint without `auth=`. Give that endpoint `identify_by=header`: `username` (in the default) and `auth_username` let a caller in by sending the endpoint's name. Match `X-FreeSBC-Carrier`, with `header` first in `endpoint_identifier_order` and no `ip` or `anonymous` (`header,username,auth_username`). The order alone is not safe: methods left out still run. On an upgrade or new carrier, if the switch is Asterisk (ask), have the person check this: our example up to v0.9.9 lacks `identify_by=header`; no upgrade changes the switch.
- Read the config with `config get KEY`, `carrier list|get NAME`, `carrier source list` and `switch list`. Ask the running process with `status`, `reload` (loaded is not live: read `restart_required`), `calls`, `registrations` and `bans` (20 entries each without `--limit`: read `truncated`). One carrier's calls: the `jq` line in `cli.md`.

**When something is wrong, run `freesbc diag -c /etc/freesbc/freesbc.yaml --json` first**: read `result.findings`, then `config` and `runtime`. For a failed or dropped call read `journalctl -u freesbc`: `call ended` (`reason`, `terminated_by`) ends a confirmed call, `invite failed` one that never connected. Then the symptom table in `troubleshooting.md`.

## Change

1. Read the current value, to undo.
2. Run the command with `--dry-run`. Show the person `result.diff`, `result.reload.class` and `warnings`. Wait for a yes.
3. Go by `class`. `hot`: live once written; run it with `--apply` instead. `restart`: write it only during a restart the person agreed to: any later restart applies it. `unknown`: the file was already invalid; tell the person.

`config set KEY=VALUE` (`shield.rate_limit`: without `per_ip` all sources share one limit), `config unset KEY`; `carrier add|update|delete NAME` (`--host`: the host:port the switch puts in the Request-URI, byte for byte), `carrier source add|delete PREFIX`; `switch add|delete IP:PORT`, `switch drain|undrain IP:PORT` (maintenance; its calls go on: free after at least one registration interval, once the person confirms it has no calls; "Multiple switches" in `edge.md`), and `switch update` (swap nodes, `--carrier-port`). The last undrained node cannot be drained. With one node, offer `freesbc drain on` (ask first: see Restart), `drain off` after the work. Client calls still come in: the node may never be free. While it is down, calls and registrations through it fail. The person decides when to start. A renewed or missing carrier `ca_file` or client pair: once in place, run `reload`, not `--apply`.

Exit 0 and `result.reload.applied` true: live. To undo `config set`, set the old `value`, or `unset` the key if `set` was false. On the switch, a carrier's outbound proxy is FreeSBC (`edge.md`; single-IP host: `single-ip-carrier.md`).

## Exit codes

| Exit | `errors[].code` | Next step |
|---|---|---|
| 1 | `read_failed`, `yaml_syntax`, `unknown_key`, `env_undefined`, `env_malformed`, `invalid_config`, `unsupported_yaml`, `write_failed`, `file_exists`, `check_failed`, `failed` | Read `errors`, fix the input. `unsupported_yaml`: show the person the error; stop. |
| 2 | `usage` | Fix the command line. |
| 3 | `already_exists`, `not_found`, `file_changed`, `lock_timeout` | `already_exists`: read the entry; change it only if the person wants it. `not_found`: check the name. Else start again at `--dry-run`. |
| 4 | `risk`, `apply_needs_restart` | Nothing was written. `risk`: tell the person; on a yes, add `--confirm-risk` with the code in `errors[].confirm`. `apply_needs_restart`: see Restart. |
| 5 | `not_running`, `no_response`, `permission_denied`, `instance_mismatch` | No answer for this file, nothing written. Run as root, check `-c`, read `hint`: never assume it is stopped. |
| 6 | `reload_failed`, `not_in_sync`, `wait_timeout` | From a change (`result.written` true) or a `reload` after it: read below. From `drain on`: see Restart. Else do not undo, change or restart anything: read `errors`, `status`, `diag` and the log; tell the person. `wait_timeout`: it runs but is not ready. |

Exit 6 after such a change: the file HAS changed and stays so. Go by `errors[0].code`. `not_in_sync`: run `reload` first. Exit 0: do not undo; read `restart_required`. `not_in_sync` again, or exit 5: tell the person; to take it back, undo without `--apply`. `reload_failed`, from the change or that `reload`: tell the person the key the other `errors[]` name. Another carrier's certificate file: do not undo (the change may be live); they fix it, you `reload`. Else `reload` if they fix a cause outside the YAML, or undo with a command and `--apply`. An undo that exits 4 or 5 wrote nothing: run it without `--apply`, then `reload`.

## Restart

A restart ends every call and drops registrations and bans. `freesbc drain on` answers 503 to new carrier calls and to `OPTIONS` pings from carriers, or from the switch to them or FreeSBC: a carrier may disable the trunk. Say so; do neither until the person agrees. Upgrades: "Restart and upgrade on one node" in `install.md`; with a standby, `two-node.md`. After one, replace this copy with the new `freesbc skill`.

```sh
sudo -u freesbc /usr/local/bin/freesbc check --deploy --local-addresses -c /etc/freesbc/freesbc.yaml --json
freesbc drain on -c /etc/freesbc/freesbc.yaml --wait 5m --json
# a restart-class change now, without --dry-run and --apply
# the same check again
systemctl restart freesbc
freesbc status -c /etc/freesbc/freesbc.yaml --wait 60s --json
```

On `wait_timeout` from `drain on` it stays on: ask: restart anyway (for switch maintenance: start the work, no restart) or `drain off`? If the first `check` fails, do not drain; if the second fails, do not restart: undo the change, then `drain off`.

## A bug in FreeSBC

Only if `diag`, the log and the symptom table show no cause in config, switch or network, or FreeSBC crashed or logged a panic or `media_fault`: draft a bug report in that answer, unasked.

- Where, on https://github.com/rasonyang/freesbc: `/security/advisories/new`, private, for a crash, panic or `media_fault`, or a way for an outsider or carrier to stop others' calls, get in, be treated as the switch, hijack or overhear calls or registrations, or get credentials, also when unsure. Else `/issues/new?template=bug.yml`, public.
- What: the end of "Failures" in `agent-install.md`. In both, replace every password, key, digest, phone number, address and user, display, host, domain and carrier name: each value its own stand-in, the same everywhere. Search the draft for the real values, then show it all and say if it is public.

## Stop and ask a person

Never on your own: say what and why, and wait.

- Draining, restarting or stopping a service carrying calls.
- A firewall, security-group or NAT change.
- Any change on the switch.
- Any secret: `admin.password_hash`, TLS private keys, carrier credentials. Never ask for, print or put one in the conversation, a command line or a log. The person puts them in `/etc/freesbc/freesbc.env` or on disk and runs `freesbc hash-password`.
- A test call or anything else on live traffic.
- Sending a bug report in any way, also a prefilled link, without a yes to the exact text. Never ask for a token.
- Probing: sending any traffic (also one SIP probe or registration), capturing packets, or reading anything outside FreeSBC's own files and logs.

Reading config and logs, `diag`, `status`, `calls`, `registrations`, `bans`, `check` and `--dry-run`, need no approval. `reload` can put a changed certificate live: a yes to the change it completes is enough.
