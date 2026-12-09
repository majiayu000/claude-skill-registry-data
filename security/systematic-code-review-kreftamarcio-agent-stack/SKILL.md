---
name: systematic-code-review
description: Multi-pass code review methodology inspecting logic correctness, security boundaries, and performance regression.
---

# Systematic Code Review

## Objective
Structure code review into 3 distinct sequential passes to prevent cognitive fatigue and catch silent regressions.

## Passes
1. **Pass 1: Architecture & Logic Integrity**:
   - Does this change solve the intended problem?
   - Are there unintended side effects on global state?
2. **Pass 2: Security & Boundary Analysis**:
   - Are input variables sanitized?
   - Is authentication/authorization strictly maintained?
3. **Pass 3: Performance & Idiomatic Style**:
   - Does this introduce quadratic loops ($O(N^2)$)?
   - Are names semantically descriptive?
