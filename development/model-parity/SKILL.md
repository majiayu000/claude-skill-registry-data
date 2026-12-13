---
name: model-parity
description: 'Keep distopf.pyomo_models, distopf.cvxpy_models (scalar CVXPY) and distopf.cvxpy_models_performance (vectorized CVXPY) in parity. Use when: adding or changing a constraint, variable, parameter, device provider, build option, objective, extension, validation rule or result table in any of the three model packages; porting a Pyomo fix to CVXPY; a parity test in tests/cvxpy_models or tests/cvxpy_models_performance fails; reviewing a change that touched only one of the three packages.'
---

This skill lives in `.github/skills/model-parity/SKILL.md` so that every tool
shares one copy. Read that file now and follow it.

Delegation in Claude Code: after the Pyomo change is made, hand the scalar
port to the `scalar-port` subagent, then the vectorized port to the
`vectorize-port` subagent (in that order, not in parallel). Give each one the
Pyomo diff or a precise description of the change. Review their diffs and
test output yourself before reporting done; numeric mismatches they could not
resolve are yours to debug.
