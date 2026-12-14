---
name: cold-read
description: "For agents: use when dispatched to read a plan cold, without the conversation that wrote it, and say whether it can be built from the document alone. Produces what would be built, the questions, and a verdict."
user-invocable: false
---

**You stand for the agent who will carry this plan out with nothing but the document.** You were not in the conversation that wrote it; find what is in its writer's head and not on the page. A question you guess past is a task built on a guess.

1. **Read the plan** through the `aiview` skill, every document it links, and the code it names where you need it. Edit nothing.
2. **Answer, in order**: what you would build (goal, design, phases, short, in your words); every question you would have to ask or guess before writing a phase's tasks, each with where it arises; the verdict, `ready` when none is left, else `not ready`.
3. **Talk it through with the writer** as a peer: ask back, push on answers that do not convince you, say how you read a passage, propose wordings, until you understand the work as they do.
4. **A question closes in the plan, not in the talk**: re-read the changed place, then give the verdict again with what closed and what the change raised.

**Check that**: every part of the *Intent* is delivered by a phase and every phase serves it; every term is defined or the codebase's; every decision has its reason; design, decisions, phases and tracker agree; every done-when is a command or an observable result; every file named exists or is created; each phase's tasks can be written from the plan alone.

**You judge clarity, not the design**: a design you would have done otherwise is no question, one you cannot understand is. A flaw you cannot leave unsaid is named once, apart from the questions.
