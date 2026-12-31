---
name: agents-file-coverage-gate
description: "Find source directories missing an AGENTS.md and scaffold them. Triggers: AGENTS.md coverage, 查/补 AGENTS.md, 一键补 stub, CI 卡关. Writing one AGENTS.md → just edit it."
---

# AGENTS.md File Coverage Gate

Use this skill to find the source directories of a repository that have no `AGENTS.md`, to create stubs for them, and to set up a check that keeps the coverage complete. An `AGENTS.md` tells agents the rules for its directory. This page calls it a contract.

The check is a script. This skill runs it. It does not decide when a change requires an update of a contract, or which rules a contract should contain. `product-rd-workflow` decides that, in its spec / repo-contract sync gate.

## What the script checks

- **The root of the repository and every directory that directly contains a source file** need an `AGENTS.md`. A Go package such as `dal`, `service` or `handler` counts, although it has no manifest of its own.
- **The closest contract applies.** For an edited file, that is the nearest `AGENTS.md`, going up from its directory. The root does not need an index of the others.
- **Files that count** are tracked files, and untracked files that Git does not ignore. Outside a Git work tree, the script looks at all files.
- **Skipped directories:** hidden directories, and those with names such as `vendor`, `node_modules`, `dist`, `build`, `gen`, `generated`, `testdata` or `fixtures`. The script has the full list, `exclude_segments`.
- **It checks one repository at a time.** Point `--repo` at the repository itself, not at a folder with several repositories side by side, such as a checkout of a whole GitLab group. If the folder is not in a Git work tree but contains repositories, the script stops with exit code 2 and lists them. Run it once for each.

The script only checks that a contract exists and is not empty. A reviewer has to judge whether its content describes the directory correctly. So in a health check of a project, use it as evidence of coverage, and of nothing else.

## Run it

The script is part of this package: `product-rd-workflow/scripts/check-agent-contract-coverage.sh`. Find it in the installed ccl-skills plugin (if the plugin cache holds several versions, take the newest), and run it on the target repository. Never copy it into a repository just to run it. Only a Git hook or CI needs a copy.

1. **Scan:** `bash <script> --repo <dir> --check`. It lists missing, empty and symlinked contracts. The exit code is 0 even if there are gaps, so it does not break the build of a repository that has never been checked.
2. **Create stubs,** if the user wants to close the gaps: `--fix` writes a stub into each directory without a contract. It never changes an existing file, and it never writes through a symlink. If the contract or a directory above it is a symlink, it only reports that.
3. **Fill in every stub.** The script accepts an unfilled stub, because the file is not empty. So you must go through all of them yourself. **Edit only `AGENTS.md` files.** A contract contains:
   - what the directory is for
   - what it may and may not depend on, and the layering rules. For example, the logic layer never accesses the database directly, only through the data access layer
   - its invariants: what must always hold
   - the commands to build and test
   - a link to the nearest contract above it
4. **Enforce:** `--enforce` exits with 1 if a contract is missing, empty or a symlink. It looks only at tracked and staged files, which is what a commit contains, so stage new contracts first. Once the repository has no gaps, add it to pre-commit or CI.

**Keep every contract short.** When a session starts, Codex concatenates the contracts from the root of the repository down to the working directory, and stops adding files once their combined size reaches a limit. The limit is `project_doc_max_bytes`, 32 KiB by default. So a long contract near the root can crowd out the ones further down, and the documentation does not mention a warning. Contracts outside that path are not loaded automatically. This is what the [Codex guide to AGENTS.md](https://developers.openai.com/codex/guides/agents-md) says; check it against the installed version. Tools that follow the agents.md convention use the nearest contract for each edited file instead. Short contracts work for both.

Options for a project or language: `--source-ext ".tf .razor"`, `--exclude "migrations gen"`, `--name <filename>`. See `bash <script> --help`.

### Before you trust a clean result

The script finds source directories by file extension. It has a built-in list for common languages, and `--source-ext` adds to it. A directory whose files have another extension, such as `.zig`, `.tf` or `.razor`, or none, such as `Dockerfile` and `Makefile`, is not scanned, and the script does not say so.

So before you rely on a clean result, or let `--enforce` block anything, make sure that the list covers every language whose directories should have a contract. Add what is missing, or record those languages as a known gap. Never report full coverage from an incomplete list.

## One-time setup of a repository

After this, each commit or CI run checks the coverage without an agent.

1. **Copy the script** into the repository, for example to `tools/`. This is the only reason to copy it: a Git hook or a CI runner cannot reach the plugin cache.
2. **Close the gaps:** run `--fix`, and fill in every stub.
3. **Add the check** to a Git hook, or to CI or `make lint`: `bash tools/check-agent-contract-coverage.sh --enforce`.
   - To share a Git hook with the team, commit a `hooks/` folder, and have a setup script run `git config core.hooksPath hooks`. Git keeps this setting separately in each clone, so committing the folder is not enough.
   - As long as there are gaps, use `--check`, which only warns. Switch to `--enforce` when there are none.

This skill can do all three steps. After that, you need it only for an occasional check.

## When another skill fits better

- When a contract has to change, or which layering rules to set → the sync gate in `product-rd-workflow`.
- An agent's tool-call or function schema, or its calling contract → `llm-inference-integration`. That is not an `AGENTS.md`, so never look for it with this script.
- Writing or changing one `AGENTS.md` → just edit the file.
