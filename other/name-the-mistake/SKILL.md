---
name: name-the-mistake
description: "Principle: a test names the mistake that it would catch, and is the smallest scene that would show it. Use when /shape drafts rules and criteria, or /bug drafts the criteria of a bug. Use when the builder or the verifier writes or runs a test or a probe."
---

# name-the-mistake

## When

`/shape` drafting the rules of a domain model and the criteria of an issue. `/bug` drafting the criteria of a bug. The builder writing a test or running a probe. The verifier judging a PR.

## Rule

A chosen scene is a test or a run whose inputs an agent picked to show one mistake.

- **Name the mistake.** Each test, and each probe that runs the product, names the mistake that it would catch. It is the smallest scene that would show that mistake.
- **Prove the scene.** The scene shows that it holds what it claims, before it checks the rule. In a test, an assertion shows it, and a test of a criterion claims what the criterion names. For example, a test of an order with two discounts first asserts that the order has two discounts.
- **Stop.** Testing stops when each mistake that you can name has a scene.
- **Draw no inputs on your own.** Drawn inputs are inputs that a generator picks, such as random values or random sessions of the product. A builder writes a test of drawn inputs only when a criterion asks for them. A verifier runs such a test, and draws no other inputs. No reason of your own allows more.
- **How a criterion asks.** A criterion asks for drawn inputs with a line `Drawn:`. A property criterion with a seed and no such line has the older form. It asks for the fewest inputs, drawn with that seed, that reach each edge that it names.

The fixture of a budget criterion and the corpus of a differential criterion are as the criterion gives them.

## Why

The number of cases shows nothing about how well an agent understands a rule. A large run can miss the one state that matters. A scene that isn't what it claims to be proves nothing, however many times it runs. An agent that names the mistake first picks the state that would show it. An agent that could allow its own run of drawn inputs would always find a reason.

## Who uses it

`/shape`, `/bug`, the builder (`work-issue`) and the verifier (`verify-pr`).

## How to cite it

Cite it by its name, `name-the-mistake`, as the section "Principles" of `work-issue` says.
