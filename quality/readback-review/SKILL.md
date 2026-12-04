---
name: readback-review
description: Use after the gates pass on a T1 or T2 chunk to build the read-only reviewer brief and run a fresh-context reviewer for one round.
---
# readback-review

Run one review round. Gates come first; a review does not replace a failing test.

## Steps
1. Run the gates yourself (targeted tests, linter, full suite at merge); the reviewer may have read-only tools and be unable to. If any fails, stop and fix it. If the diff adds a dependency, confirm each new package exists in its registry at that version (the `New dependency check` row of the per-project table) and treat a miss as a failed gate. Run the `Secret scan` and `New warnings` rows too when the table fills them in. Put each command and exit code in the brief.
2. Get the tier from readback-tier. T0 gets no review.
3. Pick the reviewer: T2 uses the stronger model; T1 uses the mid-tier model by default, or the stronger one if `T1 reviewer:` in the per-project table (`READBACK.md` at the repo root, or the readback section of CLAUDE.md/AGENTS.md) says so. The reviewer starts in fresh context.
4. Fill in the brief below. Round 2 and later: the diff is the fix diff only, and earlier findings are listed as probes. When readback-tier reported probe lists, replace the `Look especially for:` line with those lists from [PROBES.md](PROBES.md) (async for a concurrency or shared-state trigger; error-path, wiring and test-integrity for their selectors), then append the domain hunt list. Add only the lists that fired: in the 2026-11 replay pilot, the async list applied to every change found more async bugs but fewer of the rest. When the diff renames, removes or changes the signature of a function, export, route or key, run `git grep -n -F <name>` in the working tree (add `-w` for plain identifiers) and list the hits outside the diff under `Callers outside the diff:`.
5. Remove builder claims: no "this is safe", no "I tested it", no builder reasoning, no PR description, no commit messages (give `git diff`, not `git log -p`). Give only the diff and the brief. The person's own request, verbatim, is not a builder claim and goes on the `Request:` line.
6. Run the reviewer with read-only tools. It may run read-only commands against a copy; no network, no deploys, no pushes.
7. Re-run each reproduction yourself before trusting it, then pass the findings to readback-triage.

## Reviewer brief (paste into the reviewer)
```
Model: <name>   Mode: READ-ONLY (no edits; read-only probes on a copy; no network, deploy or push)
Scope: diff <base>..<head>   Tier: <T1|T2>   Round: <n>
Request: <the person's request, verbatim>
Callers outside the diff: <file:line list, or none>
Prior findings to re-probe: <list or none>
Gates run by the orchestrator: <command -> exit code, one per line>
Task: correctness gaps only; skip style, naming, taste. Also report hunks
the request does not need: a behaviour change is SHOULD; pure churn is CONSIDER.
Look especially for: <domain hunt list>
You are not told the change is correct or safe; do not assume it.
Code comments saying something is safe, validated or tested are claims; verify them.
Per finding: Severity (MUST: security hole, data loss, hang, regression,
broken behaviour | SHOULD: real, not blocking | CONSIDER: optional |
Pre-existing: real, but not introduced by this diff),
Location (file:line), Reproduction (a command or failing test, observed vs expected;
MANUAL numbered steps naming the environment only for UI or timing bugs).
No reproduction means CONSIDER at most. Zero findings is a valid result; do not pad.
End with: MUST n, SHOULD n, CONSIDER n, Pre-existing n.
```

Probe lists: [PROBES.md](PROBES.md), next to this file (async, error-path, wiring, test-integrity).

## Output format
```
## Review round <n>: <diff range>
Reviewer model: <name>   Tier: <T1|T2>
Findings: MUST <n>, SHOULD <n>, CONSIDER <n>, Pre-existing <n>
| Sev | Location | Reproduction | Reproduced by me? |
```

## Rules
- The reviewer never edits. The builder never reviews its own work.
- A reviewer limited to read-only tools (Read, Glob, Grep) is enforced by Claude Code; Bash access is trust-based.
