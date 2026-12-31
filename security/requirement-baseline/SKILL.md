---
name: requirement-baseline
description: "Document how something works today: facts, sources, gaps. Triggers: as-is audit, 现状盘点, 当前能力梳理, 现在到底怎么工作的, 某状态怎么产生和消费, 现有流程/页面/接口/数据."
---

# Requirement Baseline

Turn "how does this really work today" into an as-is record with sources, freshness and explicit gaps. Use this skill before a requirement changes, when you need to know the current state, the existing capabilities and the gaps.

**Use it as well when a selection or assessment depends on facts about the current state:** whether to adopt, extend, replace or retire a component, whether a capability already exists, how a system works right now. The conclusion lands elsewhere (the gate of `product-rd-workflow`), but this skill gathers the facts behind it, under hard rule 1.

## Hard rules (read first; they apply throughout)

1. **Make no product decisions.** Describe the current state only; do not judge how it should change. Descriptive evidence such as code, data and architecture **does not settle the should-be**.
   - The most frequent overstep is **treating evidence that something works as a reason to choose it**. Repository activity, the date of the last commit, "it runs", "it has an API" and "the other candidate is no longer maintained" show only that a thing exists and works, not that it should be adopted. Record these facts, but never derive "so choose it" from them.
   - Record each candidate's **own statement of what it is for** (first sentence of the README, manifest description), which is often skipped. It comes from the artifact itself, so it is a fact about the current state. If you cannot find one, record "own positioning not found" and list the sources you checked. Never write one for it.
   - **Record the layer a component belongs to in two columns, current and target, and never mix them.** Take the current layer from current-state evidence with a source, such as deployment configuration or the dependency graph; that is this skill's own job, so do not drop it because the target architecture is missing. Record a target layer only when a sourced target architecture **names that candidate explicitly**. Record "architecture not confirmed" and "architecture does not cover this candidate" separately, return them to the decision owner as evidence gaps, and never fill them by inference.
2. **Use three states, and never record N/A for an authoritative baseline.** Use the three current-state values of the shared contract. A fresh, authoritative baseline is recorded as `satisfied-by-authoritative-baseline`.
3. **All preconditions for `not-applicable`.** Use it only for a bounded existence check that **also** proves the behavior is net new **and** that touches no existing flow, permission, data, API, rule, migration, compatibility or old-version behavior. If any one of these fails, you must not use it.
4. **Not found does not mean absent.** A capability, interface, piece of data, permission, review process or model capability that normal evidence gathering did not find must not be written as an established field, and its requirement row must not be set to `closed`.
5. **Fill only your part of the closure table.** The only canonical text is `requirement-doc-writer/references/requirement-closure-contract.md`. With `evidence-derived`, this skill fills only descriptive as-is facts, or fields within the authority of a valid, approved normative source. Record decision_authority, source, derivation, how conflicts were handled and the reopen condition. **Only propose a row status; never set a whole row to `closed`.**

### Security four questions (blocking when one of the areas matches)

When the current state touches identity, billing, quota, tenant or user isolation, permissions, deletion or overwriting, the record must answer each of the security four questions for how things work today. When nothing matches, record "no security-sensitive input" explicitly.

On a match:

1. You must read `requirement-doc-writer/references/security-four-questions.md` before you answer. It is the canonical text of the questions and also says how to apply them to the current (as-is) state.
2. Answer the questions one by one, and name in the artifact the canonical file your answers are based on, `security-four-questions.md`.
3. Answering from memory or from a paraphrase, not naming the source, and recording "no match" after a match are all violations.

**If you cannot read the file** (no file-reading tool in this session, file missing, read failed), never claim that you read it. Do this instead:

- Write `basis: unavailable (<reason>)`.
- Answer as well as you can from the short version that is always loaded, mark this section `interim`, and write down what is needed to clear that mark.
- Pass the gap and its risk tags to `feature-risk-router`. The risk owner decides whether to accept a **postponement**. Accepting it only allows the delay; it does not close the section: before the section is formally closed, somebody must actually read the canonical file and answer every question again. Neither the agent nor whoever raised the requirement may declare it closed.

The short version that is always loaded is in agent-context/session-start.md "Security four questions". This section only says where the answers go in this artifact and who takes over.

After a match, hand the risk tags and gate selection to `feature-risk-router`. When development changes are needed, hand over to `product-rd-workflow`.

## Output

| Part | Content |
| --- | --- |
| Sources of facts | Documents, UI, code, configuration, data samples, operating rules, interview notes; mark how fresh and how reliable each is |
| User path | Entry point, steps, state changes, error/back paths |
| System path | The chain between pages, APIs, services, data and rules; mark where you are not sure |
| Existing capabilities | Usable capabilities, constraints, default behavior, exception rules. When the object is a candidate component or service, also record its own positioning, and its layer in a current and a target column, as hard rule 1 says; never leave the positioning empty or write it yourself, and never put an inferred value in either column |
| Gaps | Blanks, conflicts and duplicate capabilities that do not match the goal or the problem statement |
| Risks / uncertainty | Not enough facts, outdated sources, permission/data/deletion/overwriting risks |
| Requirement closure table | Factual basis, freshness, conflicts and evidence gaps, as the shared contract says |

## Workflow

1. Decide the current-state value: record what the existence check covered. When any precondition of hard rule 3 fails, you must not use `not-applicable`.
2. Define what to record: a flow, page, API, data, rule, role or capability boundary.
3. Look for evidence yourself: finish one bounded evidence pass as the shared contract says. Record the categories you checked and why you did not check others. Do not assume access to a network, production or customer data that was not authorized.
4. Verify authority, freshness and applicability. When authoritative product sources of the same rank conflict, escalate at once. When a new authoritative source replaces an old non-authoritative one, record how the conflict was handled and the reopen condition.
5. Draw the user path and the system path, listing current behavior, entry points, conditions, limits and exceptions.
6. Mark gaps, conflicts and risks, keeping missing facts, mismatches with the goal, duplicate capabilities, contradicting rules and security matches apart.
7. Update the closure table (field permissions in hard rule 5).
8. Hand over to the decision owner: return the complete closure table to the lifecycle, `requirement-intent`, `requirement-scope`, `defect-diagnosis` or the risk gate.

## When to use another skill

- What is really wanted (intent, user stories, acceptance criteria, question pool) → `requirement-intent`.
- The boundary of the change (in/out, slices, appetite) → `requirement-scope`; multi-stage delivery → `product-rd-workflow`.
- Whether a capability is enabled in production, or live metrics → `platform-observability`. **Present in the code does not mean deployed and enabled.**
- Code quality, architecture quality, assessment of a whole project → `product-rd-workflow`, which assigns the stack, architecture, testing and UI owners.
- Bugs, production symptoms, failing tests, root cause → `defect-diagnosis`.
- Choice of risk tags and gates → `feature-risk-router`.
- Only polishing a finished baseline report → `tighten-doc`.

## Completion criteria

Check every item. If one is missing, the result is `interim`, not complete:

- Every conclusion about the current state has a named source with its freshness and reliability. A conclusion without a source is marked unconfirmed.
- The categories checked and **the categories not checked, with the reason**, are both written down. Unresolved sources are listed separately.
- When the object includes a candidate component or service, every candidate has its own positioning recorded, or "not found" with the sources checked. Layers are in two columns: every current layer with sourced evidence is recorded, a target layer only where the target architecture names the candidate, and the two gaps (architecture not confirmed, architecture does not cover this candidate) are recorded separately instead of being left empty or guessed. No conclusion rests only on activity, on the fact that something runs, or on "the other candidate is no longer maintained".
- The current-state value is recorded. If it is `not-applicable`, the basis for every precondition of hard rule 3 is written down one by one.
- Gaps, conflicts and risks are listed separately and are not mixed into the existing capabilities.
- Only fields that `evidence-derived` allows were filled in the closure table, and no row was set to `closed`.
- Security four questions: "no match" is recorded, or all four answers are given and the canonical file they are based on is named. If the file could not be read, `unavailable (<reason>)` is written and the section is marked interim.

## Output template

Fill in this template in the user's language.

```text
Current state
- Object:
- Sources of facts:
- User path:
- System path:
- Existing capabilities:
- Gaps / conflicts:
- Risks / uncertainty:
- Unresolved sources / categories not checked, and why:
- Requirement closure table:
- Security four questions: no match / <all four answers>
- Basis: <if you read it, write `security-four-questions.md`; if not, write `unavailable (<reason>)` and mark this section interim. Never leave it empty>
- Next owner:
```
