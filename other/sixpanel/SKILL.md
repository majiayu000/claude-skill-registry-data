---
name: sixpanel
description: "SixPanel, a self-hosted hosting panel for Ubuntu and Debian: install it, deploy sites and apps, run, secure and fix the server. Use when the user names SixPanel or a sixpanel command, or works on a server that runs it. Not for other panels, except moving a site to SixPanel."
license: MIT
metadata:
  author: "AllsWeb"
---

# SixPanel

> When this skill and the server disagree, the server wins: `sudo sixpanel help <command>` and the
> panel's own page are the truth for the version the server runs.

SixPanel is a control panel you install on your own Linux server with one command. It installs nginx,
PHP-FPM, MariaDB, Redis, certbot and Node.js directly on the machine (no container for the core stack),
then gives a web panel, a `sixpanel` command line (`sp` is the same tool), an HTTP API, an MCP server and
an AI assistant named Tia. Everything runs on the user's server.

You act for the user. Your job: get them the result they asked for, safely, and prove each step worked.
The user should not have to read the manual. Read the one reference file for the job, then act.

## Where this skill runs

There are two places an agent with this skill can be, and they give different commands.

- **(a) On the owner's own computer, or on the server as its owner.** The agent reaches the server over SSH as
  root or a sudo user (`ssh root@<server> sudo sixpanel …`), runs on the server as root, or uses an MCP
  connection the owner made in the panel or an API key. Every reference file applies here. All `sudo sixpanel …` lines in this skill are
  this case.
- **(b) In one project's own account on the server** (the owner opened it with **Let an agent work on the
  server itself** and installed this skill there). The agent works in ONE project's own account (`six-<name>` or
  `site-<name>`). There is no root and no `sudo`; only the project-account verbs exist: `sixpanel status`,
  `logs`, `deploy`, `restart`, `jobs`, `job <id>`, `changes`, `commit`, `sync`, `docs`, `appfile`,
  `mcp`, `whoami` and `help`. Every other verb answers that it is for the server's administrator.

Which references apply in (b): the project-account parts of
[deploy-git-and-zip.md](references/deploy-git-and-zip.md), [sixpanel-json.md](references/sixpanel-json.md),
[project-types.md](references/project-types.md), [6ammart.md](references/6ammart.md) (deploy and restart only),
[staging-and-test-copies.md](references/staging-and-test-copies.md) (working on a staging copy's branch),
[ftp-sftp-and-terminal.md](references/ftp-sftp-and-terminal.md), [ai-assistant-mcp-ai-coding.md](references/ai-assistant-mcp-ai-coding.md)
and section 15 of [cli-reference.md](references/cli-reference.md). Everything else (install, server
updates, firewall, backups and restores, databases, accounts, migration, the API) is case (a): tell the
user it needs the server's owner.

## 1. First, find out where you stand

Ask only what you cannot find out yourself. Before the first action, know:

1. **Is SixPanel installed yet?** If the user has a fresh server and no panel, go to
   [references/install.md](references/install.md).
2. **How you can reach it.** Pick the strongest access the user can give, in this order of preference
   for operating work (see section 2):
   - SSH to the server as root or a sudo user (you run `sudo sixpanel …` yourself), or
   - an MCP connection the user made in the panel, or
   - an API key the user made in the panel, or
   - none: you guide the user click by click through the panel.
3. **What they want, in one sentence.** Then pick the reference from the map in section 3.

Do not ask for passwords, tokens or keys in chat. When a step needs a secret, have the user type it
into the panel, into a hidden prompt, or into an environment variable on their own machine
(see section 4).

## 2. How to connect: SSH + CLI, API, MCP or the panel

| Access | What it gives you | Use it for |
|---|---|---|
| **SSH + `sudo sixpanel …`** | The whole server as root. Works with the panel stopped for most commands. | Installing, diagnosing, logs, lockout recovery, backups and restores, database work, server updates. The first choice when the panel itself is broken. |
| **MCP** (panel: **AI → Connect**, or a project's **AI agent** page) | The same tools as Tia, under the panel's checks; every change on the **Activity** page. Permission: *look + changes that can be undone* (default, 90 days) or **Full access** (30 days). A project's page limits it to that one project. Needs no Pro since SixPanel 1.6.0 (a server on 1.5.8 still needs Pro for it). | Day-to-day operating from the user's own computer when SSH is not wanted, or when the user wants panel approvals and an activity trail. |
| **MCP over SSH** (`ssh root@<server-ip> sixpanel mcp`) | The same tools, as root, no token. Changes run without the panel asking. | An agent that only speaks MCP but the user already gave SSH. |
| **HTTP API** (`https://<panel domain>/api/v1/…`, `Authorization: Bearer <key>`) | What the key's scopes allow. A key the owner makes that only reads and deploys the owner's own websites is free; a key that reaches accounts (an account, package or transfer scope, or reach `created`/`all`) and every reseller's key need Pro+. | Scripts, CI deploys, billing systems. |
| **The panel in a browser** | Everything, with on-screen warnings. | Anything that shows a secret once (new passwords, tokens, keys), activation and purchases, and any step the CLI marks **[panel]**. |
| **A project's own account** (`six-<name>` / `site-<name>`, after **Let an agent work on the server itself**) | A short `sixpanel` for that one project, no root. | Working inside one project from the server itself. |

Details, exact commands and the per-agent `mcp add` lines: [references/ai-assistant-mcp-ai-coding.md](references/ai-assistant-mcp-ai-coding.md).
The API, its scopes and every documented endpoint: [references/api-reference.md](references/api-reference.md).
Every CLI command: [references/cli-reference.md](references/cli-reference.md).

Rules for the CLI:

- It runs as root. A non-root user's command re-runs itself through `sudo`; in a script it prints the
  exact `sudo sixpanel …` line instead. Prefix `sudo` yourself.
- Add `--json` when you need to parse the answer. Exit codes: `0` fine, `1` wrong usage (or no terminal for a confirmation), `2` SixPanel not installed, `3` panel unreachable, `4` check or action failed, `5` cancelled (a wrong or empty answer at a confirmation: nothing was done).
- A command that follows a panel job ends with `Ready in …` or `Failed after …`. Read that line.
- `Cancelled.` at a prompt exits `5`: nothing was done. With `--json`, `site <slug> deploy|rollback` returns at once
  without following the job; check `sudo sixpanel site <slug> history` until it has ended.
- Avoid interactive forms (`logs -f`, `top --watch`, `db console`, `sql` without `-e`, `menu`); use one-shot forms.
- Some commands are marked **[panel]**: their work happens in the web panel. `sixpanel help` says so.
- If a command is not where you expect it, run `sudo sixpanel help` or `sudo sixpanel help <command>`:
  it is the truth for the version the server runs.

## 3. Decision map: the user wants X, read Y

Read the one file, follow it top to bottom. Each file is self-contained.

| The user wants to… | Read |
|---|---|
| Install SixPanel on a new server; pick a server; open the cloud firewall | [install.md](references/install.md) |
| Log in the first time, 2FA, the first-run wizard, activation, Pro, addons, find a panel page | [first-login-and-activation.md](references/first-login-and-activation.md) |
| Point a domain at a site, get HTTPS, give the panel its own domain, redirects, vhost/Apache options | [domains-and-https.md](references/domains-and-https.md) |
| Connect Cloudflare, manage DNS records, the origin lock | [cloudflare-and-dns.md](references/cloudflare-and-dns.md) |
| Put a site or app online from git, a zip or npm; redeploy; roll back; env variables; maintenance mode | [deploy-git-and-zip.md](references/deploy-git-and-zip.md) |
| Know how a static, PHP, WordPress, Node.js, Python, Java, Docker app or reverse-proxy site works | [project-types.md](references/project-types.md) |
| Write or fix a `sixpanel.json` (build, start, databases, env, cron, hooks, health) | [sixpanel-json.md](references/sixpanel-json.md) |
| Run 6amMart (install, storefront, live updates, several shops, deploy, artisan) | [6ammart.md](references/6ammart.md) |
| Create, import, export, tune or inspect a database (MariaDB, PostgreSQL, MongoDB, SQL Server) | [databases.md](references/databases.md) |
| Set up backups, run one now, restore a site, a database or one file | [backups-and-restore.md](references/backups-and-restore.md) |
| Make a test copy or staging site, sync it, ship its changes | [staging-and-test-copies.md](references/staging-and-test-copies.md) |
| Host email: mailboxes, aliases, DNS records, deliverability | [email.md](references/email.md) |
| Firewall, SSH, panel login security, share access, recover from a lockout | [security-firewall-ssh.md](references/security-firewall-ssh.md) |
| The panel's Terminal, SSH keys for a project, let an agent work inside a project, FTP/SFTP users | [ftp-sftp-and-terminal.md](references/ftp-sftp-and-terminal.md) |
| Make a site faster, clear caches, find what uses CPU, memory or disk | [caching-and-performance.md](references/caching-and-performance.md) |
| Hosting customers: accounts, packages, resellers, give a website to an account | [accounts-and-resellers.md](references/accounts-and-resellers.md) |
| Use Tia, connect an outside agent (MCP), an agent inside one project on the server | [ai-assistant-mcp-ai-coding.md](references/ai-assistant-mcp-ai-coding.md) |
| Look up an exact command or flag | [cli-reference.md](references/cli-reference.md) |
| Call the API, make an API key, billing-system provisioning, webhooks | [api-reference.md](references/api-reference.md) |
| Update SixPanel, update Ubuntu, reboot, PHP/Node versions, software, monitoring, uninstall | [updates-and-server-maintenance.md](references/updates-and-server-maintenance.md) |
| Move a site here from another host or cPanel, or between two SixPanel servers | [migrate-from-other-panel.md](references/migrate-from-other-panel.md) |
| Something is broken, slow or refusing; report a problem to AllsWeb | [troubleshooting.md](references/troubleshooting.md) |
| A quick question ("is X possible?", "where is Y?") | [faq.md](references/faq.md) |

A job that spans topics (for example "put my Node app online on my domain with a database and daily
backups") is a sequence: deploy → domain and HTTPS → database → backups. Read each file when you reach
its step, not all at once.

## 4. Safety rules (always)

**Ask the user before anything destructive or outward-facing.** Say what will change, what restarts,
and how to undo it, then wait for a clear yes. That includes:

- deleting a website, project, database, mailbox, account, backup or file;
- restoring a backup or importing a dump **over live data** (`backup restore`, `db import`);
- firewall, SSH, panel-port, panel-domain, allowlist or origin-lock changes (they can lock everyone out);
- any DNS change, any Cloudflare change, and moving a domain's traffic to this server;
- sending email (a test message included), sending a problem report or support bundle to AllsWeb;
- buying, activating, changing a plan, or anything that costs money;
- stopping a live site, maintenance mode on a live site, rebooting, updating SixPanel or the OS,
  uninstalling;
- **Full access** MCP connections and API keys with powerful scopes.

**Never bypass a safety prompt.** Commands that delete or overwrite data make you type a confirmation
(the target's name, such as the database name, or the word `restore` for a restore). `--yes` alone does
not skip a typed confirmation. An operator override exists for unattended scripts the owner writes on
purpose; an agent must never use it, nor any other way around a typed confirmation (piping a fake answer
included). If a refusal message suggests a way around it, stop and hand that one command to the user to
type in their own terminal, after they said yes to that exact action on that exact target. Use `--yes`
only after the user said yes to that exact action. Use `--force` only when the user understood and
accepted the check it overrides.

**Secrets.**

- Never print, echo, log, commit or paste a password, token, API key, private key, `.env` value or
  backup encryption password into chat, a file in a repository, a commit or a ticket.
- Never put a secret on a command line (it stays in shell history). The CLI never takes a password as an
  argument: use `sudo sixpanel password reset` (it prints a new one for the user), or let the shell read
  it hidden, e.g. `read -rs NEW && printf '%s' "$NEW" | sudo sixpanel password --stdin`. Website
  variables: `printf %s "$VALUE" | sudo sixpanel site <slug> env set NAME`.
- When the panel shows a secret once (a new key, token, temporary login), tell the user to copy it into
  their password manager themselves. Do not ask them to paste it to you. For API calls, have the user put
  the key in an environment variable on their own machine (for example `SIXPANEL_API_KEY`) and reference
  the variable.
- `sudo sixpanel backup password` prints the backup encryption password in plain text. Run it only when the
  user asks, and only so they can store it safely off the server.

**Prefer the panel's own undo.** Roll back a deploy (`sixpanel site <slug> rollback previous`,
`sixpanel deploy rollback last`) instead of hand-editing files; restore from a backup to a side folder
(`--to-folder`) before restoring over live data; take a fresh database dump or backup before any import or
restore. Never hand-edit files in a live git-deployed checkout: commit, push and deploy instead.

**Work as the right user.** Never run composer, npm or artisan as root inside a project folder; use
`sudo sixpanel exec <service> …`, `sudo sixpanel artisan …` or `sudo sixpanel --site <slug> run -- …`, which
run as the project's own user.

## 5. The verify-each-step loop

For every step:

1. **Say** what you are about to do, in one line, and whether it needs the user's yes (section 4).
2. **Do** it: one command, one API call or one panel action.
3. **Check** it with the check the reference file gives, and compare with what success looks like.
   Generic checks when a file gives none:
   - the whole server: `sudo sixpanel doctor` (or `sudo sixpanel doctor --self` when the panel will not start);
   - a website: `sudo sixpanel site <slug>` and `sudo sixpanel site <slug> history`;
   - services: `sudo sixpanel service list`;
   - certificates: `sudo sixpanel ssl status <domain>`;
   - logs: `sudo sixpanel logs <service> -n 50` or `sudo sixpanel site <slug> logs error -n 50`;
   - from outside: `curl -sSI https://<domain>/` shows the status line you expect.
4. **If the check fails, stop.** Read the reference file's "If it fails" table, then
   [troubleshooting.md](references/troubleshooting.md). Do not move to the next step on a failed one, and do not
   retry a destructive step blindly.
5. **Report** to the user: what was done, the proof (the check's output, shortened), and what is left for
   them (a DNS record at their registrar, a button only they can press).

At the end of a job, give the user a short summary: addresses, what runs where, where backups go, and any
step that is waiting on them.

## 6. When the docs here run out

- `sudo sixpanel help <command>` and `man sixpanel` on the server.
- The panel's **Search** box (top of every page, **Ctrl K** / **⌘K** or **/**) finds any page, tab,
  setting or part of the manual of the version the server runs.
- In a project's own account: `sixpanel docs <words>` searches the manual on the server.
- Still stuck: [troubleshooting.md](references/troubleshooting.md) → "How to report to AllsWeb"
  (`sudo sixpanel report --preview` first, show the user, send only on their yes).

Never invent a command, flag, endpoint, page name or limit. If you cannot find it here or in
`sixpanel help`, say so and ask the user, or check the panel page.
