---
name: model-the-domain
description: "Principle: give each concept of the domain one place in the code, and model the concept that a chain of special cases stands for. Use when /shape designs the structure of a change, when implementing the code that an issue's criteria require, when the verifier searches a PR for a second copy of logic, and when the design review reads the source."
---

# model-the-domain

## When

`/shape` designing the structure of a change. Implementing the code that the criteria require. The verifier searching a PR for a second copy of logic. The design review reading the source.

## Rule

Give each concept of the domain one place in the code. If a new case adds a branch to a chain of special cases, model the concept that the chain stands for. For a criterion that gives examples of a class, step 4 of `work-issue` says what to build.

The principle skill `solid-design` holds the rules for how to divide code into classes. The principle skill `domain-patterns` says which shape a concept takes in the code.

## Why

When a concept has copies in many places, a change to it must find each copy, and a later session that misses one leaves a fault. A chain of special cases covers only the cases that someone wrote down. One model of the concept covers the cases that nobody wrote down.

## Who uses it

`/shape`, the builder (`work-issue`), the verifier (`verify-pr`), which uses it to find a second copy, and the design review.

## How to cite it

Cite it by its name, `model-the-domain`, as the section "Principles" of `work-issue` says.
