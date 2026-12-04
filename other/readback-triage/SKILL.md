---
name: readback-triage
description: Use after a review round to run the reproductions, sort findings into MUST/SHOULD/CONSIDER/Pre-existing, apply the round caps, and produce the issues list.
---
# readback-triage

Decide what happens to each finding. Only a MUST starts another round.

## Steps
1. Run each MUST reproduction against HEAD yourself and record the command and exit code; a person runs MANUAL steps. Do not trust a reviewer's "reproduced". If it does not fail, drop the finding and say so. A weakened-test MUST has no failing command: its reproduction is the diff hunk (`git diff <base> -- <test file>`), which you confirm by reading it.
2. Classify:
   - MUST: security hole, data loss, hang, regression, broken behaviour, or a test deleted, skipped or loosened without the request asking for it. Blocks merge.
   - SHOULD: real, not blocking. Fix now only if about 10 added lines and it gets its own test; otherwise issues list.
   - CONSIDER: optional. Issues list only.
   - Pre-existing: real, but not introduced by this diff. Issues list only; never starts a round or counts toward a cap.
3. Order the fixes for each MUST and accepted SHOULD. A fix adds code and a test that fails without it; no rewrites of surrounding code.
4. Apply the round caps below. If another round is due, run readback-review on the fix diff only, with earlier findings as probes.
5. At zero MUSTs, stop and write the issues list.

## Round caps
Round caps: T0 none. T1: one review; if it finds a MUST, fix, then one re-review of the fix diff only (max 2). T2: R1 full diff, R2 fix diff only, R3 only if R2's MUST is in code the last fix wrote; hard cap 3. Pre-existing findings never count. A MUST open at the cap goes to a person, who picks one: split or re-plan the chunk (the default to recommend), waive the cap for one more round on the fix diff only (a narrow fix with a test that fails without it), or accept the risk in writing. Record each waiver in the issues list. No fix merges unreviewed unless a person waived its review in writing.

## Output format
```
## Triage round <n> of <cap>
MUST: <n> -> fix list: ...
SHOULD fixed now: ...   SHOULD deferred: ...
CONSIDER: ...
Pre-existing: ...
Reproductions run: <finding -> command -> exit code, or MANUAL by <person>>
Decision: <another round | merge-ready, awaiting a person | at cap: escalate to a person>
Waivers: <round n waived by <person> for <fix>, or none>
Review cost: <reviewer model and tokens or $ per round, as the tool reports it, or unknown>

## PR summary (for the person reviewing the PR; paste as is)
Request: <one line>   Tier: <T>   Rounds: <n>/<cap>
Gates: <command -> exit code, one per line>
Fixed after review: <finding -> test that proves it, or none>
Read first: <the 1-3 files where a person's eyes matter most, and why>
Open risks: <the issues list, one line each>

## Issues
- BROKEN: <fails now>. Fix: <what, or "not done">.
- RISK: <fails later>. Fix: <...>
- NOT DONE: <unbuilt or skipped>. Fix: <...>
- UNKNOWN: <not checked, and why>. Fix: <how to check>
(one line each; name the environment; if none, write "None.")
```

## Rules
- Merge only on a person's say-so.
