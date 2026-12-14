---
name: brainstorm
description: "Align: use when a person wants to think an idea through with the agent and keep the discussion. Produces a board in aiview with the decisions, diagrams and findings. Not for several agents (brainswarm) or a plan."
---

**The discussion lives in one board from the first question, never in chat**: `YYYY-MM-DD-<topic>.brainstorm.md` through the `aiview` skill, kind `brainstorm`, tag and group the topic. A resuming session reads the board before asking anything again.

**A board is mostly pictures**: the interview's *Show, then ask* runs at every question, so its diagrams and sketches carry the discussion and the text only what they cannot.

**Run the `interview` skill**, writing each answer into the board as it lands. A swarm of seats on it is the `brainswarm` skill, on this board.

**The board, in this order:**

- **Human part**, as the `aiview` skill's `references/human-part.md` says, refreshed at each settled decision.
- **Strategy**, a brainswarm only.
- **Decisions**: the rows of the `interview` skill's `references/decisions.md`, plus `Log` (the entry, `Q7`); the `experiments` option is its first row.
- **Context being built on.**
- **Diagrams and sketches**, drawn during the questions, each beside the decision it served.
- **What ran**: the recipes the experiments hand back.
- **Interview log**, or a brainswarm's log on a brainswarm board, last: per question, verbatim, the options, the recommendation, the answer as given.

**No code in the repository for the thing discussed.** **Close** on what is agreed and what is open.
