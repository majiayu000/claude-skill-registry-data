---
name: port-pyomo-to-cvxpy
description: 'Translate distopf.pyomo_models code (sets, params, vars, rule-based constraints, objectives, device providers) into the 1:1 scalar CVXPY mirror distopf.cvxpy_models. Use when: porting a Pyomo constraint, variable, parameter, provider or objective to cvxpy_models; a tests/cvxpy_models parity test fails; you need the Pyomo-to-CVXPY translation table. Part of the model-parity workflow.'
---

This skill lives in `.github/skills/port-pyomo-to-cvxpy/SKILL.md` so that
every tool shares one copy. Read that file now and follow it. For a whole
port, prefer delegating to the `scalar-port` subagent.
