---
name: principles
description: Index of the working principles adopted from pstack. Consult when two or more fixes that share one premise have failed; when refactoring, sizing a diff, or sequencing an addition, refactor, or rewrite; when tempted to add an abstraction, layer, or signal threading; when integrating a new requirement into an existing design; when debugging; when planning verification, interpreting whether a check's evidence proves the requested behavior, or before declaring work done; before measuring, and before trusting, reporting, or acting on a measured number such as a speedup, regression, throughput, latency, or eval result; when the same correction or instruction comes up a second time; when designing data structures, types, boundary validation, or retryable operations, or shaping hard-to-trace code; when choosing designs within agreed scope for the work's consumers; when a rerunnable tool would make work or its verification repeatable; or when a pstack principle is named, by its title or its upstream skill name.
license: MIT
---

# Principles

This index lists each of pstack's 24 principles with when it applies and how
it is adopted here. Principles are selected for this environment on evidence,
not imported wholesale.

## Apply a principle

Read the leaf or target in full for any principle you apply; the one-line
summary below is not the rule. When a principle shapes a decision, name the
principle and the decision it changed on the line that reports that decision,
such as a recommendation's reason, a chosen default, or a follow-up. Name only
principles whose leaf or target you read for this task.

## Dispositions

- **Leaf:** adopted on evidence; the leaf holds the full rule.
- **Covered:** an existing skill or rule makes the principle's core decision;
  read it. A `Delta:` names what it leaves out.
- **Not adopted:** it conflicts with local rules or has nothing to apply to
  here; the reason is given.
- **Deferred:** no conflict, but no recorded evidence yet. A recorded
  recurrence or failure, or a representative use case in the repositories
  that use these skills, can promote it to a leaf.

Each leaf is the `principle-<title>` skill, with the title in kebab case.
Leaves are not invoked implicitly; reach them through this index or by
explicit invocation.

## Core

- **Laziness Protocol.** Refactoring, sizing a diff, or tempted to add
  abstractions or layers. Leaf:
  [principle-laziness-protocol](../principle-laziness-protocol/SKILL.md).
- **Foundational Thinking.** Before writing logic: core types, data
  structures, and what concurrent actors share. Covered: `architect`, whose
  Shape the contract step writes the caller's usage and derives state and
  data shapes before code. Upstream: "Get the data shape right before writing
  logic." Delta: concurrent sharing is Separate Before Serializing Shared
  State below; "Scaffold first" is not covered.
- **Redesign from First Principles.** Integrating a new requirement into an
  existing design. Leaf:
  [principle-redesign-from-first-principles](../principle-redesign-from-first-principles/SKILL.md).
- **Attack the Premise.** Two or more fixes that share one premise have
  failed the same gate. Leaf:
  [principle-attack-the-premise](../principle-attack-the-premise/SKILL.md).
  The global rule on recurring failures gives its short form.
- **Subtract Before You Add.** Sequencing an addition, refactor, or rewrite.
  Leaf: [principle-subtract-before-you-add](../principle-subtract-before-you-add/SKILL.md).
- **Minimize Reader Load.** Reviewing or shaping code that is hard to trace.
  Leaf: [principle-minimize-reader-load](../principle-minimize-reader-load/SKILL.md).
  `codebase-design`'s deletion test removes pass-through modules; the leaf
  adds shrinking the scope of mutable state.
- **Outcome-Oriented Execution.** Planned rewrites and migrations with phase
  boundaries. Covered: the `durable` stance of `design-preflight`, which does
  not assume compatibility and accepts justified migration work. Upstream:
  "Prioritize end-state integrity over transitional stability". Delta: full
  verification at completion is `principle-prove-it-works`.
- **Experience First.** Design choices within the agreed outcome and scope.
  Leaf: [principle-experience-first](../principle-experience-first/SKILL.md).
  Tradeoffs that change product direction or feature scope stay the user's
  intent, which `shared-understanding` asks for.
- **Exhaust the Design Space.** A novel decision with no precedent. Covered:
  `arena` for independent candidates, `prototype` for a throwaway answer.
  Upstream: "Build 2-3 competing prototypes and compare side by side before
  committing." Delta: `arena` runs only when explicitly invoked.
- **Build the Lever.** Work where a small rerunnable tool makes execution or
  verification repeatable. Leaf:
  [principle-build-the-lever](../principle-build-the-lever/SKILL.md). The
  global rules' Scope and Conduct and approval tiers decide whether the tool
  stays in the repository.

## Architecture

- **Model the Domain.** Stateful or heavily branching code. Leaf:
  [principle-model-the-domain](../principle-model-the-domain/SKILL.md).
  `domain-modeling` keeps the glossary and ADRs, and `architect` derives
  domain state for a change it designs; the leaf encodes states in data
  structures in any code.
- **Boundary Discipline.** Wiring validation, error handling, or adapters.
  Leaf: [principle-boundary-discipline](../principle-boundary-discipline/SKILL.md).
  Type System Discipline parses external data at the same boundary; this leaf
  places the guards and keeps the logic inside pure.
- **Type System Discipline.** Designing types or signatures. Leaf:
  [principle-type-system-discipline](../principle-type-system-discipline/SKILL.md).
  Model the Domain chooses the structure; this leaf makes the types enforce
  it.
- **Make Operations Idempotent.** Steps that run amid crashes and retries.
  Leaf: [principle-make-operations-idempotent](../principle-make-operations-idempotent/SKILL.md).
  Delivery's resume rules make delivery's own steps converge; the leaf guides
  the commands and loops an agent designs.
- **Migrate Callers Then Delete Legacy APIs.** A new internal API while old
  callers exist. Covered: the `durable` stance of `design-preflight`, which
  makes a breaking change instead of adding a compatibility shim and removes
  or renames an awkward interface before it spreads. Upstream: "Migrate
  callers and delete the old API in the same wave instead of preserving
  compatibility layers."
- **Separate Before Serializing Shared State.** Concurrent actors might write
  the same file, branch, key, or object. Covered: one target, one branch, and
  one worktree per worker in the start skills, and
  `local-runtime-port-isolation` for host ports. Upstream: "Default to giving
  each actor its own file, key, branch, or state directory, and merge only
  where the state is read." Delta: shared
  state outside those cases is not covered.

## Verification

- **Prove It Works.** Before declaring done. Leaf:
  [principle-prove-it-works](../principle-prove-it-works/SKILL.md).
- **Fix Root Causes.** Debugging. Leaf:
  [principle-fix-root-causes](../principle-fix-root-causes/SKILL.md).
- **Sequence Work into Verifiable Units.** Multi-step work and how commits
  and PRs stack. Covered: `karpathy-guidelines`' Goal-Driven Execution, which
  plans each step with its check, and `tdd`'s vertical slices. Upstream:
  "Order work as small units that each end in a state you can check, and do
  not advance until the current one is green." Delta: ordering commits so
  the sequence proves itself is not covered.
- **Test Behavior, Not Implementation.** Writing, changing, or keeping a
  test. Covered: `tdd`, whose tests verify behavior through public
  interfaces and name implementation-coupled tests an anti-pattern.
  Upstream: "Assert what the code's users can observe, so that the test
  fails when that behavior breaks ..."
- **Explain the Number.** Before measuring, and before trusting, reporting,
  or acting on a measured number. Leaf:
  [principle-explain-the-number](../principle-explain-the-number/SKILL.md).

## Delegation

- **Guard the Context Window.** Large outputs, long files, or fan-out.
  Covered: delivery's report handoff, which keeps full reports in files and
  returns summaries. Upstream: "Route bulk to subagents; keep summaries in
  the main thread, not raw payloads." Delta: outside delivery, not covered.
- **Never Block on the Human.** Tempted to ask about reversible work.
  Covered: the global rules' Approval tiers, which proceed and report on local
  reversible work and ask before outward or irreversible actions. Upstream:
  "Reversible actions (write code, edit notes, split tasks) should proceed
  without blocking." Delta: outward actions such as a push or a PR need one
  approval, and delivery returns contract and boundary decisions to the user.

## Meta

- **Encode Lessons in Structure.** The same instruction or correction comes
  up a second time. Leaf:
  [principle-encode-lessons-in-structure](../principle-encode-lessons-in-structure/SKILL.md).

## Source

Adapted from the Principles section of Lauren Tan's
[pstack poteto-mode](https://github.com/cursor/plugins/blob/0b46ec399d55f2829e88822998f53b84944837d3/pstack/skills/poteto-mode/SKILL.md).
Each `Upstream:` quote is from that commit's
`pstack/skills/principle-<title>/SKILL.md`, with the title in kebab case,
except Sequence Work into Verifiable Units, whose upstream skill is
`principle-sequence-verifiable-units`.
Local changes: the index is its own skill, consulted by its description
instead of a mode the user enters; each principle has a disposition, and only
leaves link here. Principles are named on the line that reports the decision,
not in a separate list. See [LICENSE](LICENSE).
