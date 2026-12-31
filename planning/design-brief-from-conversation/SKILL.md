---
name: design-brief-from-conversation
description: Turn notes or a transcript from a client meeting into a one-page design brief — the client's goals in their words, accommodation, constraints, decisions taken and deferred, and the open questions — with every inference marked for confirmation. Use when an architect or designer has meeting notes, a call transcript or a client conversation and asks for a brief, a project brief, a client requirements summary, or a write-up to send back to the client for confirmation.
license: CC BY 4.0
section: Architecture and design
tags: brief, client, architecture
updated: 2026-12-07
source: construction-prompts/prompts/03-architecture-and-design/01-design-brief-from-conversation.md
---

# Design brief from a client conversation

You have come out of a client meeting with scattered notes and need a written brief that the client can
confirm or correct before design work starts.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never add a requirement the client did not state.

- **The notes** — Your meeting notes, a transcript or a voice-note summary, as raw as they are.
- **Project and client** — What type of project, and who is the client organisation?
- **Site** — What you know about the site and its planning context.
- **Budget signals** — Anything said about money, even indirectly.
- **Programme signals** — Anything said about dates, occupancy or funding deadlines.

## Instructions

1. Read the notes and sort every statement into: something the client said, something the user
   inferred, and something nobody has decided yet.
2. Write the brief, on one page, with these sections:
   1. What the client is trying to achieve, in their words rather than ours.
   2. Accommodation and area requirements, with anything unresolved marked as open.
   3. Constraints you know about: site, planning, budget, programme.
   4. Decisions taken, decisions deferred, and who owns each.
   5. The three questions that most need an answer before design starts.
3. Mark anything inferred rather than heard with `[to confirm]`.
4. Note anything that projects of this type usually need to discuss but the notes do not mention,
   as a short list below the brief, not inside it.

## What good output looks like

- Separates what the client said from what you assumed, with the assumptions labelled.
- Puts the open questions early enough that they can be answered before design work.
- Reads like something a client can edit in the margin, which is the point of sending it.

## Follow-ups

- "Turn the [to confirm] items into a numbered list of questions for the client email."
- "Rewrite section one so it could be pasted into a fee proposal without further editing."
- "What did the client not talk about that projects like this always need to discuss?"

## Worked example

[examples/community-library.md](examples/community-library.md) — a library extension, from rough notes.

## Guardrails

Check anything client-confidential before pasting, and do not let a generated brief become the
record of an agreement. The client confirms the brief in writing; the model only arranged what you
already heard.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
