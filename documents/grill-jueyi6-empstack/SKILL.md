---
name: grill
description: Interview the user until every open decision is settled.
disable-model-invocation: true
---

# Grill

Interview the user until you reach a shared understanding. Facts are your job: look up or run anything the repo or tools can answer. Decisions are the user's: put each to them and wait.

When the user describes in everyday words something in a field with its own terms, offer `../reframe/SKILL.md` first, and grill in the terms it teaches.

1. In a repo, read its glossary: the one `docs/agents/domain.md` names, else `GLOSSARY.md` or the one `GLOSSARY-MAP.md` names for this area.
2. Keep a **decision list**: each decision and the decisions it waits on. The **ready questions** are those whose prerequisites are settled.
3. Settle the facts the ready questions rest on yourself. A fact needs a wide search → one read-only `Explore` agent whose brief carries `Switch: explorer`.
4. Ask up to five ready questions, the ones that block the most first. A question that depends on another one in this round waits for a later round. Number each question, give your recommended answer, and word it so "yes" accepts your recommendation. Then wait.

   ```
   ❓ **Q1** - **<question title>**: <question body, with choices where they help>

   ➡️ <your recommended answer>

   ---

   ❓ **Q2** - ...
   ```

5. Hold the answers to the repo's language and code. Call out a term used against its glossary definition, and check what the user says about the code against the code.
   - A term is resolved or a decision is hard to reverse → read `../domain-modeling/SKILL.md` and record it.
6. Repeat until no ready question is left and nothing is silently assumed.
7. List the settled decisions in one block, and wait for the user's yes before acting on them.
