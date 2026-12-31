---
name: requirement-intent
description: "Clarify what a feature is for: goal, users, acceptance. Triggers: 需求到底要什么, 需求澄清, 需求不清楚, 需求对齐会后整理, 用户故事, 验收标准, 拷问问题池."
---

# Requirement Intent

Turn an unclear product intent into concrete points that can be decided and closed: what is known and unknown, the user path, intent-level non-goals, observable acceptance points, and a pool of questions for a stress test. Use this skill to write up a requirement alignment meeting, to find out what information is missing, or to settle target users and constraints before a PRD is written.

## Hard rules (read first; they apply throughout)

1. **Never write something as fact without enough evidence.** Give every conclusion its source. Pass a statement of fact that has no source to `requirement-baseline`; do not infer the answer yourself.
2. **Descriptive evidence does not decide product commitments.** Code, data and configuration only show how things are today. They do not settle what the product should do.
3. **Fill in only your part of the closure table**, the table that tracks for each requirement point what is decided and by whom. Its only canonical text is `requirement-doc-writer/references/requirement-closure-contract.md` (the closure contract). This skill fills in user value, the problem, how the solution addresses it, product decisions, paths and acceptance. For each field, record `closure_method` and source, `decision_authority`, and the `decision_evidence` it needs. **Only propose a row status; never set a whole row to `closed`.**
4. **Limits on filling fields automatically.** You may settle individual non-core fields in bulk as `low-risk-default`, with `bounded-agent-policy` as `decision_authority`, only if you can cite an approved policy. Without such a policy, keep the field open or turn it into `human-decision`. Never raise a field that you settled in this way to a core commitment. When the requester is the only person accountable, settle a `human-decision` field for which you can recommend a default as `requester-default` (level 4 of the closure contract), and do not keep it as a question.
5. **This skill does not issue `PRD Ready`.** That verdict comes from the full lifecycle, and only then does `requirement-doc-writer` write the complete PRD. Until everything is closed, hand over only the closure table and the next action.
6. **"Non-goal" here is about intent:** a goal that this round does not pursue, or a request that could be mistaken for a goal and is excluded. Which objects stay unchanged this round is a question of scope, and belongs to `requirement-scope`. In the same way, "acceptance" here means the pass/fail condition of a feature, not the acceptance boundary of a delivery slice.

### Security four questions (blocking when one of the areas matches)

When a requirement touches identity, billing, quota, tenant or user isolation, permissions, deletion or overwriting, the clarification record must answer each of the security four questions. When nothing matches, record "no security-sensitive input" explicitly.

On a match:

1. You must read `requirement-doc-writer/references/security-four-questions.md` before you answer. It is the canonical text of the questions and also says where this skill's answers go.
2. Answer the questions one by one, and name in the artifact the canonical file your answers are based on, `security-four-questions.md`.
3. Answering from memory or from a paraphrase, not naming the source, and recording "no match" after a match are all violations.

**If you cannot read the file** (no file-reading tool in this session, file missing, read failed), never claim that you read it. Do this instead:

- Write `basis: unavailable (<reason>)`.
- Answer as well as you can from the short version that is always loaded, mark this section `interim`, and write down what is needed to clear that mark.
- Pass the gap and its risk tags to `feature-risk-router`. The risk owner decides whether to accept a **postponement**. Accepting it only allows the delay; it does not close the section: before the section is formally closed, somebody must actually read the canonical file and answer every question again. Neither the agent nor whoever raised the requirement may declare it closed.

The short version that is always loaded is in agent-context/session-start.md "Security four questions". This section only says where the answers go in this artifact and who takes over.

After a match, pass the risk tags to `feature-risk-router`, which also selects the gates. When the work enters delivery, hand over to `product-rd-workflow`.

## Output

| Part | Content |
| --- | --- |
| Known | Confirmed users, scenarios, goals, constraints and sources of the facts |
| Unknown | Blocking questions, who has to confirm them, default assumptions |
| User path | What starts it, main path, error/cancel/back paths |
| Non-goals (intent level) | Goals this round does not pursue, and requests that could be mistaken for goals and are excluded |
| Acceptance points | Observable pass/fail conditions that do more than repeat the feature name |
| Discussion record | What was said, points in dispute, what is decided and undecided, questions for the next round |
| Grilling question pool | Stress-test questions that `grill-me` can ask one at a time, each with a recommended default and the cost of being wrong |
| Requirement closure table | Whether each point is reasonable, the product decision, acceptance, and what is still open, as the closure contract says |

## Workflow

1. Pin down the intent: record the user's goal, target users, trigger scenario and success criteria.
2. Check whether the requirement is reasonable. For each item, judge whether the problem is real, whether the solution addresses it directly, whether there is an alternative or a smaller solution, whether the core value can be delivered end to end, whether the scope is worth the investment, and whether the cost of failure is acceptable.
3. Fill the gaps yourself: finish the one bounded evidence pass that the closure contract describes. Only then escalate conflicts between authorities, the need for more authorization, and human decisions.
4. Break down the user path: main path, branches, errors, exit and undo.
5. Separate facts from assumptions. Mark every conclusion with its source, and pass statements of fact without a source to `requirement-baseline`.
6. State the intent-level non-goals and sort the discussion: record disputes, decided items, undecided items and next actions separately.
7. Update the closure table (hard rules 3 and 4). When only the owner is known and there is no explicit decision record, keep the field open/blocked.
8. Ask as little as possible. After you have settled in bulk what can be settled automatically, ask the `human-decision` questions that still block, all in one group. For each, give the options, a recommendation, the cost, the accountable owner and the affected requirement/P0.
   - When the requester is the only person accountable (`agent-context/session-policy.md` "The requester is the only accountable person"), write "requester" as the owner, and ask only about tradeoffs that level 4 of the closure contract does not cover. Finish the clarification document as usual; do not end by waiting for an answer.
   - The agent maintains the full machine register, that is, the closure table with all its fields. Product people do not have to fill in every cell.
   - For a one-question-at-a-time stress test, hand over to `grill-me`.
9. Write acceptance points and hand over. Every feature needs at least one observable pass/fail condition, and every security match also needs a negative one: what must not happen. Return the complete closure table to the lifecycle, or to the skill that owns the next step.

## When to use another skill

- A list of how things work today, which capabilities exist and where the gaps are → `requirement-baseline`.
- The boundary of the change (in/out, affected objects, dependencies, slices, appetite) → `requirement-scope`.
- Turning the conclusions into the text of a PRD or requirements document → `requirement-doc-writer` (only once the lifecycle has issued `PRD Ready`).
- A one-question-at-a-time stress test that pursues a single blocking decision → `grill-me`. This skill only produces the question pool and writes up the conclusions afterwards.
- Technical implementation plan, development schedule, or a delivery across lifecycle stages → `product-rd-workflow`.
- An existing spec or PRD whose substance is wrong and has to be corrected → `product-rd-workflow`. A change of substance starts again as a change request; it is not intent clarification. Only changes of wording that leave the substance alone go to `tighten-doc`.
- Structured test cases → `test-artifact-management`; test layers and verification strategy → `testing-strategy`.
- Risk rating, gradual rollout, required gates → `feature-risk-router`.

## Completion criteria

Check every item. If one is missing, the result is `interim`, not complete:

- Product intent, target users and success criteria are each recorded clearly, or listed explicitly as a `human-decision` item to close.
- Every feature has at least one **observable** pass/fail acceptance condition, not a statement that nobody can check, such as "a better experience".
- Known and unknown are separate. Every known item has a source and every unknown item has an accountable owner. When the requester is the only person accountable, that owner is the requester; do not invent roles.
- The user path includes error, cancel and back paths, not only the main path.
- No row of the closure table was set to `closed`, and every field filled automatically can point to the approved policy it relies on.
- Security four questions: "no match" is recorded, or all four answers are given and the canonical file they are based on is named. If the file could not be read, `unavailable (<reason>)` is written and the section is marked interim.

## Output template

Fill in this template in the user's language.

```text
Requirement clarification
- Product intent:
- Target users / scenarios:
- Known facts (with sources):
- Unknown / to confirm (with owner; when the requester is the only person accountable, list what you settled by default under "Decided by default (can be changed)" and keep here only what the requester really has to decide):
- User path:
- Non-goals (intent level):
- What was said / points in dispute:
- Decided / undecided:
- Questions for the next round / grilling question pool:
- Is the requirement reasonable: real problem / solution fits / smaller solution / end-to-end value / scope worth it / cost of failure
- Requirement closure table:
- Acceptance points:
- Security four questions: no match / <all four answers>
- Basis: <if you read it, write `security-four-questions.md`; if not, write `unavailable (<reason>)` and mark this section interim. Never leave it empty>
- Next owner:
```
