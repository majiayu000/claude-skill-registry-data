---
name: harness-fix
description: Route a recurring harness failure to a durable fix on the right surface. Use when the same obstacle hits a second time — a command that keeps failing, a permission denied again, an instruction that misled twice, a hook that misfires — or on the first time when the cause is structural, such as an edit to a generated file or a touched protected path.
---

# Harness fix

Turn an obstacle that recurred into a durable fix, placed on the **narrowest** surface that covers it.

The failure this guards against is the **ratchet**: every fix lands in the always-on instruction file because that is the surface already in view, until the file taxes every future turn with rules that bear on almost none of them. Narrowness is chosen first, and the always-on file is reached only by elimination.

## 1. Confirm it is the same obstacle

**Recurrence is the evidence** that a durable fix is warranted, so check that you have it. Two failures that look alike are not always the same obstacle: the same error text can come from different causes, and a second failure in the same area may be a fresh one the first fix introduced.

Recurrence counts only when you can point to the earlier occurrence: a failure earlier in this session, or a record from a past one — a memory entry, a `.scratch/` note, the developer saying it happened before. A failure you merely suspect has happened before is a first occurrence.

Name what recurred — the same command, the same permission, the same instruction misread the same way. When the two occurrences trace to different causes, you have two first occurrences: fix this one, and there is nothing durable to write yet.

A single occurrence is enough when the cause is **structural** — an edit to a generated file, a touched protected path, a hook that fires on every run. Those recur by construction, so the evidence is already in.

## 2. Diagnose the cause

Find what actually produced the failure, from the error and the config behind it. A fix aimed at the symptom recurs wearing a new symptom.

State the cause in one line before choosing a surface. If the cause is still a guess, keep diagnosing — a durable fix built on a guess is worse than none, because it looks solved.

## 3. Choose the surface

**Inspect the repo for the surfaces it actually has**, now. Layouts differ: some repos carry path-scoped rules, context or domain files, hooks, skills; some carry only an instruction file. Look before placing.

Then apply, in order:

1. **Narrowest that fully covers the case.** A failure confined to one directory, one language, or one task type belongs to that scope, not to every future turn. Widen only when a narrower surface would leave part of the case uncovered.
2. **Structural over stated.** A fix that makes the mistake impossible beats one that asks for it to be avoided — a config value, a hook, a lint rule, a script that encodes the step. Prefer the surface that enforces; fall back to the surface that instructs.
3. **Procedure belongs in a skill.** Multi-step workflows load on demand. A skill costs nothing on the turns it does not fire.
4. **Always-on last.** The repo-wide instruction file earns a line only when the rule bears on essentially every task *and* no narrower surface covers it. Reaching it means the first three found no home.

When no existing surface fits, propose a new one — and say which of the four rules drove it, so the developer can judge the placement rather than just the rule.

## 4. Confirm before applying

Propose the smallest change that prevents recurrence, using the harness's structured question tool: the cause, the surface, the exact edit, and what it costs. The developer approves, amends, or declines.

Keep the fix proportional to the obstacle. A one-line config change needs a light touch; a new always-on rule or a new hook is a standing constraint on every future run and gets a real decision.

## 5. Apply and re-verify

Make the approved change, then **re-run the operation that failed**. An unverified fix is a guess wearing a checkmark.

If it still fails, the diagnosis was wrong, not the surface — return to step 2 once, rather than escalating to a broader surface. Breadth does not repair a wrong cause.

If the second fix also fails, stop. Report both causes you tried, the evidence against each, and the changes now in place, and ask the developer whether to keep or revert them. Two wrong diagnoses mean the cause is outside what you can see.

Close with one line: the cause, the surface, and the verification that passed.
