---
name: attack-the-premise
description: "Principle: when fixes keep failing, write the one premise that every failed fix assumed, and test it with an observation before the next fix. Use when a finding from an earlier round comes back, or a fix for a finding didn't resolve it."
---

# attack-the-premise

## When

A finding from an earlier round comes back, or a fix for a finding didn't resolve it.

## Rule

1. Write down the one premise that every failed fix assumed.
2. Find an observation whose result would be different if the premise were false. Make it before the next fix, and before an escalation.
3. If the result shows the cause of the finding, fix that cause. If it doesn't, go to the decision point, step 7 of `work-issue`, with the premise and the result.

## Why

Fixes that fail for the same reason share a wrong belief about the cause. A next fix built on the same belief fails too. One observation that tests the belief costs less than another round, and its result goes with the builder to the decision point, and to the owner if the builder escalates.

## Who uses it

The builder (`work-issue`).

## How to cite it

Cite it by its name, `attack-the-premise`, as the section "Principles" of `work-issue` says.
