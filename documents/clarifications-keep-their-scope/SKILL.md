---
name: clarifications-keep-their-scope
description: "Principle: the owner's words that correct or explain the design change only what they correct, and become a rule, a criterion or a number only when the owner agrees. Use when the owner answers at a gate, in a playback or in a factory-decision:, and when the owner's words could be a clarification or a request for a rule."
---

# clarifications-keep-their-scope

## When

The owner's words correct or explain the design, a criterion or a finding: an answer at a gate, a reply to a playback, or a `factory-decision:`.

## Rule

The owner's words change what they correct, and nothing more:

- **A clarification** explains a term, a decision or a finding. Change the text that it explains, so that the text says what the owner's words say. Add no rule, criterion, number or check that the owner's words don't state.
- **A `factory-decision:` on an issue** settles that issue and its PR. Apply it there. Add no line to a skill, a doc or a check that states it as a rule for other issues or other PRs.
- **A request for a rule** names a rule, a criterion or a number that every later change must keep. Only that kind of request makes a rule.

`/shape` answers each reply of the owner with a list of each statement in that reply, with the change that it made to the design for the statement, or the line of the design that already says what the statement says. It asks the owner whether each statement is a clarification or a request for a rule. Write a rule, a criterion or a number from a statement only when the owner answers that it is a request for a rule.

## Why

A rule is a promise that every later run keeps. A clarification that becomes a rule makes a promise that the owner didn't ask for, and the owner then has to find it and remove it. One correction is not a pattern, so it changes only the text that it corrects.

## Who uses it

`/shape` and the builder (`work-issue`).

## How to cite it

Cite it by its name, `clarifications-keep-their-scope`, as the section "Principles" of `work-issue` says.
