---
name: groom
description: Grooms the open issues of a gvt-fleet workspace's GitHub projects. It reads every open issue of a project, groups the issues into road blocks (larger goals with a done-when) with read-only agents, checks the backlog for mechanical problems (duplicates, missing links, issues missing from their project, issues with no road block, untriaged issues), starts a triage task for the untriaged issues of one repository, and reports. On the user's yes for each batch, it saves the road blocks to the project, sets the Next goal, promotes the iteration, splits or regroups road blocks, and moves a repository to another project. It can also start the Next-goal or after-promote grooming as a task worker, after the user's yes. Use for a planning or grooming session, or when the user asks which goals the open issues serve, in a session started at the root of a gvt-fleet workspace, when the user types /gvt-fleet:groom.
allowed-tools:
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json check-config)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json sync)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json status)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json iteration list)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json iteration list *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json ready)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json ready --all > *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/dump.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/chunks.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/merge.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/show.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/housekeeping.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/next-summary.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/standalone-now.mjs" *)
  - Bash(node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/next-readback.mjs" *)
---

# Groom

A **road block** is a larger goal of one GitHub project, bigger than one iteration, with a "done when". Every open issue of the project belongs to one road block or is `Standalone`: a bug or a small improvement that serves no larger goal. A Now or Next goal is usually a slice of one road block. A project holds the road block of an issue in its single-select field `Road block`.

Scope is always a whole **GitHub project**, over every repository that `config/repos.json` maps to it (the `project` key of the repository). Never groom one repository alone.

Without `--apply`, every script reads GitHub and writes only files under the workspace's `state/` folder. A script writes to GitHub only with `--apply`, and the skill passes `--apply` only after the user approves that batch, as the rules below say. The `allowed-tools` rules pre-approve only the read-only commands and scripts. The writing scripts (`save`, `readme`, `readme-next`, `readme-promote`, `options`, `move`, `set-next`, `dispatch-groom`) and `iteration promote` are not pre-approved, because a rule with a wildcard for the arguments would also allow `--apply`. Every call of them asks the user, as in the coach skill, a dry run included.

## Command form

Run the coordinator in exactly this form. The subcommand comes right after `--json`.

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json <subcommand> [flags] [arguments]
```

The script path names the folder where this plugin is installed. Claude Code writes that folder in when it loads the skill, in this text and in the `allowed-tools` rules. The Bash tool's environment has no variable that holds it, so copy the command line as it stands here. `${CLAUDE_PROJECT_DIR}` is the folder where the user started Claude Code, and `--workspace` makes the coordinator work on it. In the rest of this skill, `gvt-fleet <subcommand>` means that command line.

The scripts of this skill run the same coordinator. Run each one as `node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/<name>.mjs" --workspace "${CLAUDE_PROJECT_DIR}" [flags]`. Every script:

- prints `workspace: <path> (flag|cwd)` on stderr, so the user sees which workspace it works on (`flag` for `--workspace`, `cwd` when it found the workspace from the current folder);
- takes the work folder from `--dir`, else `<workspace>/state/groom-<YYYY-MM-DD>` (the work dir below). It refuses a `--dir` outside `<workspace>/state/` with exit 1, before it reads anything;
- takes the project from `--project <owner>/<N>`, as in `gvt-fleet iteration list`;
- exits 64 when a required flag is missing.

| Script | What it does |
|---|---|
| `scripts/dump.mjs` | Reads every open issue of every repository that has a `project` key (or only the repositories of `--project`) and writes `issues-<owner>-<N>.json` per project. Prints, per project, the open, untriaged and not-in-project counts. |
| `scripts/chunks.mjs` | Writes `index-<owner>-<N>.md`, one header line per issue, and `chunk-<owner>-<N>-<k>.md` files of about 200 issues each, from the dump. |
| `scripts/merge.mjs` | Merges the grouping agents' maps into `blocks-<owner>-<N>.json`, only when no open issue is missing and none is extra. |
| `scripts/show.mjs` | Prints the title, labels, parent, sub-issue count, road block and body of the issues it is given (`<short repo>#<N> …`), from the dump. |
| `scripts/housekeeping.mjs` | Prints 9 mechanical checks over the dump, one section each, with a line per finding. |
| `scripts/next-summary.mjs` | Writes `summary-<owner>-<N>.md`: per road block the open and ready counts, the Now issues, the open bugs, and each issue's readiness. Needs `ready.json` in the work dir. |
| `scripts/standalone-now.mjs` | Writes `standalone-<owner>-<N>.md`: the Now issues with the files they name, then each Standalone issue with its links to Now. Needs `ready.json` in the work dir. |
| `scripts/next-readback.mjs` | Reads the Now and Next items of a project from the project side, after `iteration list` names them, and writes `readback-<owner>-<N>.json`. |
| `scripts/save.mjs` | Takes `--defs <blockdefs.json>`. Adds the open issues that are not in the project, creates the `Road block` field when it is absent, sets the values of the map that differ (10 per call), and reads each value back. With `--apply` only; without it, a dry run that prints counts. Writes `save-report.json` on `--apply`. |
| `scripts/readme.mjs` | Takes `--defs <blockdefs.json>` and optional `--date`, `--note <file>`, `--partial`. Writes the "Road blocks" section of the project README. Always saves `readme-<owner>-<N>.before.md` and `.after.md`; with `--apply` it writes the README and saves `.readback.md`, and exits 1 unless the readback is byte-identical. |
| `scripts/readme-next.mjs` | Takes `--project`, `--section "<heading line>"` and `--paragraph <file>`. Puts the approved Next paragraph into the current iteration's README section. Saves the `before` and `after` files; with `--apply` it writes the README and reads it back, as `readme.mjs` does. |
| `scripts/readme-promote.mjs` | Takes `--project`, `--old "<heading>"`, `--closed "<heading>"`, `--end <file>` and `--section <file>`. Closes the old Now section in the README's Iteration history and adds the new Now section, after `iteration promote`. Saves the `before` and `after` files; with `--apply` it writes the README and reads it back, as `readme.mjs` does. |
| `scripts/options.mjs` | Takes `--project` and either `--defs <blockdefs.json>` (adds the blocks that the field lacks) or `--retire <id,id,...>` with `--note <text>` (removes the blocks that no item holds; keeps, gray, a block that any other item holds, a closed issue or a draft included; refuses while an open item holds one). Keeps the id of every existing option and refuses a description over 450 characters before any write, in the dry run too. Prints `nothing to change` and writes nothing when the field already matches. With `--apply` it writes once and reads the field back, and exits 1 when an id was lost or an option is missing; without it, a dry run. |
| `scripts/move.mjs` | Takes `--repo`, `--from`, `--to`, `--defs <file>` and `--config <repos.json>`. Moves the open issues (and open pull-request items) of one repository from one project to another, carrying their road blocks, and removes them from the old project only after the new one reads back right. Exits 2 when the config does not map `--repo` to `--to`. With `--apply` it writes; without it, a dry run that writes only `move-plan-<from>-<to>.json`. |
| `scripts/set-next.mjs` | Takes `--project`, `--title <file>` (the approved iteration title on one line) and `--refs <file>` (one `owner/repo#N` per line). With `--apply` it runs `iteration plan` with the title, then `class <ref> next` for each issue, checks each reply, stops at the first check that fails (exit 1) and prints `OK` at the end. It writes the CLI replies to `set-next-<owner>-<N>.log` in the work dir. When the project already has a Next iteration with exactly the approved title, it prints `resume: …`, skips the plan and runs the `class` calls again; with a Next of another title it refuses (exit 1); with no Next it prints `fresh: …`. Without `--apply`, a dry run: it runs only `iteration list`, prints the layout, the title, the refs, `resume` or `fresh`, and the commands it would run. |
| `scripts/dispatch-groom.mjs` | Takes `<after-promote\|next-only> <owner/name> <slug>`, and optional `--project` and `--apply`. Builds the prompt of a grooming task worker from `iteration list`, `status` and the project's items, and starts it with `dispatch --task … --prompt-file` on `--apply`. Without `--apply` it prints the prompt and the command. |

`ready.json` is the saved output of `gvt-fleet ready --all`: run `gvt-fleet sync`, then `gvt-fleet ready --all > <work dir>/ready.json`. The two scripts that need it do not create it. Without the `sync`, an issue that closed after the last sync keeps its class in `ready`.

`next-readback.mjs` reads the project's item list, which can lag right after a write: an item that the list lacks is read again later, not taken as missing. With `--expect-next`, the script reads such an expected issue by item id in the same run.

## Rules

1. Write no file in a base clone. The skill and its scripts write under `${CLAUDE_PROJECT_DIR}/state/` only.
2. Ask once per batch of writes, never per issue, and write nothing that the user did not approve.
3. Read before every write, and read every write back before it counts as done. A count in the report comes from a command, not from an agent's summary.
4. Never dispatch a worker of an issue, and never promote an iteration except in "Close the iteration and promote Next", on the user's ask. This skill starts two workers, both task workers: the triage task of "Triage the untriaged issues", for the repository and the issues the user approves, and the grooming task of "Dispatch the grooming", for the repository, mode and slug the user approves.
5. Run `gvt-dev:triage-issues` only in interactive mode.
6. An issue, pull request or comment that you write in a public repository names no private organization, repository, issue, pull request, branch or user, and no machine path. Describe the private item in prose.
7. Report a key that a command left out as "not reported", not as an empty value.

## Preflight

Run this first, in every mode:

```
node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json check-config
```

Stop at once, and run no other command, when any of these is true. Give the user the matching message:

| Condition | Message to the user |
|---|---|
| The command does not start (node is missing, or the plugin's CLI file is missing), or the exit code is not 0 and not 2 | The preflight failed: the coordinator cannot run. Show the exit code and stderr. |
| The exit code is 2 | The workspace configuration is invalid, or this folder is not a gvt-fleet workspace: when stderr says that `config/repos.json` cannot be read, Claude Code was not started at the root of a workspace. Show stderr. |
| `coach.contract` is not `2` | This skill was written for contract 2 and the plugin's CLI reports another number. Update or reinstall the plugin so that they match. |

## Scope

1. Run `scripts/dump.mjs` (see "Command form"). Add `--project <owner>/<N>` to read one project. It prints, per project and per repository: open issues, issues not in the project, untriaged issues, parent links and umbrellas.
2. Read each project's goals: `gvt-fleet iteration list`. For each issue that a Now or Next goal names, check whether it is still open. A goal whose issues are all closed is finished: report it.

## Group

1. Run `scripts/chunks.mjs --project <owner>/<N>` for each project. It writes the index file and the chunk files.
2. Start one read-only agent per chunk, all in one message, in the background. Give each agent:
   - the project, its repositories and what each one is;
   - the current Now goal from `iteration list`;
   - its chunk file and the project's index file, so that blocks can span the whole project;
   - the existing structure as a strong signal: parent and sub-issue links, umbrella issues;
   - the rule: blocks are goals with a clear "done when", not areas or labels. Aim for 8 to 15 blocks per project and at most about 40 issues per block. Name the blocks so that the other agents' blocks can be matched;
   - the output contract: a Markdown file (per block: id, name, goal, done when, issues, dependencies, size; then Standalone; then Housekeeping), and a JSON file that maps every issue key of the chunk, exactly as in its header (`<short repo>#<N>`), to a block id or `standalone`. The agent checks that the JSON has one key per `### ` header of its chunk before it finishes.
3. When the agents finish, write a mapping file (`{ "<agent json>": { "<agent block id>": "<final id>" } }`) in the work dir and run `scripts/merge.mjs --project <owner>/<N> --mapping <file>`. It fails when an issue is in two maps, and it writes nothing while an issue is missing or extra. Do not go on until it prints `missing 0; extra 0`.
4. Show the user the blocks (a table per project: block, goal, issue count) with the agents' main housekeeping findings, and ask for changes. Split a block of more than about 40 issues, or say why not. Edit the maps, and run `scripts/merge.mjs` again.

The result of this mode is the merged map, a file in the work dir. It changes nothing in GitHub.

## Save

Save writes the merged map to the project: the `Road block` value of each issue, and the "Road blocks" section of the project README. Both scripts are dry runs unless they get `--apply`.

1. Write `blockdefs.json` in the work dir, from the blocks the user approved. Per project (`<owner>/<N>`), it holds the map file (`blocks-<owner>-<N>.json`) and a list of blocks. Each block has an `id` (the value that the map uses), a `name` (the option shown on the board, starting with the id), a `color` (`GRAY`, `BLUE`, `GREEN`, `YELLOW`, `ORANGE`, `RED`, `PINK` or `PURPLE`; `GRAY` when left out), a `goal` and a `done`. Include a `standalone` block. An option's description is `<goal> Done when: <done>`, and GitHub refuses a description of more than 450 characters, so keep each pair short.

   ```
   { "<owner>/<N>": { "map": "blocks-<owner>-<N>.json", "blocks": [
     { "id": "B1", "name": "B1 Short name", "color": "BLUE", "goal": "...", "done": "..." } ] } }
   ```

2. Run `scripts/save.mjs --defs blockdefs.json` as a dry run. It reads the project and prints, per project: the issues in the map, how many are not in the project, how many values differ, and whether the `Road block` field exists. It writes nothing to GitHub. Show these counts to the user.
3. When the field exists, it must already have an option for every block `name`. If one is missing, the script prints the missing names, writes nothing for that project and exits 1. Add the options by hand, keeping every existing option id, and run the dry run again.
4. Ask once for the write, and name the counts. After the user's yes, run `scripts/save.mjs --defs blockdefs.json --apply`. It does these steps for each project:
   - adds each open issue that is not in the project;
   - creates the `Road block` field when it is absent. It makes one attempt and does not retry it;
   - sets each value that differs, in batches of at most 10, and skips the values that already match;
   - reads every value back by item id.
5. The evidence is exit 0 and `readback: 0 wrong` for each project. The script writes `save-report.json` in the work dir: per project the issue count, the number added, the number written and the wrong values. A run that stops on an error is finished by running it again, because it writes only what differs. Do not take a count from memory.
6. Run `scripts/readme.mjs --defs blockdefs.json` as a dry run. It writes the old and new README to `readme-<owner>-<N>.before.md` and `readme-<owner>-<N>.after.md` in the work dir and prints the two lengths. It replaces an existing "Road blocks" section up to the next `## ` heading, keeps the dated notes under its table, and puts a new section before "Iteration history" (or at the end). Read the `after` file, or diff it with the `before` file, and show the user the change.
7. Ask once for the README write. After the yes, run the same command with `--apply`. It writes the README, reads it back, saves the readback as `readme-<owner>-<N>.readback.md`, and prints `readback byte-identical` or `readback DIFFERS`. It exits 1 on a difference. Report the result.

`readme.mjs` takes three more flags, for a regroup after the first save: `--date YYYY-MM-DD` sets the date of the counts (default: today, UTC), `--note <file>` adds the paragraph in that file, a dated note, after the kept notes, and `--partial` keeps the old "Set on <date>" line, for a change to some issues only. A `--defs` or `--note` name is a file in the work dir.

A refusal, such as a `--dir` outside `state/`, prints `REFUSED:` on stderr and exits 1 before any read. A missing `--defs` exits 64.

## Housekeeping, batch 1

`scripts/housekeeping.mjs --project <owner>/<N>` reads the dump and prints 9 checks: open issues labelled `duplicate`, umbrellas with every sub-issue done, a parent named in the text with no parent link, issues not in the project, issues with no road block, untriaged issues, road blocks over 40 open issues, identical titles, and stale issues. Run `scripts/dump.mjs` again first when a triage changed the project.

A stale issue is open, at least `ageDays` old, and has had no activity for `idleDays`. Its line gives `age=<n>d idle=<n>d block=<road block>`, longest idle first. Activity is the dump's `lastActivity`: a comment, a pull request that names or links the issue, a commit that names it, or a reopen. A label, field or body edit and a comment that triage posts do not count, so a triage pass does not make an issue look active. The thresholds are `staleIssues.ageDays` and `staleIssues.idleDays` in `config/repos.json`, default 90 and 60. The heading prints the ones in use. A check that lists `the dump has no lastActivity` read a dump written before this check: run `scripts/dump.mjs` again. The stale issues are not a batch 1 write: they go to batch 2.

A finding is a reason to read the issue, not a verdict. An umbrella with every sub-issue done can still list an open issue under "Depends on", and two issues with one title in two repositories can be the same change to each repository's own file.

Batch 1 holds the writes that need no judgement: issues already labelled `duplicate`, sub-issue links that a body already names ("Sub-issue of #N"), and epics whose sub-issues are all closed. A "split from #N" text is not one of them: it goes to batch 2. Check each fact live first: both issues open, the child has no parent, the canonical issue open, the epic's open sub-issue count 0. Drop any item that fails the check.

Show the user the list, and ask once, with the exact write for each item. Run the approved writes with `gh`. Write each comment and body text to a file and pass it with `--body-file`. Then read back the state, the state reason and the sub-issue lists, and report each one.

## Housekeeping, batch 2

The rest needs a read before a write: issues that may be done or stale (the stale check of `scripts/housekeeping.mjs` among them), duplicate pairs without a label, blockers that may be cleared, cross-links, and "split from #N" texts whose source is open. A split is usually a scope that its source left out on purpose. Link it as a sub-issue only when its work is part of the source's done-when, and never when it is blocked by its source: the source would then wait on its child, and the child on its source.

Start one read-only agent per project. Each returns, per item, a verdict, the evidence (quoted, with the commit or URL) and the exact proposed write. Expect some proposals to turn into "no write".

For each stale issue, read the issue and its last comments, and propose one of three: **keep** it (it still serves its road block; no write), **re-scope** it (an exact body or title edit, or a new road block), or **close it as not planned** (a comment with the reason, then `gh issue close <ref> --reason "not planned"`). Show the stale issues as one table per project: issue, age, idle time, road block, proposal and the reason. A stale issue's proposal is never a write without the user's yes for it.

Ask the user once for the approved writes. Make them with these rules: comment and body text goes to files and is passed with `--body-file`; a body edit is a minimal change, read back and compared byte for byte; a close is read back with `gh issue view <ref> --json state,stateReason`; no private names in a public repository. Spot-check the readback yourself before you report.

## Triage the untriaged issues

The issues that `scripts/dump.mjs` and `scripts/housekeeping.mjs` list as untriaged are triaged in their own repository, under that repository's triage contract. Triage one repository at a time. Finish and report it before the next.

1. Read the `tasks` of `gvt-fleet status`. The user may already run a triage task for these issues. When one runs, wait for it, then read back the labels and the road block that it set.
2. For a managed repository, start a triage task with the coach skill's triage task helper, `/gvt-fleet:coach task <repo> triage <n,n,…>`, with the issue numbers the user approves. The helper prints the prompt and the dispatch command first, and starts the task only after the user's yes. It exits 64 for two repositories in one run. The worker sets the road blocks of the issues it triages with the coordinator's `road-block` command.
3. The workspace's own repository (`coach.workspaceRepo` in the `check-config` output) gets a triage task too, as in step 2. The worker runs in a worktree of its base clone, not in the workspace checkout, and its change reaches the workspace checkout only after its pull request merges and the checkout pulls.
4. Read what a triage worker last said, and the question it waits on, with the coach skill's `messages` mode (`/gvt-fleet:coach messages <shortId> [<n>]`), where `<shortId>` is the `session.shortId` of its row in `status`. When a worker waits on a question, ask the user whether they answer it in the worker's own session before you relay it. Before you send a relayed answer, read the worker's last messages again: the user can answer in the worker's own dialog in the meantime.
5. When a worker reports that it is done, read back the labels, the comments and the road block of each issue. Wrap the task with `/gvt-fleet:coach wrap <task id>`.
6. An issue that has no road block after the triage gets one with `road-block`. Run it as a dry run first, which prints the options, the issue's value and the value it would write:

   ```
   node "${CLAUDE_PLUGIN_ROOT}/cli/bin/gvt-fleet.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --json road-block <owner/name#N> <option>
   ```

   Ask the user once for the batch. Then run each command again with `--apply`, and read the result: `changed` or `noop`, and the `option` written. `<option>` is the full option name, its first word, or `Standalone`.

## Report

Report, per project:

- the road blocks, with the issue count of each;
- each finished or stale Now or Next goal;
- the stale issues, with the proposal for each (keep, re-scope or close as not planned) and what the user chose;
- every write made, by batch, with its readback;
- what needs the user: security issues, decisions only the user can make, blocks to split, the next goals to choose.

`scripts/show.mjs`, `scripts/next-summary.mjs`, `scripts/standalone-now.mjs` and `scripts/next-readback.mjs` serve the user's questions about what the open issues and the Now and Next goals hold. Use them to answer, and give the counts they print.

- `scripts/show.mjs --project <owner>/<N> <short repo>#<N> …` prints the issues named, from the dump.
- `scripts/next-summary.mjs --project <owner>/<N>` writes the summary of the road blocks, with the issues of Now and the readiness of each issue. Its `(none)` list shows the issues with no road block.
- `scripts/standalone-now.mjs --project <owner>/<N>` lists the Standalone issues with what links each one to Now. A link is a reason to read both bodies, not a verdict.
- `scripts/next-readback.mjs --project <owner>/<N>` lists the Now and Next items from the project side. With `--expect-next <file>`, a file with one `owner/name#N` per line, it prints `expect-next: missing <n>; extra <m>` and exits 1 on a difference. An expected issue that the item list lacks is read by item id: it prints `expect-next: <n> not in the item list, in Next by item id (…)` for those it finds in Next, and `expect-next: cannot read <ref> by item id: …` for a read that fails.

## Propose and set the Next goal

Use this while a Now iteration runs, to prepare the next one. The road blocks already exist; this does not regroup them. Do it for each project, over every repository that `config/repos.json` maps to it. It changes only the Next iteration, the class of the issues in it and the README paragraph of Next. It does not change Now, its title or any other iteration.

1. Read the state:
   - Run `scripts/dump.mjs` (step 1 of Scope).
   - Run `gvt-fleet sync`, then save the cache view: `gvt-fleet ready --all > <work dir>/ready.json`. Without the sync, an issue that closed after the last sync keeps its class in `ready`.
   - Run `gvt-fleet iteration list`, and read the Now and Next goals of the project.
   - Read the project README: the road blocks and the Iteration history.
2. Run `scripts/next-summary.mjs --project <owner>/<N>`. It writes `summary-<owner>-<N>.md`: per road block the open and ready counts, the issues in Now, the open bugs, and each issue's readiness or the reasons it is not ready. Its `(none)` list shows the issues with no road block.
3. Read the bodies of the issues in Now, and list the files their workers change. `scripts/show.mjs --project <owner>/<N> <short repo>#<N> …` prints the body, labels, parent, sub-issues and road block of each issue from the dump. Use it for the candidates' issues too.
4. Propose three to five candidates. Each one is a slice of one road block, with:
   - its issues and their readiness;
   - any blocker chain the goal needs, with the state of each blocker;
   - why now (the cost of delay);
   - its size (issues, repositories, files) and its risk (irreversible steps, production deploys);
   - its overlap with the files that Now's workers change.

   Rank structural work first (doc moves, renames, layout changes), because it gets costlier as other pull requests land. When the top structural item is large, also offer a smaller one. Avoid issues that collide with Now's files, or say that a candidate must wait for a Now issue to merge.
5. Wait for the user's choice.
6. Read each chosen issue's state, labels and assignees again. Report any change since step 1. Check also the facts about the repository that each body states (files, folders, config keys) against the default branch. Report a stale fact. Do not edit the body without approval. When the facts of the chosen issues have moved, for example after a structural merge, offer a re-triage of them before step 7: a triage task as in "Triage the untriaged issues", whose prompt says not to change the iteration or the class. A triage task is not a worker of the goal.
7. Ask once for the writes, with the exact text of each: the iteration title (`Iteration <N>: <goal> (<issues>)`), the issues whose class becomes `next`, with that title shown, and the README paragraph.
8. Before the first write, run `scripts/next-readback.mjs --project <owner>/<N>` with no `--expect-next`, and save its output. It takes Now and Next from `gvt-fleet iteration list`, so it follows the recorded Now. Step 8.3 compares Now with this run. Then write in this order:
   1. Write the approved title to a file in the work dir with the Write tool, and the issues to a refs file, one `owner/repo#N` per line. Run `scripts/set-next.mjs --project <owner>/<N> --title <title file> --refs <refs file>` as a dry run. It runs only `iteration list`. It prints the iteration layout, the title, the refs and a `would run:` line for each command, then `dry run: nothing written (add --apply)`. It prints `fresh: …` when the project has no Next iteration, and `resume: …` when the Next iteration already has exactly this title (see 8.2). It prints `STOPPED: the project already has a Next iteration with another title: …` and exits 1 when the Next has another title: a new iteration would then not become Next.
   2. Run it with `--apply`. It runs `gvt-fleet iteration plan <owner>/<N> "<title>"` and checks that the new iteration is `next` with the title exactly, and that every other iteration kept its id, title, start date and duration. When it prints `resume:`, the Next iteration with this title already exists, because an earlier run stopped after the plan: it skips the plan and runs only the `class` calls. After a run that ended in `STOPPED:` at a `class` call, run the same command again, with the same title and refs files, once the cause is fixed. Then it runs `gvt-fleet class <ref> next` once for each issue, and checks each reply: `changed` or `noop`, class `next`, and the new iteration's id and title. It stops at the first check that fails, with `STOPPED:` and exit 1. The evidence is exit 0 and `OK` on its last line. It writes every reply of the CLI to `set-next-<owner>-<N>.log` in the work dir. The title comes from a file, so quotes and apostrophes need no shell quoting.
   3. Run `scripts/next-readback.mjs --project <owner>/<N> --expect-next <refs file>`. It exits 1 when Next differs from the list, and the evidence is `expect-next: missing 0; extra 0`. Compare its Now list with the run made before the writes: Now must not have changed. With `--expect-next`, the script prints its `expect-next:` line after the JSON, so a saved output is not JSON as a whole: parse it up to its last `}`.
   4. Write the approved paragraph to a file in the work dir with the Write tool. Run `scripts/readme-next.mjs --project <owner>/<N> --section "<current iteration heading>" --paragraph <file>` as a dry run, and compare `readme-<owner>-<N>.before.md` with `readme-<owner>-<N>.after.md` with `diff`. Only the `**Next.**` placeholder line may differ. When the section has no placeholder, which is the case after a promote, the script adds the paragraph after the section's last line, and the diff shows the paragraph and one blank line. It refuses when the section already sets Next. After the user's yes, run it with `--apply`. It reads the README back and exits 1 unless the readback is byte-identical.
9. Report the housekeeping that the summary shows (issues with no road block, stale labels, untriaged issues), and ask before any write. `scripts/housekeeping.mjs --project <owner>/<N>` prints the mechanical findings (see "Housekeeping, batch 1"); run `scripts/dump.mjs` again first when a triage changed the project. Read each finding before you propose a write.

Do not change Now, its title or any other iteration. Do not dispatch workers.

## Close the iteration and promote Next

Use this only when the user asks to close the iteration, usually when every Now issue is closed. Do it for each project the user names.

1. Check that Now's issues are closed: `scripts/next-readback.mjs --project <owner>/<N>` with no `--expect-next` lists them with their state. Report each open one and ask whether it moves to Next or stays. Then copy `readback-<owner>-<N>.json` in the work dir to `readback-<owner>-<N>.before-promote.json`. `next-readback.mjs` writes `readback-<owner>-<N>.json` on every run, so a later run overwrites it, and step 4 needs this list of Now's items. It also holds the issues that joined Now during the iteration.
2. Ask once for the promote, and name the project, the Now goal that ends and the Next goal that starts. `gvt-fleet iteration promote` has no dry run, so this is the only check before the write. After the user's yes, run `gvt-fleet iteration promote <owner>/<N>`. It runs at once, also on the day Now started: do not wait for the next day. Next becomes Now, and the CLI records the new Now in the state folder, so `ready`, `why` and `class` follow that record. Read the result: `status` is `changed`, `refused` or `failed`, and `from` and `to` give the Now and Next before and after. Read the new layout with `gvt-fleet iteration list`: its `pointer` is `recorded`, Next is now Now, and no other iteration moved. After a second promote on one UTC day, the new Now starts the next day, and it is Now already. When the promote reports `failed` with "Now is recorded", GitHub took the update: read `iteration list` and do not promote again.
3. Check the project's Standalone issues against the new Now, and propose which of them join it. A small fix in the files or the area that Now's workers already change costs least while they are there. Once they leave, it waits for a goal that may never come.
   1. Run `gvt-fleet sync`, then `scripts/dump.mjs --project <owner>/<N>` and `gvt-fleet ready --all > <work dir>/ready.json`. The dump must come after the promote, and `ready` after a sync: a Now issue that closed after the last sync stays `now` in the cache.
   2. Run `scripts/standalone-now.mjs --project <owner>/<N>`. It writes `standalone-<owner>-<N>.md`: the Now issues with the files they name, then each Standalone issue with its readiness and its links to Now, strongest first. Last come the Standalone issues that only share a repository with Now, then the rest. It warns when `ready.json` lists a Now issue that the dump does not hold.
   3. Read the bodies of the linked issues and of Now's issues with `scripts/show.mjs`. A link is a reason to read, not a verdict: two issues can name one file for unrelated changes. Propose an issue only when it is ready, and when its change sits in the files or the area that a Now worker changes, or its fix is part of the same check. Say for each proposal which Now issue it joins and why. Propose none when none fits, and say so.
   4. Ask once, with the list. For each approved issue, run `gvt-fleet class <owner/repo#N> now`, and check its reply: `changed` or `noop`, and `iteration.id` equal to the new Now's id. Then run `scripts/next-readback.mjs --project <owner>/<N>` and check that Now lists the joined issues and nothing else changed.
   5. Keep the iteration title as it is. The README section of step 4 names each joined issue under `**Issues at the start.**`, marked "joined from Standalone".
4. Update the README's `## Iteration history` with `scripts/readme-promote.mjs`. It makes two changes:
   - It closes the old Now's section. Its heading takes the end date and "(goal reached)", or "(closed)" when an issue stayed open. A one-day iteration keeps its start date alone, also when its issues closed on the next day. Add `**Issues at the end.**` with each issue's close time, read with `gh issue view <n> --json closedAt`. Take the issues from `readback-<owner>-<N>.before-promote.json` (step 1), not from the README's `**Issues at the start.**`, which leaves out the issues that joined during the iteration. When that file is missing, list the project items whose Iteration value is the old Now's id (from `iteration list`) with a GraphQL read of the project items: `next-readback.mjs` cannot list them, because it reads only Now and Next.
   - It adds a section for the new Now at the top, with `**Goal.**`, `**Issues at the start.**` and `**Ready at the start.**`.

   A promote that adds no section leaves the README one iteration behind, and `readme-next.mjs` then has no section to put the `**Next.**` line in. Write the `**Issues at the end.**` paragraph and the new section (from its `### ` heading to its last paragraph) to two files in the work dir with the Write tool. Run `scripts/readme-promote.mjs --project <owner>/<N> --old "<old Now heading>" --closed "<closed heading>" --end <file> --section <file>` as a dry run. Compare `readme-<owner>-<N>.before.md` with `readme-<owner>-<N>.after.md` with `diff`: only the old heading, the end paragraph and the new section may differ. It refuses when a heading is missing or there twice, when the old section already has an `**Issues at the end.**` line, and when the new section's heading is already in the README. After the user's yes, run it with `--apply`. It reads the README back and exits 1 unless the readback is byte-identical.
5. Propose the next Next as in "Propose and set the Next goal".

## Split a road block

Use this when a block has grown past about 40 issues. The other blocks keep their values. Every write below is a dry run unless it gets `--apply`.

1. Start one read-only agent per block to split, all in one message, as in step 2 of Group. Each agent writes `split-<id>.md` (per sub-block: name, goal, done when, issues) and `split-<id>.json` (every issue key of the block to a sub-block id, or to another block id for a move), and checks its key count against the dump.
2. Build the new map and `blockdefs.json` (see Save). Every issue keeps its current block, except the issues in the split files. A move into a block that was split goes to the right sub-block. Keep each option description (`<goal> Done when: <done>`) at most 450 characters: GitHub refuses a longer one, and it refuses the whole update, not only that option. Leave the retired blocks out of `blockdefs.json`.
3. Run `scripts/options.mjs --project <owner>/<N> --defs blockdefs.json` as a dry run. It prints the blocks it adds and the new order of the options. Then run it with `--apply`. It keeps the id of every existing option and reads the field back. The evidence is exit 0 and `ids lost 0; names missing 0`.
4. Run `scripts/save.mjs --defs blockdefs.json` as a dry run (step 2 of Save). Its count of values to write must equal the number of issues whose block changes. Any other count means a value was lost. Ask once for the write, and after the user's yes run it with `--apply`.
5. Retire the old blocks with `scripts/options.mjs --project <owner>/<N> --retire <id>,<id> --note "Split <date> into <ids>."`, as a dry run first. The dry run prints which options it keeps for closed issues and which it removes. Then:
   - It refuses with exit 1 while an open item holds a retired block. Move that item first.
   - A block that a closed item or a draft item holds stays on the field, gray, with the description `<note> Kept for its closed issues.` (also when only a draft holds it), so that the item keeps its value.
   - A block that no item holds is removed.
   - It prints `nothing to change` and writes nothing when the blocks are already retired.

   Ask once, then run it with `--apply`.
6. Write a dated note of the split to a file in the work dir. Run `scripts/readme.mjs --defs blockdefs.json --partial --note <file>` as a dry run, and read the diff: the table, its counts and the new note change, and the old notes under the table stay. After the user's yes, run it with `--apply`.

## Regroup the Standalone issues

Use this when the `Standalone` list of a project has grown, or the user asks which of its issues serve a goal. The other issues keep their values.

1. Run `scripts/dump.mjs --project <owner>/<N>`. List the issues whose `roadBlock` starts with `Standalone`. Compare the list with any list the user gave: an issue can become Standalone at triage after that list was made.
2. Read the options of the `Road block` field with their descriptions (the goal and the done when of each block), and the road-block section of the project README.
3. Read every Standalone body with `scripts/show.mjs`, and the titles of the other open issues.
4. Propose, for each issue, one of:
   - an existing block whose goal or done when covers it. Prefer this, and do not reopen a finished block;
   - a new block (id, name, goal, done when, color). A new block is a goal with an end, not an area;
   - `Standalone`, with the reason that it fits no goal.

   Look for issues whose feature another block removes.
5. For an issue in a repository that `config/repos.json` maps to another project, propose a move (see "Move a repository to another project").
6. Build the map and `blockdefs.json` with a small script in the work dir. Every open issue keeps its current block (from the `roadBlock` of the dump; the id is the first word of the name, and `standalone` stands for `Standalone`), except the moved ones. Take the goal and done when of each existing block from its option description. Add the new blocks before `standalone`. Leave out the retired options, whose description has no ` Done when: `: `options.mjs` keeps every live option whatever the defs list, and `readme.mjs` would print a retired one with `undefined` as its done when. Check that each description stays within 450 characters.
7. Run `scripts/options.mjs --project <owner>/<N> --defs blockdefs.json` and `scripts/save.mjs --defs blockdefs.json`, both as dry runs. The options dry run adds exactly the new blocks. The save dry run refuses until those options exist, and it prints the count of values to write, which must equal the number of moved issues.
8. Write the dated note of the regrouping to a file in the work dir: each new block with its count and what it holds, the issues moved into existing blocks, and each issue that stays Standalone with its reason. Run `scripts/readme.mjs --defs blockdefs.json --partial --note <file>` as a dry run, and read the diff.
9. Ask once for the three writes: the options, the values (with the count) and the README.
10. After the user's yes, run in this order:
    1. `scripts/options.mjs --apply`. The evidence is `ids lost 0; names missing 0`.
    2. The `scripts/save.mjs` dry run again. The count is the same.
    3. `scripts/save.mjs --apply`. The evidence is `readback: 0 wrong`.
    4. `scripts/readme.mjs --partial --note <file> --apply`. The evidence is `readback byte-identical`.

## Move a repository to another project

Use this when the user decides that the issues of one repository belong to another project. The move is in two parts: the user changes the config, then `scripts/move.mjs` moves the items.

1. The user changes the `project` of the repository in the config file `config/repos.json`. This is the user's step, not the script's. Use the config of the workspace's main checkout, not the copy of a worktree, which can map the repository to another project. `move.mjs` reads the file given as `--config` and exits 2 when it does not map `--repo` to `--to`. It exits 64 when `--config` is missing.
2. Write a defs file in the work dir, a JSON file with three keys:
   - `options`: the road blocks to add to the target project. Each has a `name` and a `color`. Give `from` (an option name in the old project) to copy its description, or a `description` for a new block.
   - `blocks`: how each option of the old project maps to an option of the target project (`Standalone` included).
   - `issues`: overrides for single issues, `"<owner>/<repo>#<N>": "<option in the target>"`. A key of another repository that is already in the target project only has its value changed.
3. Run the script as a dry run:

   ```
   node "${CLAUDE_PLUGIN_ROOT}/skills/groom/scripts/move.mjs" --workspace "${CLAUDE_PROJECT_DIR}" --repo <owner/name> --from <owner/N> --to <owner/N> --defs <file> --config <config file>
   ```

   It reads both projects, prints the plan, and writes only `move-plan-<from>-<to>.json` in the work dir. Check the number of items per target block, the new options, the overrides, and the open issues of other repositories that will become `Standalone` in the old project. It exits 1 and prints `NO TARGET` for each item that has no target option.
4. The script moves every open item of the repository that the old project holds. Its item list does not tell issues from pull requests, so the open pull-request items of the repository move with the issues. Say so to the user when you show the plan.
5. Show the plan, and ask once. After the user's yes, run the same command with `--apply`. It does these steps in order:
   1. Adds the missing options to the target project, keeping every existing option id, and checks that no value changed.
   2. Adds each item to the target project and sets its value, 10 per call.
   3. Reads each value back by item id, and prints `<to> readback: <n>/<total> right`. When a value is wrong, it prints it and `<from> left untouched`, and exits 1 before any removal.
   4. Removes the moved items from the old project and reads each one back by item id. When a removed item can still be read, it prints `<from>: <n> removed items can still be read by id: …` and exits 1, before the next step. Then it sets the open issues of other repositories that hold a mapped option there to `Standalone`.
   5. Removes each mapped option that no item of the old project holds any more, only when the re-read item list has the size that is expected. Otherwise it removes none and prints why. An option that an item still holds, a draft item included, stays, and the script lists it.
   6. Prints the readback of the old project.

   Closed items stay in the old project, so its iteration history keeps them.
6. Read the line `items in <to> whose repository maps elsewhere: …`. The script prints it after it reads both projects, and with `--apply` once more as its last line. GitHub's "auto-add sub-issues" workflow adds the sub-issues of each issue added to a project, and it can lag. A listed item is a stray. Run the dry run again later, and remove each stray from the target project only after the user agrees.
7. Update the README of both projects: the repository list, the road-block table and a dated note of the move. Then run `gvt-fleet sync` and `gvt-fleet ready --all`, and check the class of the moved issues.

Exit codes of `move.mjs`: 0 moved (or a dry run); 1 an item with no target, a refusal, a GitHub failure or a value that reads back wrong; 2 the config does not map `--repo` to `--to`; 64 usage.

## Dispatch the grooming

Use this when the user asks for the grooming of "Propose and set the Next goal", or of "Close the iteration and promote Next" from step 3, to run as a task worker, not in this session. The worker gets its own worktree of one repository, and its final pull request carries the retro's changes. `scripts/dispatch-groom.mjs` builds the worker's prompt and starts the task, as the coach skill's triage task helper does (see "Release and triage tasks" in the coach skill).

The script takes `<after-promote|next-only> <owner/name> <slug>`, and optional `--project <owner/N>` and `--apply`. `<owner/name>` is the repository whose base clone holds the worktree, and `<slug>` is the task name. Both come from the user.

1. Choose the mode. The script decides from the dates of `iteration list`, which cannot tell a promote from an iteration that started the day after the previous one ended on its own. So ask the user which mode applies, and do not take it from the dates alone.
   - `after-promote`: a promote ended an iteration today. The project needs a Now that starts today or later and a completed iteration that ended today or later. The worker does steps 3 and 4 of "Close the iteration and promote Next" (the Standalone issues that join the new Now, and the README history), then "Propose and set the Next goal", then "Report".
   - `next-only`: a Now runs, no promote ran today and the project has no Next iteration. The worker does "Propose and set the Next goal" and "Report" only.
2. Run the script with no `--apply`. It reads `iteration list` and `status` through the CLI, and reads the Now items and, for `after-promote`, the old Now items from the project side. Without `--project`, it covers every project that fits the mode and names each other project on stderr as `skipped <project>: <why>`. With `--project`, it covers that project and refuses when it does not fit. When no project fits, it prints `REFUSED: no project fits <mode>` and exits 1, and writes and dispatches nothing. A usage error exits 64 before any CLI call.
3. The dry run writes no file. It prints `prompt:`, the prompt, and `command: gvt-fleet dispatch --task …`. Show the prompt to the user. It states which sections the worker runs and no others, and that the worker:
   - asks the user once for each batch of writes, and writes only what the user approved;
   - never dispatches a worker of an issue and never runs `iteration promote`, and names a Now issue that has no worker in its report, for the coach to start;
   - writes no private name in a public repository;
   - runs the retro, puts its changes in side pull requests that the user merges, then opens one final pull request into `main` that the coach merges.
4. Ask once. After the user's yes, run the same command with `--apply`. It writes the prompt to `<workspace>/state/prompts/<owner>-<name>@<slug>.txt` and runs `dispatch --task <owner/name> <slug> --prompt-file <file>`.
5. Report the result of the dispatch from its output: `status`, `key`, `step` and `reason`. Say that the user can follow the worker with the coach skill. The script exits 0 when the task started, 1 on a failed read, a refusal or a failed dispatch, and 64 on usage.

Start one grooming task at a time.

## The contract

This skill was written for `coach.contract: 2`. The preflight refuses any other number. The canonical list of keys is `wiki/coordinator/coach-skill-contract.md` in the repository of this plugin, next to the CLI's source. A test there compares the union of this table and the coach skill's table with the keys that page says the skills read. The skill reads only these keys. A key that is missing from the output means "not reported". Report it that way. Do not read it as an empty value.

| Command | Keys read |
|---|---|
| `check-config` | `coach.contract`, `coach.workspaceRepo` |
| `sync` | `errors`, `stopped.reason`, `stopped.resetAt` |
| `status` | `workers[].key`, `state`, `reason`, `tasks[].key`, `tasks[].state`, `tasks[].reason`, `tasks[].detail`, `tasks[].session.shortId` |
| `ready` | `issues[].key`, `issues[].title`, `issues[].ready`, `issues[].reasons`, `issues[].class` |
| `class` | `status`, `class`, `previous`, `iteration.id`, `iteration.title`, `reason` |
| `dispatch` | `status`, `key`, `step`, `reason` |
| `road-block` | `status`, `option`, `previous`, `options`, `wouldAdd`, `wouldWrite`, `reason` |
| `iteration list` | `projects[].project`, `projects[].pointer`, `projects[].iterations[].id`, `projects[].iterations[].title`, `projects[].iterations[].startDate`, `projects[].iterations[].duration`, `projects[].iterations[].role` |
| `iteration plan` | `status`, `added`, `iterations[].id`, `iterations[].title`, `iterations[].startDate`, `iterations[].duration`, `iterations[].role`, `reason` |
| `iteration promote` | `status`, `from.now`, `from.next`, `to.now`, `to.next`, `reason` |

The `dispatch` row covers `dispatch --task`, which the coach skill's triage task helper runs. The `class` and `iteration plan` rows list the keys that `scripts/set-next.mjs` checks in the replies of the commands it runs, and "Close the iteration and promote Next" reads `class` replies too. The `iteration promote` row lists the keys of the command that "Close the iteration and promote Next" runs. These commands write to a project's Iteration field or to an issue's class. Run them only in those sections, after the user's yes.
