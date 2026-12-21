---
name: grill
description: A deeper interview for a big, risky or vague design, as a tree of decisions asked in the right order. Changes no code.
disable-model-invocation: true
argument-hint: "<design or idea>"
---

Interview the owner about this design until the decisions are clear: $ARGUMENTS

Use `/catkit:sharpen` instead for everyday requests.

## How

1. Read the code and documents first. Facts are yours to find (read-only searches by helper agents are fine); decisions are
   the owner's. Read the sections of `${CLAUDE_PLUGIN_ROOT}/references/lenses.md` that apply.
2. Map the decisions as a tree. A **round** asks every decision whose prerequisites are settled, numbered, **each with your
   recommended answer, worded so "yes" accepts it**. A question that depends on another open one waits.
3. **Rounds:** keep asking until every decision is settled. "wrap up" stops now.
4. Before each round, restate what is settled, so nothing is asked twice. Challenge answers that contradict the code or the
   recorded decisions.
5. Stop when the tree is done, the limit is reached, the owner says "wrap up", or only a prototype can answer (say which).

## Result

A table of decisions (question, answer, decided by the owner or assumed), the open questions, the risks, and proposed entries
for the decision log. Write them into the plan or the log **only after the owner says yes**. No code, no commits.
