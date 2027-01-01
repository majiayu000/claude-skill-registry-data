---
name: criteria-fit-the-purpose
description: "Principle: a criterion covers the class of cases that its purpose names, and an example is one case of the class. Use when drafting criteria, when the owner gives an example, and when writing the goal of an issue."
---

# criteria-fit-the-purpose

## When

Drafting the criteria of an issue. The owner gives an example of what they want, of a fault or of a case. Writing the goal of an issue.

## Rule

A criterion covers the class of cases that its purpose names. An example is one case of the class: a case that the owner gives to show what a goal, a word or a criterion covers, such as one bug that a goal about bugs covers.

- **Name the class.** For each criterion, find the purpose that it serves, and each case that the purpose covers. The criteria name that class, and each case of the class is in a criterion. The class is part of the owner's intent, so the owner approves it: in the design and in the changeset, mark `(agent)` each case that no statement of the owner names. The owner keeps or cuts each marked case before they approve.
- **Define the goal's words.** The issue lists what each noun of its goal covers, such as each kind of "purpose" that a bug can break.
- **A class becomes a property.** When the purpose names every value of an input, such as every air temperature, draft a property criterion over that input. It names the edges and the states of its class. The principle skill `name-the-mistake` says when a criterion asks for drawn inputs. Draft an example criterion for a case that the purpose names one by one. One example criterion covers only the state that it names, so it doesn't stand for the class. An invariant of the purpose chain that holds for a class of input, such as every file or every amount, covers that whole class. When such an invariant limits a measure, such as a time or a size, draft a budget criterion in place of a property criterion.
- **An example adds no case.** The class of each criterion is the class that its purpose names, whatever examples the owner gives. Each statement of the owner's replies, an example included, goes through `clarifications-keep-their-scope`. When the owner answers there that a statement is a clarification, the statement adds no criterion, no case and no marked case to any class. When the owner answers there that a statement is a request for a rule, the criterion for that rule gets its class as "Name the class" says.

## Why

A builder turns each criterion into a test, and builds what the tests ask for. A criterion that copies one example makes the builder build for that example. Then each other case of the purpose breaks, and every check passes. A word that the issue doesn't define lets the builder read it as the example. A class that the issue lists gives the builder and the verifier the same cases.

## Who uses it

`/shape`, when it draws out the intent and drafts the criteria. `/bug`, when it drafts the criteria of a bug from the purpose that the broken line serves.

## How to cite it

Cite it by its name, `criteria-fit-the-purpose`, as the section "Principles" of `work-issue` says.
