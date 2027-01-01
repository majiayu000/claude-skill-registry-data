---
name: names-say-the-job
description: "Principle: a name tells the reader the job of the thing, and tells it apart from each neighbour. Use when /shape names the parts of a design, when the builder names something in code, and when the design review reads the source."
---

# names-say-the-job

## When

`/shape` naming the parts of a design. The builder naming a file, a class or another thing in code. The design review reading the source.

## Rule

A name tells the reader the job of the thing, and tells it apart from each neighbour.

- Compare the names of a folder with each other. A reader who sees only those names picks the right one for a job.
- Use the terms of the specs and of `## Terms` of the docs index. A concept that they name keeps that name in the code.

## Why

A reader chooses what to open by its name. A name that says no job, or that fits a neighbour as well, makes the reader open both and read them. One term for one concept lets a reader go from a line of a spec to the code that does it.

## Who uses it

`/shape`, the builder (`work-issue`) and the design review.

## How to cite it

Cite it by its name, `names-say-the-job`, as the section "Principles" of `work-issue` says.
