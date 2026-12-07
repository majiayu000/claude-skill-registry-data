---
name: handbooks
description: "Required for every task: use at task start and after interruption alongside all task-specific Skills to establish universal working standards and select applicable domain Handbooks."
---

# Handbooks

This Handbook Skill supplies the universal working foundation for every task
and routes the base domain Handbooks packaged in this plugin. It owns
required-reading selection, not the procedure or completion of the user's task.
Resolve packaged links in this file relative to this `SKILL.md` and links
inside each domain Handbook relative to that Handbook file. Apply all selected
guidance as supplemental to instructions, requirements, Skills, and
project-specific decisions in the active working directory.

## Foundation

At the beginning of every task, read
[Independent collaboration](../../references/foundation/independent-collaboration.md)
in full before planning or acting. Apply it throughout the task alongside every
task-specific Skill and other applicable guidance.

Re-establish this foundation—and any matching conditional reading or domain
Handbooks below—after interruption, compaction, or resumption when the complete
earlier reading is no longer available. Reread a unit when its content changed
or its necessary basis cannot otherwise be established.

## Conditional required reading

### Maintained-artifact work

Whenever creating, modifying, planning changes to, refactoring, or reviewing
any maintained artifact (code, tests, documentation, Skills, prompts,
workflows, configuration, or any other authored asset expected to be read,
executed, or maintained over time), read
[Maintained artifact coherence](../../references/foundation/maintained-artifact-coherence.md)
in full before designing, editing, or judging it.

Do not load this reference for purely read-only question answering, factual
research, or runtime status lookup. If a read-only session transitions into
planning, editing, refactoring, or reviewing a maintained artifact, load it
before dependent decisions or changes.

## Handbook directory

Evaluate every domain below from observable work, material, language, platform,
and task stage—at task start and whenever work or context changes per
[Independent collaboration](../../references/foundation/independent-collaboration.md#keep-guidance-current).

### Selection and reading rules

- **Cumulative, independent selection:** Domains and their conditional packages
  are independent and cumulative. Select **every** matching domain Handbook
  (never only the closest match) and read all matches in parallel alongside
  applicable foundation references above. Inside each matched domain Handbook,
  read its complete `Foundation` (when present; no `Foundation` section means
  no common domain foundation) for primary domain artifact work and every
  matching conditional package in full before making dependent decisions.
- **Focused learning and explanation:** For a focused read-only explanation or
  learning question with no artifact work, open only the domain Handbook(s)
  whose subject the question directly addresses (do not also open broader
  language or software-engineering Handbooks solely because the subject
  involves code), and read only the matching conditional package(s) or
  individual matching foundation unit(s) unless that Handbook explicitly marks
  its foundation as indivisible or bundles it with a package.
- **Non-exhaustive coverage and valid no-match:** Domain coverage is
  intentionally non-exhaustive. If no directory entry matches—or no foundation
  or conditional package matches inside an opened domain Handbook—reading
  selection is validly complete with nothing further to read there. Continue
  the user's task under the applicable Workflow or active-project process
  without applying unrelated narrow material, implying complete domain
  coverage, or inferring rules in place of reading linked canonical Knowledge.

### Packaged domain Handbooks

- **[Agents Handbook](references/handbook-agents.md):** When designing,
  implementing, reviewing, diagnosing, or understanding AI agent architectures,
  LLM tool calling, or Model Context Protocol (MCP) server development,
  excluding client-host configuration.
- **[Automation Handbook](references/handbook-automation.md):** When working
  with or understanding CI/CD, GitHub Actions, gh-aw, scheduled jobs, or
  multi-step automated workflows.
- **[Filesystems Handbook](references/handbook-filesystems.md):** When
  designing, implementing, reviewing, diagnosing, testing, or understanding
  software or workflow behavior that operates on files, directories, or
  pathname-based resources.
- **[Frontend-development Handbook](references/handbook-frontend-dev.md):**
  When engineering, maintaining, reviewing, diagnosing, or understanding
  frontend web applications, UI frameworks, or client-side components and Hooks
  (evaluate Product-experience separately for interface hierarchy, interaction
  clarity, layout resilience, accessibility, or usability).
- **[JavaScript and TypeScript Handbook](references/handbook-javascript-typescript.md):**
  When developing, maintaining, reviewing, diagnosing, configuring, or
  understanding JavaScript or TypeScript code and project checks.
- **[Node.js Handbook](references/handbook-nodejs.md):** When developing,
  maintaining, reviewing, configuring, diagnosing, or understanding Node.js
  runtime or npm package-manager behavior (evaluate Filesystems separately when
  filesystem or pathname semantics apply).
- **[Product-experience Handbook](references/handbook-product-experience.md):**
  When designing, implementing, reviewing, diagnosing, evaluating, or
  understanding interfaces, websites, interaction flows, and product usability.
- **[Software engineering Handbook](references/handbook-software-engineering.md):**
  When designing, implementing, reviewing, testing, or analyzing software
  behavior, architecture, interfaces, or semantic changes between revisions.

## Reading availability

If any required reference, domain Handbook, or canonical Knowledge unit cannot
be read, report the gap and how it limits the next dependent step. Preserve
decisions that depend on the missing guidance, continue independent work that
does not depend on it, and restore the reading route when possible. Do not
invent missing instructions, silently omit required reading, or claim that
reading completed.

Required reading is established only when each applicable complete reference,
domain Handbook, and required Knowledge unit has been read and remains
available for the current work. Loading this Handbook Skill does not complete
the user's task or create a separate approval step.
