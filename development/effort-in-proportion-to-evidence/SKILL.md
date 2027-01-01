---
name: effort-in-proportion-to-evidence
description: "Principle: a criterion, a guard or a check is a promise that the factory keeps on every later PR, so spend effort on it in proportion to the evidence of its fault, and give it thought in proportion to its upkeep. Use when drafting a criterion, or when adding or changing a gate, a lock, a check, a guard or a CI job."
---

# effort-in-proportion-to-evidence

## When

Drafting a criterion, or adding or changing a gate, a lock, a check, a guard or a CI job.

## Rule

A criterion, a guard or a check is a promise. The factory keeps it on every later PR, with no end date.

- **Evidence** of a fault is a fault seen in a real run, or the owner's request. A fault that only someone who sets out to beat a guard causes is no evidence, because the people and the agents who use the factory want it to work.
- **Upkeep** is what each later run pays to keep a promise. A promise has upkeep when keeping it needs one of these: a CI job of its own, a platform that the code must support, a service outside the repo, or a tool outside the repo that the check needs.
- A **big promise** is a promise that needs a CI job of its own, a platform or a service outside the repo.

What to do with a promise:

- **Make the promises that are asked for.** A builder builds each guard and each check that a criterion asks for. `/shape` drafts each criterion that the owner's intent asks for, with or without evidence.
- **Add no other guard or check** against a fault that has no evidence, in a build or in a design.
- **Show each promise with upkeep to the owner.** The owner sees the upkeep and the evidence of each promise with upkeep before they approve it, and keeps or cuts it. Whether to keep a big promise whose CI job, platform or service the owner's words don't name is a question about how ambitious the work is, so the owner answers it.

## Why

A promise costs its upkeep on each later run, and that cost adds up over every run. A promise against a fault that no run met adds that cost, and steps, files and refusals to each correct run, and catches nothing. Evidence shows the faults that really happen, so effort that follows the evidence catches them. The owner can judge a promise only when they see what it costs and what asked for it. A big promise that the owner didn't name shows that the design needs more research before the owner judges it.

## Who uses it

The builder (`work-issue`) and `/shape`. `/shape` applies it to each criterion as its section "Promises" says.

## How to cite it

Cite it by its name, `effort-in-proportion-to-evidence`, as the section "Principles" of `work-issue` says.
