---
name: test-behavior-not-implementation
description: "Principle: a test checks what the product does, not how it does it. Use when writing a locked acceptance test or an amendment to one, and when the verifier judges whether a test is weak."
---

# test-behavior-not-implementation

## When

Writing a locked acceptance test, or an amendment to one. Judging whether such a test is weak.

## Rule

Imagine two edits to the product. The first edit breaks the behaviour that the criterion names: the test must fail. The second edit changes only the internals and keeps the behaviour: the test must pass. Write the test so that both hold.

## Why

A lock makes a test permanent for the issue. A test that is pinned to the internals fails on a correct change, and then the owner has to change it by hand. A test that passes when the behaviour breaks proves nothing.

## Who uses it

The builder (`work-issue`), `/shape` and the verifier (`verify-pr`). The verifier uses it only to find a weak test. Step 4 of [`verify-pr`](../verify-pr/SKILL.md#workflow) says what the verifier does with one.

## How to cite it

Cite it by its name, `test-behavior-not-implementation`, as the section "Principles" of `work-issue` says.
