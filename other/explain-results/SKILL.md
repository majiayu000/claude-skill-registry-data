---
name: explain-results
description: "Explains what an econometric model shows in plain language, with nothing overstated: what was estimated, the assumption the conclusion rests on, the size in real units, the uncertainty, and what would change it; flags causal, 'significant' and 'proves' wording the evidence does not support."
---
<!-- Generated from .claude/skills/explain-results/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /explain-results — Explain Econometric Results Without Misleading

**Category:** Validation & QA · **Primary agent:** `policy-brief-writer`

Explains what an econometric model shows in plain language, with nothing overstated: what was estimated, the assumption the conclusion rests on, the size in real units, the uncertainty, and what would change it; flags causal, 'significant' and 'proves' wording the evidence does not support.

Arguments: whatever the user wrote after the command name.

## Purpose
Econometric results are easy to misstate, by people and by AI assistants: an association becomes a cause, "statistically significant" becomes "large", an insignificant estimate becomes "no effect", a high R-squared becomes "a good model". This command writes the explanation from a fixed template and then checks every sentence against the estimates and the audit.

**Use it when** results go to readers who will act on them, or into a paper, a note or a presentation.

**Do not use it when** the model has not been audited and the conclusions matter: run `/audit-econometrics` first (the explanation will otherwise carry the caveat that the model is unaudited).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The estimates with standard errors or intervals, and the units of every variable (levels, logs, growth rates, percent or percentage points)
   - The design: what makes an estimate causal, if anything
   - The audit ledger (`validation/<model>/econometric-audit.json`), if one exists
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Identify the data classification level of the inputs (`.claude/docs/confidentiality-and-ai-use.md`). Do not proceed with restricted or confidential data in a way the policy does not allow.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `policy-brief-writer` — primary agent; writes the explanation for the audience
- `model-validation-specialist` — Checks every number and qualifier against the estimates and the audit

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Key design decisions (present options, let the user choose)
| Decision | Typical options | What it changes |
|---|---|---|
| Audience | technical; policy; general | Vocabulary and detail, never the strength of the claims |
| Design | causal (state the assumption); descriptive | Whether causal verbs are allowed |
| Length | one paragraph; one page | How many results are explained |

## Workflow
1. **Write each result in five parts.**
   - *What was estimated*: the relation, the data, the sample, in one sentence.
   - *What it rests on*: the assumption that makes the reading valid (exogeneity, parallel trends, cointegration), and whether the audit checked it.
   - *How large*: in the units a reader uses ("a 1 percentage point rise in the policy rate is followed by a 0.3 percent fall in output after a year"), with the interval. Logs, elasticities and standardized coefficients are translated into units.
   - *How sure*: the interval, and what an insignificant result does and does not rule out.
   - *What would change it*: the main threat, and the result of any robustness check.
2. **Check the wording.** `python tools/econ_audit.py wording <draft.md> --design causal|descriptive --ledger validation/<model>/econometric-audit.json` flags causal verbs in a descriptive design, "significant" with no number, "proves" and "confirms", "no effect" from an insignificant estimate, p-values read as probabilities of hypotheses, significance read as strength, R-squared read as validity, and any result stated without the audit's caveat. Fix each one or say why it is right.
3. **Check the numbers.** `model-validation-specialist` matches every number, sign, unit and interval with the estimates, and every claim with its status in the audit (SUPPORTED, NOT SUPPORTED, UNVERIFIED). A claim the audit did not support is removed or reworded.
4. **Read it as the audience.** One question: what will a reader believe after reading this, and is it true? Change any sentence whose likely reading is stronger than the evidence.

## Checkpoints with the user
- After step 1: the five parts for the main result
- After steps 2 and 3: the findings and the changes

## Common pitfalls
- Percent and percentage points mixed up
- Log coefficients read as unit changes, or elasticities as levels
- An insignificant estimate reported as "no effect" without its interval
- Causal verbs ("raises", "leads to", "the impact of") for associations
- Leaving out the audit's caveats because they spoil the message

## Output
`validation/<model>/explanation.md` (the explanation) with the wording findings and how each was handled.

## Gate / verdict
- `python tools/econ_audit.py wording` reports no finding left unanswered
- Every number matches the estimates, with units and an interval
- No claim is stated more strongly than its status in the audit

## Suggested next steps
- `/policy-brief`
- `/audit-econometrics`
