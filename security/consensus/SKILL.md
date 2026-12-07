---
name: consensus
description: Consensus loop of up to 3 rounds between the orchestrator and independent judges, for difficult or ambiguous plans before the user approves them, or when the user asks.
license: Apache-2.0
metadata:
  author: tomidev
  version: "1.0"
---

# Consensus Protocol

Independent critique of a difficult or ambiguous plan before execution.

## Scope and Applicability

- Use it only when a plan is difficult or ambiguous (several defensible answers, or subtle interactions that make a design mistake likely). Say why in one line. Size alone never counts, and a clear plan gets no judges.
- Ask the user's open decisions first. Then judges review the same project plan before execution and before the user approves it, even when the project does not define plan judges. When `tlc-spec-lean` owes its break round (a third-party write or a one-way door), the judges' review carries the break focus and counts as that one round; what it leaves open is asked with the plan when it is presented. Use project-owned formats, paths and acceptance IDs; incorporate accepted findings there, not in duplicate builtin artifacts.
- Project workflow and delivery remain authoritative. Respect explicit incompatible procedures; ask only about unresolved conflicts. Compatible project reviewers can fulfill the judge roles; keep independent critiques and orchestrator adjudication.
- Routing defaults fill undefined aspects and gaps: only **Lean plan** can use it; Direct and Lean brief never do. Judges review a diff only when the user asks.
- Trivial/direct work needs no new plan or judge loop. Do not invent a plan solely to invoke judges.

## Protocol Rules

1. **Blind Judges**: Dispatch `jd-judge-a` and `jd-judge-b` concurrently. Neither judge sees the other's findings.
2. **Critique Focus**:
   - For the project's plan (`plan.md` in the fallback): Feasibility, unstated assumptions, missing alternatives, architectural debt, complexity leaks.
   - For project acceptance criteria (in `plan.md` in the fallback): Unobservable criteria, missing boundary/negative tests, untestable contracts, weak assertions.
   - For diffs: Regressions, security/tenant bypasses, concurrency bugs, missing preservation tests.
3. **Orchestrator Adjudication**:
   - Orchestrator evaluates all judge findings.
   - Every finding is adjudicated explicitly:
     - `Accept`: Orchestrator updates the plan.
     - `Reject`: Orchestrator provides technical rationale with concrete evidence.
4. **3-Round Consensus Limit**:
   - Round 1: Initial critique and orchestrator response/refinements.
   - Round 2: Judges evaluate refinements and remaining open findings.
   - Round 3: Final critique iteration.
   - If consensus is reached (both judges confirm no open severe findings), stop the loop there and present the plan to the user. Never run the remaining rounds.
   - If judges and orchestrator cannot reach consensus after round 3, the orchestrator halts and presents the unresolved debate to the user for human decision.
   - Maximum 3 rounds; without consensus, stop and ask the user. Never reset the round count through a new session or renamed artifact.
5. **No Independent Actor Execution**: Judges critique only; the orchestrator refines plans/checks or directs `gentle-ai-worker`.
