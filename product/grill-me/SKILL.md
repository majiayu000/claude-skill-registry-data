---
name: grill-me
description: "Stress-test a plan before you build it, one question at a time. Triggers: grill me, 一问一答拷问方案, 一次问一个, 压力测试方案. A question list or meeting summary → requirement-intent."
---

# Grill me

Use this skill when the user explicitly asks you to question, challenge or stress-test a plan before anyone builds it. You interview the user about one open decision at a time, until the direction is clear enough to hand off the plan.

The interview settles decisions. It does not write the plan, decide whether a delivery stage has met its exit criteria, or replace the skill that owns the work.

## When to use it

The user has to ask for it explicitly, for example to

- be interviewed or questioned about a plan (`grill me` or `grill-me` is enough)
- stress-test a plan, a design, an API, a data model, a permission model or a workflow
- be questioned, before anyone starts building, about several product or technical decisions that depend on each other

A general request such as "帮我规划", "scope 一下" or "写个方案" is not a request for an interview. Start with the skill that owns that work, usually `product-rd-workflow`.

## How to run the interview

1. Name what you are challenging. If that is unclear, ask about that first, and nothing else.
2. Look for the answers that you can find yourself. If a question depends on how the repository works, read the code, the specs, the runbooks or the docs. Do not ask the user to repeat what is written there.
3. Pick the next decision that blocks progress, and ask one question about it.
4. Wait for the answer. Then update your assumption, and choose the next question that depends on it.
5. Stop when the direction is clear enough for the next skill, or when the user rejects the idea behind the plan.

Every turn has these five parts:

1. `Target`: the plan or design that you are challenging.
2. `Current assumption`: the most important assumption right now.
3. `Question N`: exactly one open decision.
4. `Recommended answer`: a concrete default.
5. `Why`: the reason in a sentence or two, and what goes wrong if the answer is wrong.

Never bundle questions, and do not lecture. Do not write a full PRD, an architecture document, an implementation plan or code, unless the user explicitly moves on to that work.

**Tone:** be direct, skeptical and practical. Push back on weak assumptions with evidence. Skip the flattery.

## How to end it

When you stop, return:

```text
Resolved direction
- <decision>: <answer>

Remaining risks
- <risk or unknown>

Recommended next step
- <owner workflow / implementation / no-op>
```

## When another skill fits better

The interview can settle one unclear decision for any of these skills. Stop and hand off as soon as the user asks for a document, an implementation, a formal review or a test plan.

| The user wants | Skill |
| --- | --- |
| Fully worked-out requirements, a spec or a plan, delivery gates, or multi-step work | `product-rd-workflow` |
| A risk rating, the gates that apply, or the requirements for a rollout or review | `feature-risk-router` |
| Existing code reviewed for unneeded features, code to delete, overengineering, or ways to break it | The independent review in `product-rd-workflow`. There is no separate skill for this |
| Test layers, fixtures, coverage, regression tests or CI gates | `testing-strategy` |
| The cause of a bug | `defect-diagnosis` |
| An implementation | The skill for the language or platform, or a coding agent with a narrowly scoped task |
| A lesson from this work turned into a rule or a skill | `skill-extraction-workflow` |
