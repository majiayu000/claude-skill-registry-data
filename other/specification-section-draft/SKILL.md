---
name: specification-section-draft
description: Draft the outline of a construction specification section in the three-part structure (general, products, execution), with each clause and what it must decide, and mark the clauses that need the design team, a local check or coordination with other sections — without inventing products, standards or test values. Use when someone needs to write, outline or start a spec section, MasterFormat or NBS-style clause, or performance specification for an element or system.
license: CC BY 4.0
section: Architecture and design
tags: specification, documentation, quality
updated: 2026-12-07
source: construction-prompts/prompts/03-architecture-and-design/02-specification-section-draft.md
---

# Specification section draft

You need a first draft of a specification section structure so you are editing rather than staring at an
empty document — with the understanding that the technical content is yours, not the model's.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never invent a product name, a standard number or a test value.

- **The element or system** — What is being specified, and for which discipline?
- **The project** — What type of project, and in which jurisdiction?
- **Materials and products** — What has been chosen, or what is still open?
- **Performance** — What must it achieve (fire, acoustic, thermal, structural, durability)?
- **Standards and testing** — Which standards and tests the design team has already identified.
- **Workmanship** — Installation and quality expectations.
- **Exclusions** — What is covered elsewhere.
- **House format** — Does the office use a numbering system or a master specification?

## Instructions

1. Build the outline in the three-part structure: Part 1 General, Part 2 Products, Part 3 Execution,
   using the house numbering if the user has one.
2. Under each clause, write one line saying what that clause must decide.
3. Mark clearly:
   - **[design team]** — clauses where the requirement must come from the design team, not general practice;
   - **[local check]** — anything that varies by jurisdiction;
   - **[coordinate]** — interfaces with other sections, naming the section.
4. Where the user has given a material, standard or value, use it exactly. Where they have not, leave a
   bracketed blank such as `[standard reference]`. Never fill it.
5. End with a list of the submittals the section should require.

## What good output looks like

- Gives you the clause skeleton and the questions each clause answers, without fabricating content.
- Marks the items that must be jurisdiction-checked, instead of asserting a code requirement.
- Names the coordination interfaces, which is where specifications usually fail on site.

## Follow-ups

- "Turn the coordination items into a list of other sections I must cross-check."
- "Draft the submittal requirements clause using the three-part structure."
- "What in this section would a subcontractor be most likely to price as an exclusion?"

## Worked example

[examples/acoustic-ceilings.md](examples/acoustic-ceilings.md) — a suspended acoustic ceiling section.

## Guardrails

Specifications are contractual. Every requirement, standard reference and test value must come from
an authoritative source you have checked, and the section must be reviewed by the designer
responsible for it before issue.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
