---
name: brainswarm
description: "Align: use when a person wants several agents in set roles to work a topic together: a brainstorm, debate, council, red team, editorial or the project's own protocol. Produces the run's record in aiview."
---

**A brainswarm**: seats in set roles work a topic on the board under one protocol, without touching the repository. This skill says what a brainswarm adds; proposing and handing off are the `propose-run` skill's, running it the `orchestrate` skill's, and what its orchestrator does is `references/orchestrator.md`.

## The person's session

- **Propose it through the `propose-run` skill**, on the closest protocol that runs on a brainswarm (brainstorm, debate, council, red team, editorial, or the project's own); the person adjusts phases, seats and roles.
- **Two documents, through the `aiview` skill, in the topic's group**: a **record** per run (each phase's work, then what came out) and a **dossier** kept across the topic's runs when it will run again (without one, its parts open the record); the protocol's `documents.md` says their shape.
- **Interview the person first** (the `interview` skill): their ask split into its demands, each gap one question, written into the dossier. Their answers bind; your proposals may be overturned. A fact they confirm goes into the evidence on their yes.
- **The strategy** is the dossier's (or the record's) `field: value` table, the charter of this run:

| Field | Content | Default |
|---|---|---|
| protocol | the example or template, and its changes with reasons | from the ask |
| phases | each phase as this run runs it, in full when it departs from the example | the example's |
| loop | `until <goal> · cap <n>`, `<n>`, or `unbounded` | the protocol's |
| questions | what the seats work | 1 to 3 |
| seats | id, role prompt in full, effort, `on` | the protocol's, Opus at `medium` |
| evidence | what a seat may read: `codebase` (read-only, conventions file first), `documents`, `web`, `connected` (named MCP sources only), `given`, `none`; every claim cites its source | `codebase, documents` |
| criteria | what a good result is, what is ruled out | from the ask |
| budget | wall time; a phase's share spent ends it | 30 minutes |
| keep | save the setup as the project's `protocol-<name>` skill: `no`, `after` or `now` | `after` for a custom or recurring one |

- **Explain `keep` once the strategy is settled**: the setup saved in the project's skills so the next run starts from it, written only on their yes.
- **Hand it off**; the run goes to its end within the charter's `authority:` and the person reads the result.
- **After the close**: the person decides on the result through the `interview` skill, their words go into the dossier's feedback, dated; on `keep` (`after`, or a setup worth reusing) offer the project skill once (the `orchestrate` skill's `references/protocols/new-protocol.md`). Nothing they keep is replaced without their yes.
