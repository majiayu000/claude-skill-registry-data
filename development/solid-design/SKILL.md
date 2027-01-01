---
name: solid-design
description: "Principle: each class has one job, and a new case changes no other case. A class with no second user and no stand-in gets no interface. Use when /shape designs the structure of a change, when the builder implements code, and when the design review reads the source."
---

# solid-design

## When

`/shape` designing the structure of a change. The builder implementing code. The design review reading the source.

## Rule

Divide code into classes by these rules, in any language:

1. Each class has one job.
2. A new case needs no change to the other cases.
3. A stand-in works wherever code asks for its interface.
4. An interface holds only what its users need.
5. Where an interface exists, code depends on it, and not on the class behind it.

A stand-in is another class that takes the place of the real one behind its interface, such as a fake in a test.

When not to divide:

- A part that has no job of its own stays where it is.
- An interface needs a second user or a stand-in. A class with neither gets no interface.

## Why

A class with one job can be read and changed without the rest of the code. When a new case changes no other case, it can't break one. When code depends on a small interface, the class behind it can change or be replaced, and a test can put a stand-in there. A class or an interface that nothing needs adds a place to read, and no freedom to change. Code with many of them is harder to follow than before.

## Who uses it

`/shape`, the builder (`work-issue`) and the design review.

## How to cite it

Cite it by its name, `solid-design`, as the section "Principles" of `work-issue` says.
