---
name: re0-memo
description: "Turn a finished, failed, or disappointing work cycle into portable lessons, anti-patterns, quality gates, and next-cycle vocabulary, and measure how far the work stands from its objective. Use after a build, QA pass, demo, user complaint or correction, a request the person had to repeat, a user asking why something was not done, a lesson whose own fix caused a new failure, or an abandoned attempt, and always before a restart from v0, when the useful output is what the next pass must learn rather than the code itself."
---
Pull a work cycle's durable lessons into the docs the next pass starts from.

## Goal
Extract durable lessons without defending the artifact, recording what worked, what misled the build, and which gate the next pass must clear (neither a changelog nor a therapy note). Trigger immediately on finished/failed/disappointing runs, QA/demos, user corrections/repeated requests, missing defaults, abandoned attempts, and always before a v0 restart. Climb each lesson to the widest valid class, search siblings, and falsify prescriptions before landing. Calls `detool`, `crossthink`, `elon`, `scopechk` (recording a fallback or an absent skill as `manual: <skill>`), plus inline `macrothink` boundary-shift and `hate` load-bearing-assumption checks, and [the failure taxonomies reference](references/failure-taxonomies.md).

## Workflow
1. Read the objective, artifact, QA evidence, complaints, and planning notes.
2. Measure standing against the objective from real outcome records (counts, money, user receipts), never plans/commits; place on a capability ladder if applicable (intended vs measured level; mark hand-comparison unmeasured unless recorded).
3. Separate earned reuse (contracts, schemas, tests, services, vocabulary, examples) from mere motion (UI, panels, scaffolds, abstractions).
4. Cluster complaints by shared root gap before writing.
5. Climb each cluster's generalization ladder, recording per rung its statement and any local counterexample: case -> tool/surface siblings -> detooled mechanism (`detool` or manual) -> role-generalized actor -> field failure class. Pick the highest counterexample-free rung and record the counterexample one rung up as boundary (or `none observed`; stop before unfalsifiable abstraction).
6. Search siblings via larger-scale boundary re-read: list every repo path, rule doc, actor, or surface the class can strike (failed, near-failing, covered, or partially worded owning rule).
7. If >=3 lessons, a recurring class, or a field-rung lesson, run [the failure taxonomies reference](references/failure-taxonomies.md) to align against a saved field taxonomy (mark source-only classes as field candidates); else record skip reason.
8. Name every failure as a concrete anti-pattern, never a mood.
9. Where an owning rule/gate exists from step 6, fix its missing trigger, check, step, or scope instead of adding a duplicate rule; turn repeated/high-impact failures into hard quality gates.
10. If all drafted prescriptions for a class share one route, run `crossthink` (or map >=2 distant-domain mechanisms manually) and record alternatives + where each breaks; else record skip reason.
11. Break prescriptions before landing: run `elon` on drafted prescriptions (drop those buying nothing; keep `elon` table; existing-rule removals stay proposals), then state each survivor's core assumption and cheapest breaking experiment. Run cheap/reversible experiments (including step-6 siblings and a non-firing case); redraft broken or self-class prescriptions, and mark unrun experiments unverified in memo + first check in `plan`.
12. Translate vague user direction into concrete architecture vocabulary.
13. Write/update local non-shipped `re0-memo` (standing, per-lesson ladder/evidence/siblings/prescription/falsification/owner, field check) and `plan` (contracts, gates, vocabulary).
14. Pick each lesson's owner by who must read it, validate against its written scope with `scopechk` (this run's trigger authorizes landing except person's standing rules, which stay proposals), and rewrite the passage cleanly in place while leaving `re0-memo` as the evidence pointer. Confirm a cold-start agent can avoid the failure and its siblings from those docs alone.

## Rules & Verification
- Never defend the artifact, write a changelog, or transcribe a single complaint as a rule without generalizing its class. Keep tool/product/person names out of lesson sentences (evidence only). Never land a prescription without its assumption, experiment, and result (or unverified mark). Archive failed paths instead of deleting. Prefer hard gates over advice; cite local evidence; keep provenance out of shipped artifacts.
- Confirm: (1) every lesson cites cycle evidence; (2) standing is measured from records; (3) anti-patterns name concrete failures and gates; (4) ladders, highest clean rungs, and detooled sentences hold; (5) siblings listed and existing partial rules widened; (6) `elon` rows + assumption/experiment/result present with no self-class prescription; (7) `crossthink` + field check ran or carry skip reasons with saved sources; (8) owners match reader/scope cleanly; (9) a cold-start agent knows what to keep, discard, and test first. Report lessons/rungs, added gates, dropped/broken prescriptions, and owners.
