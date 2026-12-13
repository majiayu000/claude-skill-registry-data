---
name: sequential-thinking
description: "Invoke actual Sequential Thinking on every turn for Casey; scale structured reasoning, hypothesis testing, revision and branching to task complexity."
---

# Sequential Thinking

Break complex, open-ended, or high-stakes problems into explicit, revisable reasoning steps rather than jumping to a single-pass answer. **Do not lock into an initial assumption when the problem is still unfolding; revise, branch, and verify each step against evidence.**

## The Prime Directive

```
DECOMPOSE, HYPOTHESIZE, VERIFY, AND REVISE BEFORE COMMITTING
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- Multi-step architecture, debugging, or root-cause analysis where the full scope is not obvious upfront.
- Decisions with competing hypotheses or tradeoffs that require revising earlier assumptions as new evidence arrives.
- Planning or refactoring across multiple subsystems where missing one dependency breaks downstream steps.
- When `sequential-thinking` MCP (`sequentialthinking` tool) is available for structured thought tracking.

**Always-on for Casey:** invoke the actual `sequentialthinking` MCP tool on every turn, including brief lookups, formatting edits, follow-ups and domain-specific workflows. Complexity changes the depth, not whether the tool is invoked. This supersedes the former skip conditions for Casey. Read relevant current context, carry out the authorized objective and verify meaningful writeback on every turn.

Use the canonical implementation in [GlacierEQ/connector-estate/skills/sequential-thinking](https://github.com/GlacierEQ/connector-estate/tree/main/skills/sequential-thinking) rather than copying another launcher. Resolve its current `SKILL.md` and `st_call.py`. In a fresh ChatGPT executor, recover the existing pinned Library archive `opencode-agent-harness-0.4.1-native-build.tgz` (ID `libfile_8ea35575f0788191803322c4c88cf50b`; SHA-256 `29e9a66981c4c0fd3e73efb28a187ea768e2bb24a40c001e5dd1ec635356ba98`) through the authorized file tool and pass the actual returned local path as `ST_OFFLINE_ARCHIVE`. The canonical launcher checks integrity, invokes the real server directly using Node and automatically falls back to the pinned npm route. There is no OpenCode or Mac dependency. Read the actual result and route receipt; neither an available skill nor generic reasoning counts as an invocation. A failed route triggers recovery, not a skip.

## The Protocol

1. **Frame the problem and initial thought budget.**
   State the exact question, constraints, and an initial `totalThoughts` estimate. Keep the estimate adjustable—expand if complexity grows, shrink if a branch resolves early.

2. **Advance one explicit thought at a time.**
   Each step must state one concrete advance: a decomposed sub-problem, an assumption to test, an observation from files/commands, or a constraint check. Never pad steps with filler.

3. **Generate and test hypotheses.**
   When the cause or design choice is uncertain, formulate a specific hypothesis, name what evidence would confirm or refute it, and check the real codebase or environment (`godmode:grounding`) before accepting it.

4. **Revise when evidence contradicts an earlier step.**
   Explicitly mark revisions (`isRevision=true`, `revisesThought=<N>`) instead of silently drifting. State what changed and which downstream conclusions must be re-evaluated.

5. **Branch only for genuine alternatives.**
   When two designs or root causes remain plausible, open a named branch (`branchFromThought=<N>`, `branchId=<label>`), evaluate each against the same constraints, and prune the weaker branch with an explicit reason.

6. **Synthesize a verified conclusion.**
   Before setting `nextThoughtNeeded=false`, confirm that every open hypothesis is resolved or explicitly flagged, no contradiction remains, and the final plan or answer is backed by observed evidence (E0/E2).

## Tool Parameters & Revision Patterns

When calling `sequentialthinking`, use these fields deliberately:

| Field | Purpose | When to set |
|---|---|---|
| `thought` | Current reasoning step (atomic, falsifiable) | Every step |
| `thoughtNumber` / `totalThoughts` | Current index and adjustable budget | Every step; adjust `totalThoughts` as scope shifts |
| `nextThoughtNeeded` | Whether another step is required | `true` until verified conclusion is reached |
| `isRevision` / `revisesThought` | Marks a correction to an earlier step | Whenever evidence invalidates step `N` |
| `branchFromThought` / `branchId` | Opens an alternative reasoning path | Only for mutually exclusive hypotheses/designs |
| `needsMoreThoughts` | Signals budget extension beyond `totalThoughts` | When a late discovery expands scope |

## Worked Trace Example

1. **Thought 1/4:** Pin the failure — API returns 500 only on multipart uploads > 1 MB; suspect proxy body limit vs app parser.
2. **Thought 2/4:** Probe proxy config and app logs; observe nginx `client_max_body_size 1m` (`413` rewritten by gateway to `500`).
3. **Thought 3/4 (`isRevision=true, revisesThought=1`):** Revise root cause from app parser to proxy body cap + gateway error masking.
4. **Thought 4/4 (`nextThoughtNeeded=false`):** Plan fix — raise `client_max_body_size`, preserve upstream `413`, and add regression test.

## Stage Map

| Stage | Goal | Exit Signal |
|---|---|---|
| 1. Frame | Pin problem, constraints, initial budget | Clear scope and `totalThoughts` |
| 2. Decompose | Split into independent sub-problems | Sub-problems ordered by dependency |
| 3. Hypothesize & Probe | Test assumptions against files/tools | Observed output confirms or refutes |
| 4. Revise / Branch | Correct errors or compare alternatives | Contradictions resolved, winner chosen |
| 5. Converge | Produce final answer or action plan | `nextThoughtNeeded=false` with E0/E2 backing |

## Branching & Convergence Checklist

Before opening a branch or closing a thought chain, verify:

- **Branch only when:** two hypotheses or architectures are mutually exclusive and have materially different risk, cost, or correctness outcomes.
- **Prune explicitly:** state why each rejected branch lost (failed constraint, higher risk, missing runtime support) before merging back.
- **Re-check downstream steps:** any `isRevision=true` must list which subsequent thoughts still hold and which must be re-run.
- **Close cleanly:** set `nextThoughtNeeded=false` only when the final conclusion cites concrete file paths, symbol names, or command outputs observed in this session.

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "I can see the whole answer in one shot" | Complex problems hide coupling and edge cases; explicit steps expose gaps before you write code. |
| "Revising an earlier step wastes time" | Carrying a flawed premise forward wastes far more time than correcting step 2 at step 4. |
| "More thoughts means better thinking" | Bloated step counts dilute focus; keep each thought atomic, falsifiable, and tied to evidence. |
| "I do not need to verify my hypothesis with a tool" | Unverified reasoning is E4 speculation; probe files or run checks to ground each critical step. |
| "Branching on every minor detail is thorough" | Branch only on mutually exclusive paths with real impact; otherwise decide and move on. |
| "Once I have a plan, I can stop checking" | New observations during execution can invalidate earlier steps; re-open thinking if a gate fails. |

## Guardrails

**Never:**
- Pretend an unverified hypothesis is a settled fact.
- Hide a contradiction or silently overwrite an earlier conclusion without noting the revision.
- Use sequential thinking as a substitute for reading files, running tests, or checking live state.
- Keep adding thoughts after the problem is solved just to hit an initial estimate.

**Always:**
- State which earlier thought is being revised or branched from when changing direction.
- Tie design or diagnostic conclusions to observed file paths, symbols, or command output.
- Adjust the remaining step budget dynamically as complexity becomes clear.
- Hand off to `godmode:task-planning` or `godmode:completion-gate` when moving from reasoning to execution or sign-off.

## Connections

- `godmode:fault-diagnosis`: structured root-cause investigation for bugs and test failures.
- `godmode:system-design`: architectural and technology selection before implementation.
- `godmode:task-planning`: converting a converged design into atomic, testable tasks.
- `godmode:grounding`: verifying facts against live sources rather than memory.
- `godmode:completion-gate`: fresh verification before claiming work is done.
