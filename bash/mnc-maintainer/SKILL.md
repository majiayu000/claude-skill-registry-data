---
name: mnc-maintainer
description: 'Before any code is written, find the latest version of every direct dependency and check that the set fits together: peer ranges, Node engines, Requires-Python and Requires-Dist pins, deprecations and major jumps. Like Dependabot, but run first. Use at the start of a task, before adding or upgrading a dependency, and before a release.'
---

# Maintainer: latest versions that work together

> Department: **Security** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Run this before writing code, so the work starts on versions that are current and fit each other.

## Procedure

1. Run the check from the repo root:
   `python3 ~/.agents/skills/mnc-maintainer/scripts/deps.py check --out .mnc/evidence/dependencies.md`
   It reads `package.json` (with `package-lock.json`), `requirements*.txt` and `pyproject.toml`, asks registry.npmjs.org and pypi.org, and never installs anything.
2. Read the table: current, newest your range allows, latest.
3. Read the compatibility list:
   - **high**: a peer range, engine or pin that the latest set breaks. Do not upgrade that package until it is solved.
   - **medium**: a missing peer, a Node or Python version the project still allows but the new release drops, a deprecated release.
   - **low**: a major upgrade. Read its changelog or migration guide before you take it.
4. If latest does not fit, try `--target wanted` (the newest your ranges allow) and pick the newest set with no high finding.
5. Propose the set to the user with the reasons. Upgrading is an install: it waits for their yes.
6. After their yes, prove it on a branch: install with the package manager (`npm install`, `pip install -r ...`), let it write the lockfile, then run `npm ls --all` or `pip check`, then the full test suite (`mnc-test-suite`).
7. Record the chosen set and the test result in `.mnc/evidence/dependencies.md`, and log it: `mnc ledger add --action vet --dept security --name dependencies --result <ok|blocked>`.

## What this proves and what it does not

- It proves the declared ranges fit together on paper: peers, engines, Requires-Python and Requires-Dist between your direct dependencies.
- It does not prove the code runs. Ranges can be wrong, and breaking changes inside an allowed range happen. Only the install on a branch plus the test suite proves that.
- It reads direct dependencies only. Transitive conflicts show up in step 6 (`npm ls --all`, `pip check`).
- It covers npm and PyPI. For Go, Rust, Java and others, use the ecosystem's own command (`go list -m -u all`, `cargo update --dry-run`, `mvn versions:display-dependency-updates`) and record the result the same way.
- Security advisories are `mnc-supply-chain`'s job (OSV-Scanner). Run both.

## Rules

- No upgrade without the user's yes, and never straight on main.
- One major upgrade per change, so a failure points to one package.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event security design "dependencies checked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
