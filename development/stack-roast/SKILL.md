---
name: stack-roast
description: Roasts a project's tech stack with a score for libraries doing the same job, deprecated picks and mixed lockfiles, then says what to merge first. Use when asked to roast our stack, why we ship three date libraries, or which redundant library to drop.
---

# Stack Roast

Roast the stack, never the developer. Every stack is the fossil record of deadlines, so every joke must have a package name from the script behind it, and every finding needs a real fix after it.

## 1. Run the script

```bash
python3 scripts/stack_roast.py                        # project in the current directory, whole tree
python3 scripts/stack_roast.py path/to/repo --json    # every finding with evidence, for follow-ups
python3 scripts/stack_roast.py --svg roast.svg        # also write a 1200x630 card (dark theme)
python3 scripts/stack_roast.py --svg roast.svg --theme light --no-credit
python3 scripts/stack_roast.py --svg roast.svg --show-paths   # paths on the card, only if the user asks
```

Offline and read-only: it reads manifests and never installs, runs a package manager or contacts a registry.

It reads package.json (`dependencies`, `devDependencies`, `workspaces`), `requirements*.txt`, pyproject.toml (`[project]`, optional-dependencies, `[dependency-groups]`, Poetry tables), go.mod (`// indirect` skipped), Cargo.toml, Gemfile, composer.json and pubspec.yaml. It walks the whole tree, so monorepo members are read too; node_modules, vendor, .git, venvs, build output and caches are skipped. On Python older than 3.11, TOML goes through a small built-in reader and the report says so.

| Finding | Meaning | Penalty |
|---|---|---|
| `same-job` | 2+ tools for one job in one manifest (dates, HTTP client, state management, test runner, ORM, CSS framework / CSS-in-JS, CSS preprocessor, utility belt, logging, schema validation, web framework, async runtime) | 10 |
| `same-job` split | the same, but the tools sit in different manifests of one repo (workspaces) | 5 |
| `deprecated` | officially deprecated or maintenance-mode per its maintainers: request, tslint, node-sass, moment (maintenance mode), nose. Sources in `references/sources.md` | 8 |
| `kitchen-sink` | over 100 direct dependencies in one manifest. A heuristic, and labelled as one | 10 |
| `both-lockfiles` | 2+ of package-lock.json, yarn.lock, pnpm-lock.yaml, bun.lock in one folder | 8 |
| `types-in-deps` | `@types/*` in `dependencies` instead of `devDependencies` | 3 |

Score = max(0, 100 - the penalties above), printed with its formula. Packages of one tool count once (`redux` + `@reduxjs/toolkit`, `prisma` + `@prisma/client`), and Emotion is not counted when MUI or Chakra, which require it, is present. The job table is `SAME_JOB` in the script, one dict, easy to extend.

Exit codes: `0` roasted (with or without findings) · `1` the SVG could not be written · `2` not a directory, or no manifest found. On `2`, say which manifests the script looks for and stop.

This is not a vulnerability, outdated-version or unused-package audit (that is `dependency-doctor`), and it does not weigh installs on disk (`dependency-weigh-in`). Point there when the user asks for those.

## 2. Deliver the roast

Read the output first. If a note says a requirements file looks like `pip freeze` output, say its Python hits may be inflated by transitive packages before roasting them.

1. The score and verdict line, exactly as printed, plus the formula in one line.
2. 4-6 roast lines, worst first, each naming the packages: "moment, dayjs and date-fns walk into a bundle. Only one of them needed to." Tone: a friendly code review at the pub. Fun at the stack's expense, never at a person's; no "who picked this", no guessing at the team's skill.
3. One honest compliment the numbers support (no deprecated packages, one lockfile, a clean ecosystem).
4. If a card was written, give its path. It shows package names only, no paths or project name unless `--show-paths`.

If there are no findings, say so plainly and do not invent roast material the script did not find.

## 3. The serious part

Rank what to fix, using the `effort` field and the findings:

1. **Remove first:** the cheapest win with the biggest overlap. Usually a `deprecated` or low-effort `same-job` (HTTP client, logging), or `both-lockfiles` (delete one file, set `"packageManager"`).
2. **For each overlap:** which tool to keep, and why. Count imports before choosing (`grep -rl "from 'dayjs'" src | wc -l` or similar); the most used one is usually the cheapest to keep unless it is the deprecated one. Name the migration effort (low, medium, high from the output) and what it involves: codemods where they exist, a shared wrapper module, then a lint rule (`no-restricted-imports`, ruff `banned-api`) so the loser does not return.
3. **Split overlaps across workspaces:** standardise in a shared package first, then migrate one workspace at a time.
4. **kitchen-sink:** suggest the `dependency-doctor` skill to find unused packages before anything else.

Offer to make one change at a time, with tests and build after each. Do not edit manifests, delete lockfiles or uninstall anything without a yes.

## 4. Caption (optional)

Plain, one number, no hype:

```text
Our stack scored 54/100. We had three date libraries.
Down to one by Friday.
```

## Do not

- Roast or name people, or speculate about who added a package and why.
- Call a package deprecated unless it is in the script's `DEPRECATED` list with a source in `references/sources.md`. "Old" or "unfashionable" is not deprecated.
- Put manifest paths, private package names or the project name on a card meant for posting unless the user asked.
- Invent or round the score, or add findings the script did not report.
- Change manifests, lockfiles or installs without the user's go-ahead.
