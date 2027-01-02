---
name: audit-econometrics
description: "Audits any estimated econometric model against everything its estimator needs, runs every test, reruns it over every reasonable specification and on simulated data with a known answer, has it rebuilt blind, and gives a verdict by rule. /roast-my-model runs the same audit and gives the results with humor."
---
<!-- Generated from .claude/skills/audit-econometrics/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /audit-econometrics — Econometric Model Audit (also /roast-my-model)

**Category:** Validation & QA · **Primary agent:** `model-validation-specialist`

Audits any estimated econometric model against everything its estimator needs, runs every test, reruns it over every reasonable specification and on simulated data with a known answer, has it rebuilt blind, and gives a verdict by rule. /roast-my-model runs the same audit and gives the results with humor.

Arguments: whatever the user wrote after the command name.

## Purpose
An AI assistant, like a hurried analyst, tends to paper over cracks: it writes "the residuals look fine" without testing them, or adopts an ARDL whose residuals are autocorrelated. This audit does the opposite, for any estimated model. It lists every condition the estimator needs, checks each one with an actual test whose output is saved, reruns the estimation over every reasonable specification and on simulated data with a known answer, has the model rebuilt blind by another agent, and then decides by fixed rules what the model may claim. Checklists are ready for OLS, ARDL, VAR, VECM, IV, panel fixed effects, difference-in-differences, local projections and logit or probit; for any other estimator (GARCH, quantile regression, a structural or machine-learning model) start with `other` and add its conditions from its literature, and the common conditions still apply. A condition nobody tested counts as not checked, never as passed.

**Use it when** a model is about to be adopted, reported or published; when results look too good; or when you inherit someone else's estimates.

**Do not use it when** the model is a structural model to validate as a whole (`/validate-model`), or the question is whether conclusions survive other specifications (`/robustness-check`, which can follow this audit).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The estimated model: code, data, and the output (coefficients, standard errors)
   - The residuals, or the means to recompute them
   - The write-up or the claims the model is meant to support
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Identify the data classification level of the inputs (`.claude/docs/confidentiality-and-ai-use.md`). Do not proceed with restricted or confidential data in a way the policy does not allow.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `model-validation-specialist` — primary agent; runs the audit and keeps the ledger
- `independent-verifier` — Tries to break the result: reruns the tests in separate code, looks for what the audit missed
- `var-vecm-specialist` — Conditions for ARDL, VAR and VECM models (integration, cointegration, lags, identification)
- `panel-causal-inference-specialist` — Conditions for panel, IV and difference-in-differences designs
- `local-projections-specialist` — Conditions for local projections
- `macroeconometric-model-specialist` — Single-equation and system macro models

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Key design decisions (present options, let the user choose)
| Decision | Typical options | What it changes |
|---|---|---|
| Estimator checklist | the one named, or the closest in `docs/audit/estimators.json` (`python tools/econ_audit.py list`) | Which conditions are required |
| Lags for residual tests | 1, 2, 4 (quarterly); 1, 6, 12 (monthly); more with long lags in the model | What autocorrelation can be detected |
| Who tries to break it | `independent-verifier` only; plus a partner model from another provider (`/model-team`) | Independence of the check |

## Workflow
1. **Name the estimator and write down the claims.** What was estimated, and what the model is said to show: a long-run relation, an elasticity, a causal effect, a forecast. Start the ledger: `python tools/econ_audit.py start <estimator|other> --model <name> --inputs <data.csv,model.py>` writes `validation/<name>/econometric-audit.json`, every condition set to NOT CHECKED, with a fingerprint of the data and code: if either changes later, every PASS goes back to NOT CHECKED until the tests are rerun. Add each claim with the conditions it relies on (`"claims": [{"text": "...", "relies_on": ["ardl.serial", "ardl.case"]}]`).
2. **Reproduce.** Rerun the code from the raw data and compare the main numbers (condition `reproduce`). If they do not come out again, stop: nothing else can be audited.
3. **Do what a review from memory cannot do (every model).** These three checks apply to every estimator, not only time series. Make the estimation script take its choices as arguments and print one JSON line with the main result (`{"estimate": ..., "se": ..., "clean": true}`), then:
   - **Every reasonable specification** (condition `spec-robust`): list the choices a careful researcher could make (controls, lags, fixed effects, clustering, sample, trend, functional form) in a JSON file and run `python tools/econ_audit.py multiverse --choices choices.json --cmd "python model.py --controls {controls} --lags {lags}" --out validation/<name>/evidence/multiverse.md`. It reports in how many specifications the result keeps its sign and significance, and exits with an error when the result depends on the specification: then the claim must say so.
   - **Size and power in this sample** (condition `size-power`): give the script a simulation mode that generates data from the fitted model with a chosen true effect, and run `python tools/econ_audit.py calibrate --cmd "python model.py --simulate {seed} --effect {effect}" --effects 0,<estimate> --out validation/<name>/evidence/calibration.md`. With effect 0 the rejection rate is the real false-positive rate of the test (it should be near 5%); with the estimated effect it is the power. A test that over-rejects cannot support a "significant" claim, and one with low power cannot support "no effect".
   - **Computed critical values** (condition `computed`): every critical value and p-value comes from the software or from simulation for this sample, never from memory or a table for another sample size.
   - **Ready-made for ARDL models:** `python tools/econ_audit.py bounds --data <csv> --y <y> --x <x1,x2> [--log] --p <p> --q <q> --case <3|5>` simulates the bounds-test critical values and p-values for this sample; `grid` runs every ARDL(p, q) with and without a trend; `power` simulates the power of the bounds test from the estimated model.
4. **Check each condition with a test.** Run it, save the output in `validation/<name>/evidence/`, and record the test, the result in one line, and the output file in the ledger. For residual autocorrelation, heteroskedasticity of the ARCH kind and normality, save the residuals and run `python tools/econ_audit.py diagnose <residuals.csv> --regressors <x1,x2> --lags 1,2,4 --out validation/<name>/evidence/residuals.md`; it runs Ljung-Box, Breusch-Godfrey, Durbin-Watson, ARCH LM and Jarque-Bera and exits with an error when autocorrelation is found. A condition that cannot be tested (exclusion restrictions, parallel trends before treatment) is argued from the design, and the argument is the evidence.
5. **Rebuild it blind, then try to break it.** First, `independent-verifier` gets only the data, the question and the checklist, not the author's code, specification or results, builds its own specification and states its conclusions (condition `blind-rebuild`); every disagreement with the reported model is listed and explained. Then it gets the ledger and the data, not the conclusions, and looks for what would overturn the result: autocorrelation at lags not tested, a break at a known event, an I(2) variable, a lag order chosen to get significance, the wrong bounds-test case, too few observations for the parameters. Each finding goes into the ledger.
6. **Verdict by rule.** `python tools/econ_audit.py report validation/<name>/econometric-audit.json` writes `econometric-audit.md`. Any required condition that fails gives REJECTED; any required condition not checked gives NOT ACCEPTED; an advisory failure gives ACCEPTED WITH CAVEATS. Each claim is SUPPORTED, NOT SUPPORTED or UNVERIFIED. Do not soften the verdict in prose.
7. **What to do next.** For each failure, the standard remedy (more lags, robust or HAC errors, a break dummy, a different estimator, a different design) and what it would change. Do not apply remedies without the user's approval; rerun the audit after any change.

## Checkpoints with the user
- After step 1: the estimator, the claims, and the conditions each claim relies on
- After step 3: any FAIL, before trying to break it further
- After step 5: the verdict and the remedies

## Common pitfalls
- Saying a condition holds because the model "looks fine" or because the software ran without errors
- Testing autocorrelation at one lag only, or with Durbin-Watson when the model has a lagged dependent variable (use Breusch-Godfrey)
- Reading a bounds test against the critical values of the wrong case
- Treating a significant error-correction term as proof of a long-run relation when a variable is I(2) or the residuals are autocorrelated
- Fixing failures by searching specifications until the tests pass, and reporting only the last one
- Quoting bounds-test critical values from memory, or from the asymptotic table for a small sample
- Reading "no effect" or "no long-run relation" from a test that had little power to find one
- Reporting one specification when the multiverse shows the conclusion changes with a reasonable choice

## Output
`validation/<model>/econometric-audit.json` (the ledger), `validation/<model>/econometric-audit.md` (the report) and `validation/<model>/evidence/` (test outputs).

## Gate / verdict
- Every required condition is PASS or NOT APPLICABLE, each with evidence or a reason (`python tools/econ_audit.py report` exits without problems)
- Every claim in the write-up is SUPPORTED, or reworded to say what is not established
- `independent-verifier` has tried to break the result and its findings are in the ledger

## Suggested next steps
- `/explain-results`
- `/robustness-check`
- `/validate-model`
