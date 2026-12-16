---
name: harness-setup
description: Use when the user invokes /harness-setup or asks to set up, run, or check harness-kit with its command line tool (harness-kit) in a project. Installs the CLI, detects AI coding tools, imports their configs into harness.yaml, compiles it back, and checks for drift. Previews and asks before anything is written.
behavioral_scope: "Runs harness-kit CLI commands during this workflow only. No persistent behavioral changes."
---

# Set Up and Work With harness-kit

This skill drives the `harness-kit` CLI. The other `harness-*` skills in this plugin edit files directly and do not need it.

## Rules

1. **Preview, then ask.** Run the preview, report it, and wait for the user's approval before any command that installs or writes. One approval covers one command.
2. **Never print secret values.** `import` and `compile --dry-run` can echo credentials from existing config files. Run them only with the output filters below, exactly as written. Do not open config files such as `.mcp.json` or `.cursor/mcp.json` to inspect them. Refer to credentials by variable name.
3. **No prompts.** Your shell cannot answer interactive questions. Always pass `--target` to `compile`.

## 1. Install

Run `harness-kit --version`. If the command is missing, ask, then run:

```bash
npm install -g @harnessprotocol/cli
```

It needs Node 24 or later.

## 2. Detect

```bash
harness-kit detect
```

Report which tools were found, and which are marked "needs confirmation".

## 3. Import

Skip this step if `harness.yaml` already exists; go to step 4.

Preview. The filter hides conflicting values and the generated YAML:

```bash
harness-kit import --dry-run 2>&1 | awk '/^\[DRY RUN\]/{exit} /^      [a-z0-9-]+ \(.*\): /{sub(/\): .*/, "): (value hidden)")} {print}'
```

Summarize the MCP servers, instructions, skipped files, warnings, and any conflicts between tools. For a conflict, name the field and the tools that disagree. Add `--global` only if the user wants their user-level config included.

After approval:

```bash
harness-kit import 2>&1 | awk '/^      [a-z0-9-]+ \(.*\): /{sub(/\): .*/, "): (value hidden)")} {print}'
harness-kit validate
```

`import --force` overwrites an existing `harness.yaml` and asks a question in the terminal, so give that command to the user to run.

## 4. Compile

Choose targets from the detect results and confirm them with the user. Preview, keeping only the summary:

```bash
harness-kit compile --target <ids> --dry-run 2>&1 | sed -n '/^\[DRY RUN\] Preview/,$p'
```

If it prints nothing, the output is up to date or the command failed. Run `harness-kit validate` to see which.

Walk through each file in the summary and repeat every warning. Before asking for approval, tell the user:

- Compile replaces servers in existing config files that share a name with one in `harness.yaml`. A literal credential there becomes a variable reference. They should save the value and set the variables listed under `env:` in `harness.yaml`.
- Files tracked in git can be restored with git. Untracked files cannot, so suggest a copy first.
- To read the full file contents, they can run the dry run in their own terminal.

After approval:

```bash
harness-kit compile --target <ids>
```

## 5. Afterwards

| Need | Command | Writes |
|------|---------|--------|
| Are compiled files in sync with `harness.yaml`? | `harness-kit check --target <ids>` | No |
| What is installed, and where has it drifted? | `harness-kit status` | No |
| Which resources are missing from another tool? | `harness-kit sync` | No, until `--yes` |
| Apply an edit to `harness.yaml` | Step 4 again | After approval |

`harness-kit sync --yes` copies resources between tools and can run another tool's plugin installer. Preview with `harness-kit sync`, narrow it with `--only`, `--from`, or `--to`, and ask first. Never pass `--reveal-secrets`.

`harness-kit diff` shows file contents line by line. Suggest the user run it in their own terminal.

For anything else, read `harness-kit <command> --help`.
