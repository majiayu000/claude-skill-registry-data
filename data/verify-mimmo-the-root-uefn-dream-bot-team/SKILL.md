---
name: verify
last_reviewed: 2026-12-22
sources: [original]
description: Check a change to the kit by really running it - fresh clone, install, start the console, load every page, cases that must fail, shown output. Use before saying a kit change is done, and before a release.
---

# verify: check a change by running the kit

A passing unit test is not proof that the kit runs. Run this, read the output, paste the last lines in your report.

## One command

From the kit repo (the folder with `update-my-profile.cmd`):

```
python user-level-skills/verify/verify_kit.py --source . --with-changes
```

- `--source .` clones your local commits; without it the public repo is cloned.
- `--with-changes` adds your uncommitted files on top of the clone.
- `--keep` keeps the throwaway folder (clone, user folder, test project, `console.log`).

## What it does, in order

| Step | Real command | PASS means |
|---|---|---|
| clone | `git clone --quiet <source> <tmp>/clone` | a fresh copy, nothing from your machine |
| install | `update-my-profile.cmd` with `USERPROFILE=<tmp>/home` | same version, no agent or skill missing |
| test project | copy `project-template/` to `<tmp>/TestIsland/Content` | only test data |
| start console | `python Claude/hooks/agent-console-server.py <free port>` | `/session` answers |
| pages | every page file plus `/manual/` | 200, own content |
| shipped numbers | `GET /kit-numbers` against `docs/kit-stats.json` | a first install shows the shipped numbers, not zeros |
| must fail 1 | `POST /pipeline-control` without the console's header | answer 403 |
| must fail 2 | the test project's numbers set to zero | the numbers check reports them |

The last line is `VERIFY OK` (exit 0) or `VERIFY FAILED: <steps>` (exit 1).

## Rules

- Never say "verified" without the output of this run.
- A case that must fail and does not is a failed check, not a warning.
- Your own `~/.claude`, projects and running router are not touched: the throwaway user folder has no router when the console starts.
- Not covered: UEFN and the MCP connection. Check those with a session smoke test.
