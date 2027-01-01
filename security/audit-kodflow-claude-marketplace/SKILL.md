---
name: audit
description: 'Check this Claude Code installation: every skill, agent, hook, script and MCP server is present, well-formed and reachable, and the knowledge base is fresh. Scores seven dimensions and names the files at fault.'
when_to_use: Use when a kodflow skill, agent or hook misbehaves, after updating the kodflow plugins, or when forge access fails. For installation, settings or usage problems use /doctor.
argument-hint: '[--fix] [--dimension agents|skills|hooks|mcp|settings|security|knowledge]'
model: inherit
effort: low
allowed-tools:
- Read(**/*)
- Glob(**/*)
- Grep(**/*)
- Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/audit/scripts/audit.py:*)
- Bash(python3 ~/.claude/docs/reindex.py:*)
- Bash(jq:*)
- Bash(ls:*)
- Bash(command -v:*)
- Bash(claude mcp list:*)
- Bash(gh auth status:*)
- Bash(glab auth status:*)
- Bash(chmod +x:*)
- Bash(mkdir -p:*)
- mcp__github__get_me
- mcp__gitlab__list_projects
---

# /audit — kodflow installation health

$ARGUMENTS

Checks the kodflow components that actually run, not the project. Every check is
a file that must exist or a reference that must resolve, computed by a script, so
two runs on the same machine give the same score.

## Which check

| Problem | Command |
|---|---|
| Installation, PATH, settings that do not parse, slow hooks, unused extensions | `/doctor` (`claude doctor` outside a session) |
| Outdated or contradictory wording in skills and agents | `/doctor prompt-audit [path]` |
| Cost and usage of skills | `/skill-doctor` |
| Manifest and unreadable or missing frontmatter of one plugin | `claude plugin validate --strict <dir>` (it does not report unknown agent keys, ignored agent fields or dead module links) |
| Components and token cost of one plugin | `claude plugin details <name>` |

What stays here: references that must resolve across kodflow plugins (module
links, `plugin:skill` names, agent names), agent keys the loader ignores, hooks
whose command resolves to nothing, forge access end to end, credentials in git
remotes, the freshness of the knowledge base.

## What is audited

The script reads, in this order: the `installPath` of every enabled plugin
(`claude plugin list --json`, once per path even when listed for two scopes),
then `~/.claude/{agents,skills}`, then `<project>/.claude/{agents,skills}`, the
project being the repository of the current folder. The copy installed for Codex
also reads `${CODEX_HOME:-$HOME/.codex}/{agents,skills}`, not the agents of Codex in
TOML: say that these are not checked. In each root it reads
`agents/**/*.md`, `skills/*/SKILL.md` with their supporting files, the hooks and
the MCP servers, those that a plugin manifest declares included. The `roots` it prints give the count per root: show them.
A dimension with nothing to look at is `skipped (nothing found)`, never 100, and
stays out of the average.

## Run

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}"/skills/audit/scripts/audit.py --validate
```

Add `--dimension NAME` once per dimension named in the arguments, from
`agents skills hooks mcp settings security knowledge`; never paste the user's
text into the command. The output is one JSON object: `roots`, `notes`,
`dimensions` (`name`, `status`, `score`, `checked`, `faults` with `path`, `line`,
`code`, `message`, `plugin`) and `overall`. Show every note. Exit 0 no fault, 1 faults, 2 usage error.

`agents` and `skills` score the share of their files that have no fault: one bad
skill among twenty costs five points, however many faults it holds. `hooks`,
`mcp`, `settings` and `security` lose fixed points per fault; `knowledge` loses
the share of its expired documents, and half the share of the stale ones.

The script covers, per dimension:

| Dimension | Checks |
|---|---|
| agents | frontmatter on line 1, `name` and `description`, keys the loader ignores (`teamRole`, `teamSafe`, `context`, `allowed-tools` are not agent fields; `hooks`, `mcpServers`, `permissionMode` are ignored on a plugin agent), `model`, kodflow agent names that resolve |
| skills | frontmatter, 1,536 characters of description, 500 lines and 20,000 characters, backticked `*.md` paths and relative Markdown links that resolve (a bare name that resolves to nothing is a note, no point lost), kodflow skill names that resolve, supporting files included, `claude plugin validate` for each plugin with a manifest (a broken agent or hooks file counts in its own dimension) |
| hooks | each hook command of the plugins, of `settings.json` and `settings.local.json`, yours and the project's, resolves to an executable; a command it cannot follow is a note to read by hand, never a fault |
| mcp | commands of `~/.claude/mcp.json`, `.mcp.json`, plugin `.mcp.json` files and manifests resolve; one with an unknown variable is a note |
| settings | `settings.json` and `settings.local.json` parse; `env` values are strings |
| security | no git remote embeds a credential, push address included (path only, never the URL), under `$CLAUDE_CODE_HOME`, else `~/Projects`, else the parent of the main checkout, one and two levels down; the folder and the number of repositories are printed |
| knowledge | `INDEX.json` is newer than its sources; the age of each document today; expired ones are named |

A name of a kodflow plugin that is not enabled here is a note, never a fault: do
not install a plugin for it unasked.

## What the script cannot do

**MCP servers.** Use both sources with equal weight. `claude mcp list` covers
every registered scope; it connects to each server to test it, so say so. A
server of `~/.claude/mcp.json` is "loaded by super-claude" and does not appear in
`claude mcp list`: the script already checked that its command resolves. Print the
remedy "start with `super-claude`, or `claude mcp add --scope user`" only when
the current session lacks a server of that file. A missing file is a note, not a
fault. The `mcp` score is the script's, minus 20 per server that fails in `claude
mcp list` and is not already a fault, never under 0. When the script skipped `mcp`
and `claude mcp list` shows a server, start from 100: the dimension is scored, and
counts in `OVERALL`. No server in either source is `skipped`.

**Forge access.** GitHub and GitLab are driven through their MCP first, their CLI
last, never through Claude in Chrome. Check it end to end:

```bash
claude mcp list 2>&1 | grep -iE '^(github|gitlab)\b'
if command -v gh >/dev/null 2>&1; then gh auth status 2>&1 | head -3; else echo "gh missing: install it, then gh auth login"; fi
if command -v glab >/dev/null 2>&1; then glab auth status 2>&1 | head -3; else echo "glab missing: install it, then glab auth login --hostname <host>"; fi
```

A `github` or `gitlab` server absent, failing to connect, or answering 401 to one
cheap read (`mcp__github__get_me`, `mcp__gitlab__list_projects` with `per_page: 1`)
costs 15 points of the `mcp` score, in place of the 20; when `mcp` is `skipped`,
report it apart, with no score. Report the steps: add the server from `mcp/mcp.example.json` of
kodflow/claude-marketplace, set its token (`GITHUB_PERSONAL_ACCESS_TOKEN`, or
`GITLAB_PERSONAL_ACCESS_TOKEN` and `GITLAB_API_URL` for a self-hosted instance)
in the environment the server reads, then `/mcp`. Name what is missing; never
print a token. `gh` or `glab` absent or not logged in: `gh auth login`, `glab auth
login --hostname <host>`, the last resort for pipelines, jobs and traces. A forge
the user does not use is noted, not scored. Then compute `OVERALL` again with the
new `mcp` score.

**Knowledge base.** Give the `fresh`, `stale` and `expired` numbers of `counts`, in
the `knowledge` dimension. `python3 ~/.claude/docs/reindex.py --check` counts the
documents on disk: another `count` than `checked` means that the index is old.

## Dashboard

Print one row per dimension: score, and the counts that explain it (objects
checked, faults, files at fault by path, with the `plugin` of each when it does
not end with `@kodflow`). `OVERALL` is the script's `overall`, the rounded average
of the scored dimensions, computed again when the `mcp` score changed. Add `skipped (nothing found)` rows as they are. Then:

```
  Act on
    1. [security]  <repo> the push address of <remote> embeds a token: rotate it, then
                   `git remote set-url --push <remote> <clean-url>` (without `--push` for
                   the fetch address) and use a credential helper
    2. [skills]    <path>:<line> a module link does not resolve
  --fix would repair: <what the table below allows, or nothing>
```

A score with no path is not actionable. If the report holds at least one fault,
end with the command that fixes each one, from the second table.

## What `--fix` may do

| Fault | Command | Never |
|---|---|---|
| `hook-not-executable` under `~/.claude` or the project | `chmod +x <path>` | a file under `~/.claude/plugins/` |
| `index-stale` | `python3 ~/.claude/docs/reindex.py` | |
| `~/.claude/docs/learned` missing | `mkdir -p ~/.claude/docs/learned` | |
| any fault under `~/.claude/plugins/` | none: an update replaces the cache. Print `claude plugin update <name>@<marketplace>` | edit a cached plugin |

Everything else is reported, never guessed at. After fixing, run the script again
for the touched dimension and show the score before and after.

## What to type

| Fault | Command |
|---|---|
| ktn hook, MCP or daemon | `/kodflow-devops:ktn` |
| super-claude missing or shadowed | `/kodflow-shell:shell install` |
| component missing from a plugin's cache | `claude plugin update <name>@kodflow`, then restart |
| fault in a plugin whose `plugin` ends with `@kodflow` | an issue on kodflow/claude-marketplace |
| fault in a plugin of another marketplace | report it to the owner of that marketplace, named after the `@` |
| hook code defect | `/kodflow-workflow:fix` |
| stale or expired document | `/kodflow-workflow:search --refresh <topic>` |

## Guardrails

| Action | Status |
|--------|--------|
| Print a leaked credential, or any part of it, or a remote URL | **FORBIDDEN**: report the path only |
| `--fix` a fault that needs a decision | **FORBIDDEN**: report it |
| Edit anything under `~/.claude/plugins/` | **FORBIDDEN** |
| Delete an agent, skill or setting | **FORBIDDEN**: audit reads; it does not prune |
| Score a dimension nothing was checked in | **FORBIDDEN**: it is `skipped` |
| Report a score without the failing paths | **FORBIDDEN** |
| Rotate or revoke a credential on the user's behalf | **FORBIDDEN** |
