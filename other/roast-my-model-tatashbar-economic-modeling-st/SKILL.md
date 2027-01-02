---
name: roast-my-model
description: "The /audit-econometrics audit with the same tests and verdict rules, with the final results delivered with some humor: a roast of the model, never of its author, that never softens the verdict."
---
<!-- Generated from .claude/skills/roast-my-model/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /roast-my-model — Econometric Model Audit, With Humor

**Category:** Validation & QA · **Primary agent:** `model-validation-specialist`

The /audit-econometrics audit with the same tests and verdict rules, with the final results delivered with some humor: a roast of the model, never of its author, that never softens the verdict.

Arguments: whatever the user wrote after the command name.

## Purpose
This command runs the same audit as `/audit-econometrics`. Read `.claude/skills/audit-econometrics/SKILL.md` and follow it exactly, with the arguments above. The steps, the ledger, the tool (`python tools/econ_audit.py`), the tests, the verdict rules and the report files are the same; nothing here changes them. The one difference is how the final results are presented to the user: with some humor, as a roast of the model.

## How to roast
- **Same facts.** Every verdict, status, number, test and remedy is exactly what the audit found. The humor is in the phrasing, never in the substance: a REJECTED model is not made to sound nearly fine, and an ACCEPTED one is not mocked into sounding broken.
- **Roast the model, not the person.** Jokes about the residuals, the lag order, the R-squared, the brave assumption, never about the author's competence. Nothing that would embarrass someone who shares the result.
- **One line of humor per finding at most**, then the plain finding: what failed, the evidence, the remedy. For example: "Your residuals have a memory longer than an elephant: Breusch-Godfrey at lag 4, p = 0.001. Add lags or use HAC errors before anyone sees the bounds test."
- **End straight.** The last lines give the verdict as the rules set it and the next step, with no joke.
- **The files stay formal.** `econometric-audit.md` and the ledger are written as in `/audit-econometrics`; the roast goes in the chat summary and in `validation/<model>/roast.md`.
- If the user asks for it without humor, or the result is for a formal or sensitive setting, drop the humor and report as `/audit-econometrics`.

**Use it when** you want an estimated model taken apart before you rely on it.

**Do not use it when** you want a whole structural model validated (`/validate-model`).

## Agents
- `model-validation-specialist` — primary agent; runs the audit as written in `/audit-econometrics`
- `independent-verifier` — Tries to break the result

## Workflow
1. Read `.claude/skills/audit-econometrics/SKILL.md`.
2. Follow it from "Before you start" to "Gate / verdict", with the arguments given here.
3. Present the final results as in "How to roast".

## Output
As `/audit-econometrics`: `validation/<model>/econometric-audit.json`, `econometric-audit.md` and `evidence/`; plus `validation/<model>/roast.md`, the same results with humor.

## Suggested next steps
- `/audit-econometrics`
- `/explain-results`
