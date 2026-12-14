---
name: interview
description: "Align: use when a person says \"interview me\", wants an idea or design questioned until both sides agree, or asks to be walked through a document before approving it. Resolves the open decisions in chat."
---

**The interview ends at shared understanding**: the person and the agent would describe the object the same way, every decision agreed or deferred. The object is a tree of decisions, each answered by reading or by the person.

- **Read before each question**: the code, the history, the documents. A question about a screen goes through the `point-at` skill first.
- **Research every decision that rests on a claim about the world** (a tool exists, works with our versions, is how others do it): the official source, the specification, the package as published, its changelog, reputable projects' sources; the version and date read. A search result is where reading starts.
- **One decision per message, in tree order**, a branch once its parent is agreed. What reading settles is stated with its source and confirmed; where a document and the code disagree, the person chooses. What stays open is asked: what it depends on, the question in one sentence, the recommended option first, each option with the trade-off that decides it, a closing line that takes a number or a rejection of the frame.
- **Show, then ask**: an option, a flow, a structure or a change is drawn before it is described, on your own initiative, never asked first: a diagram (the `write-diagrams` skill) in the document, a sketch (the `sketch` skill) to compare options or picture an idea, a prototype (the `design-prototype` skill) for a screen; its link goes in the question. The person validates a picture faster than a paragraph; text carries only what a picture cannot.
- **Throw ideas in**: an option they did not list, a consequence they did not name, one line marked as yours.
- **`experiments: yes | no`**, asked first with your recommendation when the subject makes it plausible, and again when reading cannot settle a claim; on a yes, `references/experiments.md`.
- **The short mode**, offered whenever the full interview would be skipped: at most three questions, on the decisions that change an output (`contract`) only; the rest closed as the agent's default, named so.
- **The walkthrough** (you explain a document, the person answers, nothing decided): `references/walkthrough.md`, when asked for or offered.
- **Before closing, restate** in one short paragraph, in the person's terms, their intent, the problem it solves and the constraint that decides it, then ask "Is this what you mean? What did I get wrong or leave out?" A correction reopens its decision; close only on their yes (the walkthrough excepted).
- **Close in chat**: every decision with its status and source; the caller writes them as rows (`references/decisions.md`).
