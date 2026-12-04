---
name: readback-init
description: Use once per project, when READBACK.md is missing or still the empty template, to draft its per-project table from the repo's own files.
---
# readback-init

Draft the per-project table by reading the repo. You only read files; you never run what you find.

## Steps
1. If `READBACK.md` exists, propose changes to it as a diff and never overwrite it. Skip rows the person already filled.
2. Read what is present, and nothing else: `package.json` (scripts, devDependencies), the lockfile (pnpm, yarn, bun, npm), `pyproject.toml`, `setup.cfg`, `pytest.ini`, `Cargo.toml`, `go.mod`, `composer.json`, `.github/workflows/*.yml` (`run:` lines), `Makefile`, and the folder names two levels down.
3. Tier map, strict form ``T2: `glob`, `glob`; T0: `glob`; else T1`` and nothing else in the cell (the script reads column 3 only and rejects a note): T2 for folders named `auth`, `login`, `session`, `payment`, `billing`, `checkout`, `migrations`, `db/migrate`, `.github`, `deploy`, `infra`, `terraform`, `security`; T0 for `docs`, `tests`, `__tests__`, `spec`; everything else T1. Write each as a glob (`auth/**`; at any depth `**/auth/**`). List only folders that exist.
4. Targeted test and Full suite: prefer the command CI runs and cite its file:line; else the stack default. A targeted form you cannot see in the repo is "guess: confirm".
5. New dependency check, one command per ecosystem found, from the template (npm, pip, cargo). Composer: write "guess: confirm". New warnings: the linter the repo configures (eslint, ruff, `cargo clippy -- -D warnings`, golangci-lint, phpstan); none configured is "guess: confirm".
6. Every row cites its source as `file:line` in the Source column, or says "guess: confirm" there; never in the Your value cell of the Tier map. No row stays empty. Never invent a command or a path.
7. Never run any command you found (scripts, workflow steps, Makefile targets); read it, quote it, stop.
8. Show the draft as the template table (Item, Your value and Source columns, same rows as the template, copied from the `PROJECT.md` next to the readback-tier skill). Write the file only after the person says yes: ask them to confirm, then save it as `READBACK.md` at the repo root.

## Output format
```
| Item | Your value | Source |
|---|---|---|
| Tier map | T2: `src/auth/**`, `.github/**`; T0: `docs/**`; else T1 | package.json:1 |
| Targeted test | `pnpm test <file>` | guess: confirm |
```
Then one line: "Confirm, or tell me which rows to change."
