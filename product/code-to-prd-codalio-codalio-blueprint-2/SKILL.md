---
name: code-to-prd
description: Use when the user wants a PRD reconstructed from an existing codebase rather than a new idea — e.g. "write a PRD from this codebase", "document what this app already does as a PRD", "reverse-engineer a PRD for this project", "we never wrote a PRD, can you make one from the code" — or wants an existing PRD or README checked against the code — e.g. "is our PRD still accurate", "has the code drifted from the spec", "does the README match what the app does". The reverse direction of prd-builder — starts from code, not from a described idea.
---

# Code to PRD

## Overview

Reconstruct a PRD-style document from an existing codebase instead of a
described idea — for a project that shipped without one, or needs its
requirements documented after the fact. Everything in the output is inferred
from what the code actually does; anything that can't be inferred is flagged
as an assumption or open question, never guessed silently.

**Announce at start:** "I'm using the code-to-prd skill to reconstruct a PRD from your codebase."
(In update mode: "I'm using the code-to-prd skill to compare your PRD with the code.")

## Which Mode

Check once, before step 1: is there already a PRD for this project
(`docs/prd/`, or one the user names), or did the user ask to check a PRD or
README against the code?

- **No existing PRD, and no check asked for → write mode.** Follow the
  Process Flow below.
- **An existing PRD, or the user asked for a check → update mode.** Follow
  §Update Mode instead. Don't write a fresh PRD over one someone already
  wrote: it would throw away the decisions in it that the code can't show.

## Process Flow

1. **Explore the codebase.** Read enough to ground every section below in
   real code: entry points, routes/API surface, data model/schema, UI flows
   if present, README and any existing docs. Don't infer from naming alone —
   confirm behavior against the actual implementation.
2. **Infer the target user and problem.** From what the code lets a user do
   and how it's structured (auth model, roles, domain language in the code),
   infer who this is built for and what problem it solves. Mark this
   inferred, not confirmed — it belongs in step 8's assumptions unless the
   user confirms it.
3. **Infer user stories.** Derive 5-10 "As a [user], I want [capability] so
   that [benefit]" stories from what the code actually implements — each
   should map to a real feature/route/flow found in step 1, not a guess
   about what the product "should" do.
4. **Infer current scope.** What's actually built and working today reads as
   the current MVP scope. Note anything that looks unfinished, feature-
   flagged off, or stubbed — that's a signal, not necessarily "in scope."
5. **Infer acceptance criteria from the code.** For each story in the
   current scope, write 2-4 "When [situation], [what happens]" criteria, in
   the prd-builder format, from what the code enforces: validations and
   required fields, error handling and the messages users see, permission
   and ownership checks, and existing tests. Cite the file behind each one.
   Where the code doesn't decide a case (an empty state, a wrong input, an
   unauthorized user), don't invent the behaviour: list it in Open
   Questions as an unanswered edge case. A criterion is what the code does
   today, which may not be what anyone intended, so the user confirms these
   in step 11.
6. **Leave non-requirements to the user.** Code can show what wasn't built,
   but not what was ruled out on purpose. Don't fill the Non-requirements
   section from what's missing. Put each likely candidate in Open Questions
   instead, as a question ("No offline support or sync code exists: is
   offline use out of scope?"), and leave the section reading "Not yet
   confirmed: see Open Questions" until the user answers.
7. **Architecture overview.** Core entities and their relationships as they
   actually exist in the code/schema — this section can be higher-confidence
   than the others since it's read directly from the implementation.
8. **Flag gaps explicitly.** Anything about intent, target user, or "why"
   that the code can't answer goes in Open Questions, not into a confident-
   sounding sentence. Never present an inference as a confirmed fact.
9. **Write the doc** to `docs/prd/YYYY-MM-DD-<project-slug>-prd.md` in the
   user's project, using the same output template as `prd-builder` (see
   `../prd-builder/references/lens-prompts.md` §Output Template) so
   reconstructed and freshly-written PRDs look the same — but prefix the
   summary with a note that this was reconstructed from code on `<date>`,
   not authored from a described idea.
10. **Self-review.** Check every user story traces to real code found in
    step 1, every acceptance criterion cites the code that enforces it,
    the Non-requirements section holds nothing the user hasn't confirmed,
    and every inference not directly confirmed by code is either in Open
    Questions or clearly marked as an assumption.
11. **User review gate.** Point the user to the file, ask them to confirm or
    correct the inferences before treating it as final — this doc is a
    starting point for a conversation, not a finished spec. Wait for their
    response.

## Update Mode

Compares a written PRD (or a README) with what the code does today, and
labels each difference so the user can decide which side to change. A spec
and its code drift apart over time; the point is to find where, and to keep
the decisions written in the spec from being lost when the code moved on.

1. **Read the document end to end**, then explore the code as in step 1
   of the Process Flow. For a PRD, list every claim it makes about
   behaviour: each user story, acceptance criterion, Now item,
   non-requirement and data entity. For a README, list every claim a reader
   would act on: setup steps, commands and flags, configuration
   names, listed features, examples.
2. **Check each claim against the code**, and note anything the code does
   that the document doesn't mention.
3. **Label every difference** with one of three labels, and give the
   evidence on both sides (the document's section and the file and line):
   - **Improvement** — the code does more than, or does better than, what
     the document says, in a way that fits its intent. Suggested action:
     update the document.
   - **Drift** — the code no longer does what the document says, or never
     built it, and nothing shows that was a decision. Suggested action: fix
     the code, or record the decision in the document.
   - **Conflict** — the document and the code say different things and
     neither is clearly right, or the document contradicts itself.
     Suggested action: the user decides; list it as a question.

   When unsure between drift and conflict, call it a conflict. Matches
   aren't listed one by one; give their count.
4. **Write the report** to
   `docs/drift/YYYY-MM-DD-<project-slug>-drift-report.md` in the user's
   project (create `docs/drift/` if it doesn't exist). Don't edit the PRD,
   the README or the code: propose the exact edits for each improvement in
   the report, and make them only if the user asks.
5. **Self-review.** Check every difference cites both the document and the
   code, every label fits its definition, and nothing was labeled from file
   or function names alone.
6. **User review gate.** Point the user to the report and ask them to
   decide each conflict before anything is changed.

```markdown
# <Project Name> — PRD Drift Report

> Generated by the code-to-prd skill on <date>. Review and edit before treating this as final.

## 1. What Was Compared (document, its date, the code's commit)
## 2. Summary (claims checked, matches, improvements, drift, conflicts)
## 3. Conflicts — Decisions Needed
## 4. Drift

| Document says | Code does | Evidence | Suggested action |
|---|---|---|---|

## 5. Improvements (with proposed document edits)
## 6. In the Code but Not the Document
## 7. Not Checked / Low Confidence
```

For a README, title it "README Drift Report" and use the same sections.

## Output Template

Reuses the `prd-builder` output template — see
`../prd-builder/references/lens-prompts.md` §Output Template — with the
summary section prefixed to note the doc was reconstructed from code, not
authored from a described idea.
