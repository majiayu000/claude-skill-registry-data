# Find a question worth asking across several jobs

Start with the candidate's actual goals. Compare only roles they would seriously consider. First test the desired work and the demand hypothesis with [the discovery conversation](discovery.md). Do not mix employers they ruled out into a target count. A large number of similar jobs can otherwise make a weak direction look attractive.

## See the decision behind the title

For each promising team, write a three-line case.

1. **The bottleneck.** Which constraint is expensive right now? Use one dated source such as a deployment, user case, hiring brief or annual report. Label marketing claims. Funding and buzzwords cannot establish adoption.
2. **The hire's decision.** Which trade-off would this individual own? Cite the job description. Look for an output with consequences, such as a launch criterion, schedule, allocation or exception rule. Flag advisory, account-management and engineering requirements separately.
3. **The candidate's proof.** Name an analogous decision from a verified claim, the method and its measured scope. Name the strongest counterexample. Predict a specific interview objection and how the person can answer honestly. If only a keyword matches, look elsewhere.

Write at least one search query about the underlying problem without the current job title and one using an adjacent title. Prefer a relevant problem in an unfamiliar industry over a familiar title that lacks the desired decision. Surface a promising team with no verified vacancy separately.

## Check what would change

In a private workspace create the [screening input](format.md) yourself. Record both current and future constraints as supplied by the candidate, including unknowns. Keep uncertain personal contributions distinct from known team results. Mark a plausible but unresolved statement as unverified, citing the exact context that raised the question. Do not create claims from an employer's wish list. Keep hypothetical statements out of all application copy.

Build a small plan like the following. E8 must already be an unverified claim in the search file. Supply one question for each distinct unresolved claim, up to 32. A question may have a negative answer.

```json
{"questions":[{"id":"Q1","claim":"E8","ask":"Who delivered the training, and what did you personally do?"}]}
```

From this skill folder run the checks with the actual review date.

```sh
python3 scripts/shortlist.py SEARCH.json --as-of YYYY-MM-DD --json
python3 scripts/leverage.py SEARCH.json PLAN.json --as-of YYYY-MM-DD --json
```

The baseline contains the actual shortlist. The hypothetical block reports additional distinct jobs for each supported answer and for each pair. A pair's joint_only keys require both. The withdrawals list tests which current jobs would lose essential support if one claim were retracted. Other constraints remain fixed. A missing source stays missing. The tool cannot estimate which questions a person can answer, whether the links are valid or whether a recruiter will respond.

- Show one short decision before asking anything. Give the candidate their current options, the highest-value question and why it matters. Ask at most one neutral question per turn when welcome. Accept “none” or a skip. Resolve a serious contradiction first even if it affects fewer roles.
- Test paired facts privately when a priority role requires both. Ask a second question only on a later turn if still useful. If one question alone changes the same jobs, ask only that one. If nothing changes, avoid unnecessary prompts. Check employer-side constraints independently where possible.
- Name all counts as conditional. Do not show the potential gain as pressure to agree. Do not edit the evidence bank based on a scenario. When someone answers, update the claim to the exact facts given, including corrections and sources. Revisit every requirement that cites it and rescreen.
- Run the same reasoning in prose if tools are unavailable. State what was checked, and avoid an exhaustive claim for a partial comparison.

## Test a shared assumption

A candidate may describe the same delivery in their summary, work history and project section. Three mentions can all depend on the same personal contribution. A source supports what was said. It cannot establish that the account is correct.

1. Find the work that separates a preferred role from the best fallback. If the role needs independent authorship, distinguish what was written, run, tested or approved. If attribution conflicts or rests on an ambiguous team claim, treat it as unverified. Ask for the last concrete change and who made it. Never introduce a vague doubt merely to hold up a sound application.
2. List the evidence IDs derived from that same action. Keep unrelated work separate. Run the hypothetical test on the group together, even if each claim could back up the others. Do not edit the source history to run a what-if.
3. Give one comparison in ordinary language. “If you wrote the check, automation is worth pursuing. If you ran it and documented failures, software testing still has direct support.” If neither is viable, name the constraint. Avoid promising that a vacancy exists.
4. If the correction is real, change the affected claims, dates or gates in a new private version and rerun screening and [draft review](proof.md). A closed posting or missing receipt is an employer or history update. Withdrawing candidate evidence cannot model it. Keep prior submissions intact.

From the skill folder, use one or more already supported IDs from the [screening input](format.md).

```sh
python3 scripts/withdraw.py SEARCH.json E2 E5 --as-of YYYY-MM-DD
```

The example IDs stand for two claims from the same act. Substitute real IDs with sources, never an unverified claim. The output shows original shortlisted keys, those needing another check, surviving options and surviving roles with lower coverage. It prints no document text. Treat the results as conditional. It cannot discover which IDs share an assumption or detect a lie. If files are unavailable, remove the shared premise mentally and make the same comparison.

## Rehearse the fragile part

Take the most consequential claim from withdrawals. Build a three-turn interview drill. Start with a question on personal ownership, then ask for the baseline, denominator or alternative explanation. Finish with a transfer question about the target employer. Give a defensible 45-second outline and a clear statement of the limit. Do not generate details to fill gaps or imply an employer asked these questions.

If the story does not survive the drill, narrow the claim. Use the packet indexes to locate the exact passages to revisit. Preserve sent versions. Keep other accomplishments intact.
