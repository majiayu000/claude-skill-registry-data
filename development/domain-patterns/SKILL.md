---
name: domain-patterns
description: "Principle: give a concept of the domain the shape of a pattern only when the pattern's trigger holds. Use when /shape designs the structure of a change, when the builder implements code, and when the design review reads the source."
---

# domain-patterns

## When

`/shape` designing the structure of a change. The builder implementing code. The design review reading the source.

## Rule

A pattern is a shape that a concept of the domain takes in the code. It applies only when its trigger holds. Code with no trigger, such as a small script, needs no pattern.

The principle skill `solid-design` decides whether a class gets an interface.

### Value object

- **Trigger:** a value has rules of its own, such as a range, a unit or a format.
- **Gives:** one type for the value, which checks the rules when the value is made and never changes it. So each value of the type is valid.
- **Prevents:** each caller checks the rules, one caller misses one, and an invalid value gets in.
- **Not when:** the value has no rule of its own, such as free text that the code only stores and shows.

### Entity

- **Trigger:** a thing stays the same thing while its data changes.
- **Gives:** an identity of its own, by which the code follows one thing through its changes.
- **Prevents:** the code takes two things with the same data for one, or loses a thing when its data changes.
- **Not when:** two things with the same data can take each other's place.

### Aggregate

- **Trigger:** several things must satisfy one rule at the same moment.
- **Gives:** a keeper of the rule, which is the aggregate. Each change goes through it.
- **Prevents:** a caller changes one of the things by itself, and the rule breaks.
- **Not when:** each thing satisfies its rules by itself, or the rule can hold a moment later.

### Repository

- **Trigger:** code of the domain needs stored things, and a test needs that code without the storage.
- **Gives:** one place that gets and keeps the things, in the words of the domain. A test puts a stand-in there.
- **Prevents:** the code of the domain depends on the storage, so no test runs it without the storage.
- **Not when:** no code of the domain uses the stored things, or each test of that code runs it with the storage.

### Factory

- **Trigger:** to make a valid thing takes several steps or choices.
- **Gives:** one place that takes the steps, makes the choices and returns a valid thing.
- **Prevents:** each caller makes the thing itself, one caller misses a step, and an invalid thing gets in.
- **Not when:** one step with no choice makes a valid thing.

### Domain service

- **Trigger:** a rule involves several things and belongs to none of them.
- **Gives:** one place for the rule, named for what the rule does.
- **Prevents:** the rule sits in a thing that it doesn't belong to, or each caller holds a copy of it.
- **Not when:** the rule belongs to one of the things.

### Domain event

- **Trigger:** one change must cause a change elsewhere, and the code of the first must not know the second.
- **Gives:** the code of the first change says what happened, and other code acts on that.
- **Prevents:** the code of the first change depends on the second, so each new effect changes it.
- **Not when:** the code of the first change can know the second, or both changes must hold at the same moment.

## Why

A concept with a fitting shape has one place for its rules, so a later session changes that place alone, and a test reaches it. A pattern with no trigger adds a place to read, and protects nothing. Code with many of them is harder to follow than before.

## Who uses it

`/shape`, the builder (`work-issue`) and the design review.

## How to cite it

Cite it by its name, `domain-patterns`, as the section "Principles" of `work-issue` says.
