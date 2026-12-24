---
name: quality-lenses
description: Load FIRST, before searching code or answering, whenever the user asks to build, add, change or plan anything users will touch, in any project, new or existing. Covers apps, pages, buttons, forms, screens, dashboards, payments, signups, deletes, bots, agents, automations, APIs, backends, databases, sync, multi-user or co-editing features, prototypes and architecture. Runs 15 lenses on their plain words, lists "Qualities I am applying" (optimistic UI, idempotency, webhook signatures, concurrency control and any other term), gets their yes, proves each quality with a test or measurement before handover, and grows their glossary. Triggers on "build", "add a ... button/page/feature", "make", "create", "set up the backend", "prototype", "design the screen", "plan the architecture", "two people edit", "let people pay", "/quality-lenses", or "what does this term mean". Skip only for typos, renames, content writing and pure questions.
---

# Quality lenses

The user describes what they want in plain words. This skill turns that into the named qualities an experienced team would build in, gets their yes, and proves each one before handover. They never have to know the words. They learn them by seeing them on their own work.

Built from two ideas: poteto's "learn new words. you can only ask for what you can imagine" (https://x.com/poteto/status/2128224903812006072) and Matt Pocock's prompt "How do we make this change fully verifiable?" (https://x.com/mattpocockuk/status/2118313863917564136). Name the quality, then prove it.

## The 5 steps

### 1. Read the glossary first

The user's glossary lives at `~/.claude/quality-lenses/glossary.md`, outside the skill folder, so updating the skill never wipes what it has learned. If that file does not exist yet, copy `glossary.md` (next to this file, the seed) there first. Read it. Terms with a filled "Used on" need no explanation. Terms with an empty "Used on" get one plain line the first time. Check every "Watch:" note before naming.

### 2. Name: run the 15 lenses

Read `references/lenses.md`. Ask every lens question about this build. Take the situation from their words (who uses it, what can go wrong, how it should feel). If one of those three is missing and changes the answer, ask one short question. Otherwise assume and say so.

- Pick terms from ANY field, not only the glossary. The glossary is memory, not a limit.
- **The failure test (blocks padding):** keep a quality only if you can name the concrete failure it prevents in THIS request ("a double tap charges twice"). No concrete failure, drop it. The lenses are for thinking, not for listing. Observability, accessibility audits, tenant isolation, rate limiting or audit logs on a small feature are padding unless the request creates that risk.
- Size: 3 to 6 for a feature, 5 to 8 for a small app, up to 12 for a whole product. Merge related ones. A blind test graded longer lists as overengineered and less readable (`evals/RESULTS.md`).
- Never apply a pattern because it is listed. Scale, risk and the real requirement decide.
- Run the domain checks in `references/lenses.md` when the build touches money, personal data, AI agents or real-time collaboration. These are the misses the blind test found.
- Also name what you deliberately are NOT doing and why ("no optimistic UI on Delete: it is permanent").

### 3. Plan: show "Qualities I am applying"

Put this at the top of the plan, before any code. Keep the whole block readable in under a minute:

```
What I will build: <2 lines in plain words>

Assumed: <facts I filled in, so they can correct them>

Qualities I am applying
1. <Plain outcome they care about> (<term>). <One short line on how, only if needed>.
2. ...

Not doing: <plain outcome or term>, because <reason>.

Question (only if it changes the design): <one question>
```

Rules for the block:
1. **Outcome first, term in brackets.** "Nobody gets charged twice (idempotency)", never "Idempotency on order creation endpoint".
2. Each quality line is 20 words or less. No tech stack names, endpoints or file names in this block: they go in the build section below it.
3. The proof for each quality goes in the handover table, not here. In the plan, one closing line is enough: "Each of these gets a test before I hand it over."
4. A new term (empty "Used on" in the glossary) gets its plain meaning through the outcome line. No separate definitions.

Wait for their yes (or their edits) unless they said to go ahead without asking.

### 4. Build, then prove

Read `references/proofs.md`. Every quality gets a proof that runs before handover: a test, a measurement, a screenshot or a short recording of the product being used like a user would. Ask yourself Matt Pocock's question: "How do we make this change fully verifiable?"

Handover shows a proof table:

| Quality | Proof | Result |
|---|---|---|
| Optimistic UI on like | Network cut in the test, like rolled back with a message | Pass |

Anything not proven is marked "Not proven" with the reason. Never "should work".

### 5. Learn: grow the glossary

For each term used that is not in the user's glossary (`~/.claude/quality-lenses/glossary.md`), add one row in the right category: term, plain meaning, use when, do not use when, used on. For every term applied in this build, add the project and the date to its "Used on" cell. If a quality failed its proof, add a "Watch" line under that term so the next build checks it first.

## When they ask what a word means

Answer in 5 short lines: what problem it solves, what a bad version looks like, what an excellent version looks like, when to avoid it, and where in their current project it would help most. Use the glossary row and an example from their own projects if one exists. Add it to the glossary if missing.

## Anti-patterns

- ❌ A wall of 20 buzzwords in the plan. ✅ The 3-8 that change this build, each with a reason.
- ❌ "Uses best practices for performance." ✅ "Virtualized list: 5,000 rows scroll at 60 fps. Proof: performance trace."
- ❌ Naming a quality and never checking it. ✅ Every named quality has a proof row.
- ❌ Jargon in the reason ("for linearizability"). ✅ "So two people editing never see different totals."
- ❌ Asking them which term to use. ✅ Decide, explain, let them say yes or no.
- ❌ Running the full plan for a one-line fix or a typo. ✅ Skip the skill for changes with no quality at stake.

## Quality checklist (before handover)

1. Glossary read before naming.
2. All 15 lenses asked, only the relevant ones listed.
3. Every listed quality has a plain reason and a proof.
4. Proof table in the handover, nothing marked pass without running it.
5. New terms and "Used on" dates added to `~/.claude/quality-lenses/glossary.md`.

## Limitations

- Proofs need a runnable project. For a plan or a design doc with no code, list the proof each quality will need and mark them "Not built yet".
- Lens coverage is as good as the frameworks in `references/lenses.md`. When a domain is not covered (payments, games, hardware), say so and name that domain's own standard.
