---
name: update-empstack
description: Maintainer runbook to port upstream releases into empstack.
disable-model-invocation: true
---

# Update empstack

This project skill lives in `.claude/skills/` and is not part of the installed plugin. It runs as `/update-empstack` in a session opened in this repo. Its commands run from the repo root, and the files it edits are under `plugin/`.

empstack is a hand-merged and reshaped copy of three upstreams, pinned in `dev/UPSTREAM.json`. One upstream file can feed several empstack documents, and one document can hold ideas from several upstream skills. An update reads what changed upstream in meaning since the pins, and edits the empstack document that owns each idea. Nothing is generated or copied over wholesale. The person starts every update, and nothing runs on a schedule.

## See what changed

1. Work in a clone of the empstack repo, not in the plugin cache. Tools that read GitHub need `GITHUB_TOKEN=$(gh auth token)`.
2. Run `node dev/tools/upstream.mjs`. For each upstream it prints the changed files empstack tracks, with their status, and the upstream commit messages since the pin.
   - "Up to date" for all → report that and stop.
   - "new upstream skill, not taken" → a Matt skill outside `take` in `dev/UPSTREAM.json`. Read it like the other changes.
   - Claude Code is an upstream too. When `claude --version` differs from `version` in `dev/ENGINE.json`, run `node dev/tools/engine-drift.mjs`. Port each finding (`← empstack` marks text empstack's hooks touch) and fix each type error, then record the engine with `--write`.
   - A new Claude model is out since the last audit (Claude Opus 5.6, 2026-12-25) → run `/claude-api prompt-audit plugin/skills plugin/agents plugin/hooks` on that model, in `plugin/hooks` only for text that reaches a model. Check each finding against the hook code before you fix it, then update the model and date in this line.
3. Save a token baseline before touching anything: `node dev/tools/token-report.mjs --save before`.

## Summarize each change

1. Group the listed files by change. The commit messages show which files one change touched.
2. Give each group to a read-only subagent (`general-purpose`, with "do not edit files" and `Switch: upstream reader` in its brief), all in one message. The brief names the group's files and the commands that show them, run with `GITHUB_TOKEN=$(gh auth token)`: `node dev/tools/upstream.mjs --show <upstream path>` for the text at the pin and at the head, and `--diff <upstream path>` for the hunks. It asks for one paragraph per change, in upstream's terms and with no empstack path: what upstream now does or says differently, and why when a commit message says.

## Place each change

1. Start the ledger at `.empstack/update/<yyyy-mm-dd>.md`, a scratch file that git ignores.
2. For each note, find the empstack document that owns its idea. Search the repo for the idea itself. `rename` and `take` in `dev/UPSTREAM.json` name each upstream skill's empstack counterpart, which is a place to start reading.
   - pstack's `playbooks/authoring-a-skill.md` → `plugin/skills/empstack/playbooks/authoring-a-skill-or-agent.md`, whose agent steps are empstack's own.
3. Decide what the note becomes:
   - It fits empstack as upstream put it → `apply`.
   - It fits once reshaped for empstack → `apply adapted`, with the reason.
   - A Matt change to an idea a pstack skill or playbook owns → `do not take`, because pstack wins.
   - It needs another vendor's model or a Cursor-only tool → `do not take`, because upstream ports stay Claude only.
   - empstack already says it → `do not take`, because it is already covered.
   - A new upstream skill from pstack → `apply`. From Matt → `apply` when it does a job no pstack skill does, with that job as the reason.
   - A removed or renamed upstream skill → `apply`, with every empstack document that names it as a destination.
4. Write the note's block in the ledger:

   ```
   ## <upstream key> <upstream path>[, <upstream path> ...]
   Note: <the subagent's paragraph>
   Decision: apply | apply adapted | do not take
   Destination: <empstack path>[, <empstack path> ...]
   Reason: <why it was adapted, or why it was not taken>
   ```

   The key is `pstack`, `matt` or `tokeneconomizer`. A destination is a path from the repo root, such as `plugin/skills/help/SKILL.md`. An upstream path is the one `dev/tools/upstream.mjs` printed, or its tail.

## Apply each change

1. Group the `apply` and `apply adapted` blocks so that each empstack file has one owner.
2. Write each group's brief. It holds the group's ledger blocks and says to edit each destination by meaning: the note says what changes, and the upstream text shows how upstream put it. It also carries these rules:
   - Claude only. No other vendor's model, no Cursor-only tool. A step with no Claude Code equivalent becomes `Skipped in Claude Code: <step>. <reason>.`
   - Only the `LISTED` skills in `dev/tools/check.mjs` are model-invocable. Every other skill carries `disable-model-invocation: true` and is reached by path. A new skill gets a line in the entry skill or a playbook that names it, or a place in `MANUAL` when only the person can want what it does. The check fails until it has one.
   - In `plugin/skills/empstack/SKILL.md` the line that has the model name its playbook, or why it takes none, comes before any tool call. Every playbook sits under one stage and ends with a **Next:** line, and the check fails until a new one has both.
   - Cut filler. A sentence that repeats another file becomes a pointer to it.
3. Add to each brief what its files need:
   - watch-pr (`plugin/skills/empstack/scripts/watch-pr/`) → it runs on Node, so upstream's Bun parts arrive by meaning. A `commander` option becomes an entry in `OPTIONS` in `cli.ts`, and a `bun:test` `expect()` becomes `node:assert` (`assertMatches` for `toMatchObject`). When `package.json` changes, run `npm install --package-lock-only` in `plugin/skills/empstack/scripts/` so CI's `npm ci` still matches it.
   - TokenEconomizer (`plugin/te/`) → `node dev/tools/te-drift.mjs --upstream <old> <new>` shows upstream's own change, laid out as `plugin/te/` is, and `--merge <old> <new>` merges it into `plugin/te/`, so only the files it names as `CONFLICT` or `by hand` need an edit. Every line empstack changes in `plugin/te/` carries a `# empstack:` comment saying why, and `node dev/tools/te-drift.mjs` shows all of empstack's changes against the pin. Keep the executable bit on `scripts/te` (`git update-index --chmod=+x`). What it does at a hook event is JavaScript in `plugin/hooks/lib/te/`. A change to a file under `ported` in `dev/UPSTREAM.json` goes by meaning into the JavaScript named there. A change to a Python file that the first line of a file in `plugin/hooks/lib/te/` names goes into both, then run `python dev/tools/te-patterns.py`; the `dev/tests/hooks/te*.test.mjs` tests run both sides. If the command arguments changed, update the `te-*` skills to match.
   - A new skill → add it to the table in `plugin/skills/help/SKILL.md`, two requests to `dev/tools/routing/requests.jsonl` and a line to `dev/tools/routing/follow.jsonl`. The check fails until it has them. A Matt skill also goes into `take` in `dev/UPSTREAM.json`, and a pstack skill under a new name into `rename`.
   - A removed or renamed upstream skill → remove or rename it here, and fix every reference.
4. Give each group to an `empstack:worker` subagent whose brief carries `Switch: upstream port`, all in one message.

## Review the port

1. Run `node dev/tools/port-review.mjs --base HEAD`. It reads the newest ledger in `.empstack/update/` (`--ledger <file>` names another). For each block that lands somewhere it prints the upstream hunk, the note, and for each destination the empstack diff, a token row and a checklist line. A `do not take` block prints its note and reason. Changed upstream files with no block come last.
   - A `!!` line under a block → fix that block in the ledger.
   - A file with no block → place it as [Place each change](#place-each-change) says.
2. Answer each checklist line yourself, for every subagent's work: Claude only, pstack wins, the skill is `LISTED` or reached by a named line or `MANUAL`, the note's meaning arrived, and the tokens it costs are worth it.
   - A line does not hold → send the file back to its subagent, and review it again.
3. Read each `do not take` reason against its note, and confirm it holds.
   - A reason does not hold → change the block's decision, and apply it as [Apply each change](#apply-each-change) says.
4. Run `node dev/tools/token-report.mjs --base HEAD --compare before`. It shows what every session and task now pays (listed descriptions, agent descriptions, the session-start note, the entry skill).
5. Explain each growth in the report, or cut it.

## Check

1. Run `node dev/tools/check.mjs` until it passes.
2. Run the checks for what the port touched:

| What changed | Checks |
|---|---|
| A skill body | `node dev/tools/live-check.mjs --skill <name>` (the follow lines in `dev/tools/routing/follow.jsonl` for it) |
| A skill or agent description | `node dev/tools/routing/descriptions.mjs --base HEAD` routes about as well as `HEAD` (99% names hidden at the last cut) |
| `plugin/skills/empstack/SKILL.md` | `node dev/tools/routing/entry.mjs` opens the same first playbook on every task, then `node dev/tools/routing/smoke.mjs` prints 9 of 9 |
| The `LISTED` set or a listed description | `node dev/tools/routing/invoke.mjs` |
| `plugin/hooks/` | `node dev/tools/hook-bench.mjs --base HEAD`, then `node dev/tools/live-check.mjs --base HEAD` |
| `plugin/te/` | `node dev/tools/te-drift.mjs --test`, `node dev/tools/hook-bench.mjs --base HEAD`, `node dev/tools/live-check.mjs` |
| The MCP proxy | `node dev/tools/live-check.mjs` (its check f) |
| Claude Code itself, since the last port | `node dev/tools/engine-drift.mjs`, `node dev/tools/tool-cost.mjs`, `node dev/tools/live-check.mjs`. A tool it lists as loaded in full that few tasks call goes into `DEFER` in `plugin/hooks/tools.ts`, and the token counts there are refreshed |

## Release

1. Set the new `version` and `commit` in `dev/UPSTREAM.json`.
2. Set `version` in `plugin/.claude-plugin/plugin.json` to the new pstack version, such as `0.15.50`.
   - A release of empstack's own changes while pstack has not moved → add one more number: `0.15.49.1`, then `0.15.49.2`.
3. Add a `## <version> (<date>)` entry to `CHANGELOG.md` with a few short lines under `Added`, `Changed`, `Fixed` or `Removed`. Say what changed for the user, not how. For a port, one line names the pstack version.
4. Write the ledger into that entry under `### From upstream`, one short line per block, in words a user knows: `<the change> → <the skill or playbook it landed in>`, or `<the change>: not taken, <why>`.
5. Commit.
6. Only on the user's yes, `node dev/tools/release.mjs pr` brings the installed plugin to the release commit and opens the PR to `main`. Once its checks pass, `.github/workflows/ship.yml` fast-forwards `main` and tags it; a release that changes `.github/workflows` takes `node dev/tools/release.mjs ship` instead. Claude Code updates the plugin only when `version` in `plugin/.claude-plugin/plugin.json` changes, so a push that keeps the version reaches new installs only.
7. Once the release is installed, run `node dev/tools/live-check.mjs --installed`. It runs the same checks on the installed copy.
8. Report to the user: upstream versions before and after, what changed for them, the token change, and what was not taken and why.
