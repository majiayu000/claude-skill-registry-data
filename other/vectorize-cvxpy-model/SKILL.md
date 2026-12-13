---
name: vectorize-cvxpy-model
description: 'Translate scalar distopf.cvxpy_models code (VarDict, ParamDict, rule-based add_constraint) into the vectorized distopf.cvxpy_models_performance package (cp.Variable arrays, NumPy parameters, sparse matrices, ConstraintRecord rows). Use when: porting a constraint, variable, parameter, provider, objective or extension to cvxpy_models_performance; a tests/cvxpy_models_performance parity test fails; you need the scalar-to-vectorized translation table. Part of the model-parity workflow.'
---

This skill lives in `.github/skills/vectorize-cvxpy-model/SKILL.md` so that
every tool shares one copy. Read that file now and follow it. For a whole
port, prefer delegating to the `vectorize-port` subagent.
