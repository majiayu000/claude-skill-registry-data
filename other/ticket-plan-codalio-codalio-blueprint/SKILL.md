---
name: ticket-plan
description: Use when the user wants work planned as tickets before anyone builds it — e.g. "turn my PRD into tickets", "plan this feature", "write a ticket for this change", "review this implementation idea before we build it", "what would this change affect". Writes reviewed tickets, with acceptance criteria, an implementation plan, before/after diagrams and mock-ups where the UI changes, into one markdown plan file in the repo that a coding agent can build from.
---

# Ticket Plan

## Overview

Turn a PRD, or one request, into tickets a coding agent can build without
coming back with questions, and that the product owner can sign off on. All
tickets live in one markdown plan file in the repo. That file is the source
of truth: the person and the agent read the same thing, and any development
workflow can take a ticket from it.

The value is in what happens before the code: every ticket points back to
the part of the PRD it builds, any draft approach gets attacked before
anyone builds it, and a non-technical owner can read the result.

This skill plans. It doesn't write code, and it stops once the plan file is
written and reviewed.

**Announce at start:** "I'm using the ticket-plan skill to plan this as tickets."

## Two ways in

- **From the PRD.** The user wants the PRD turned into tickets. Plan the
  user stories in the PRD's current scope (its MVP, "Now" or first phase)
  unless the user names other stories. If the PRD has no scope split, ask
  which stories to plan. Requirements that aren't user stories (storage,
  security, hosting, limits) become their own tickets only when a planned
  story needs them, linked to the PRD section that states them.
- **From a request.** The user describes one feature or change, sometimes
  with a draft of how to build it. Write one ticket, or a few if the request
  is too big for one.

In both, order the tickets so that each depends only on tickets before it.
If the work needs something the user didn't ask for (a story the PRD puts
later, or a missing piece such as a way to cancel), add it as its own ticket
and say in its Why that it was added because another ticket needs it. List
those added tickets in the summary at the end, so the user can drop them.

## Questions

Ask before guessing, but ask once. Collect questions as you work through
steps 1 to 6, then ask them all in one round (step 7), before planning or
drawing anything that depends on the answers. Give 2 to 4 options for each, with your recommendation first, and
use the host's question prompt if it has one. Typical reasons to ask: which
part of the PRD to plan, a vague goal, two readings that lead to different
plans, a conflict between the PRD and the request, a decision that belongs
to the product owner (scope, wording, who it is for), and the mock-up
audience question in `references/ui-mockups.md`. Don't ask what the PRD,
the plan file or the code already answers.

A question that only comes up later goes under the ticket's Open questions
with your recommendation. If no one can answer (an unattended run), don't
wait: go on with your recommended option, and record each choice under Open
questions as `Assumed: ...`.
A ticket built on an assumed product owner's decision (scope, wording, who
it is for, cost, a PRD change or a paid service) is `Blocked`. One built on
any other assumption stays `To do`. One decision can block several tickets;
mark each of them.

## Process Flow

1. **Find the PRD.** Look in `docs/prd/` in the user's project. Use the one
   PRD there, or the one the user named; ask only if there are several. If
   the user keeps their PRD in a tool or server the agent is connected to,
   read it from there, asking for only the sections you need. No PRD at all:
   say the tickets will have nothing to be checked against, and offer to
   write one first (the prd-builder skill does this) or to go on from the
   request alone, with every ticket marked `PRD: none`. Never make up PRD
   content.
2. **Find the plan file and any existing ticket.** Look for
   `docs/plan/*-plan.md`, and in the user's issue tracker if they keep one
   and the agent can read it (no tracker: skip it). Search by title and key
   words for a ticket that already covers this work. Several close matches:
   ask which. For one close match, say which it is, and look at its status:
   - `To do` or `Blocked`: update that ticket.
   - `In progress`, `In review`, `Done` or `Dropped`: leave it as it is. If
     the request changes or adds to what it covers, write a new ticket (see
     "Updating a ticket" in `references/plan-file.md`). If nothing changes,
     don't write a second one. The exception is a `Dropped` ticket, which was
     never built: if the request asks for that work again, write a new ticket.
3. **Read the code**, when the project has code. Find the files, routes and
   components the work touches. Follow the project's own instructions for
   agents (`AGENTS.md`, `CLAUDE.md` or similar) and the patterns the code
   already uses. A new project with no code skips this step and step 4.
4. **Pathways.** List every existing way a user reaches what changes:
   routes, menu items, links, dialogs, emails, redirects, scheduled jobs and
   API clients. Search route names, component names and visible text to
   find them. In the ticket, list the ones that are *affected* or *need a
   decision*, with a reason, and give only the number of unaffected ones.
5. **Attack the draft.** A draft is an approach someone proposed for this
   work: in the request, in an existing ticket or in a comment. Code that
   already exists isn't a draft unless the user asks you to review it.
   Assume the draft is wrong and try to prove it. Check it against the PRD,
   the real code, edge cases, permissions, data migration and rollback,
   missing tests, costs and limits, and the patterns the code already uses.
   Rank each finding Blocker, Major or Minor. Say briefly what is solid too,
   so the owner knows what to keep. A finding goes on the ticket whose work
   it affects; one about the draft as a whole goes on the ticket that builds
   the drafted feature, and the others point to it. A defect you find in
   existing code that the work touches goes in this section too. No draft
   and no defect: leave the section out.
6. **Check against the PRD.** If the work contradicts the PRD, or needs it
   to say something new (including wording the user asks to change), don't
   edit the PRD. Note the PRD section, the wording you suggest and which way
   you recommend, ask about it in step 7, and put it under the ticket's Open
   questions.
7. **Ask your questions** (see Questions).
8. **Plan.** Ordered steps, the files each step changes, the tests that
   prove it works, and how to roll it out and back, including any setting
   it needs. Say what you kept, changed or dropped from the draft, and why.
   Keep each ticket small enough for an agent to build and a person to
   review in one sitting; split it if not. If one ticket must not ship
   without another, say so in both rollouts.
9. **Before and after diagrams**, when a user flow or a data flow changes.
   Mermaid, one before and one after, each under about 12 nodes.
10. **Mock-ups**, only when what people see or read changes: screens, and
    also emails and other messages. Read `references/ui-mockups.md` first
    (before step 7, for its audience question) and follow it.
11. **Write the plan file.** Add or update each ticket with the template in
    `references/plan-file.md`, and keep the index at the top in step with
    the tickets. New tickets start as `To do`, or `Blocked` when they can't
    be built until someone decides something or approves a PRD change. Write
    each ticket as long as its risk needs: a small, clear change needs
    little more than Why, Done when, Plan and Tests, and its mock-up only
    the frames and checks that change.
12. **Copy to a tracker, only if asked.** If the user wants the tickets in
    Jira, GitHub Issues, Linear or similar, and the agent has access, create
    them there with the same text and put each link in the ticket's
    `Tracker` field. The plan file stays the source of truth. Never copy
    tickets anywhere without being asked.
13. **Self-review.** Every ticket names the PRD section it builds, or says
    `PRD: none`. Every "Done when" line is something a test or a person can
    check. Every claim about the code cites a file path. Anything you could
    not confirm sits under Open questions, not in the plan as fact. Fix what fails in the plan file.
14. **User review gate.** Point the user to the plan file and any mock-ups,
    with a short summary: the tickets, any you added, and the decisions
    waiting on them. Ask them to review before anyone builds from it, and
    apply what they change. In an unattended run, stop here and say the plan
    is waiting for review.

## After the plan

Building is the job of the user's development workflow: the one their coding
agent ships with, or one they already trust. A typical next prompt is
"Build T-003 from `docs/plan/<project>-plan.md`". A `Blocked` ticket isn't
built until the decision is made and it is set to `To do`, and neither is a
ticket that depends on it. Whoever builds a ticket moves its status to
`In progress` and then `In review`. A person moves it to `Done` after
reviewing the result.

## What this skill may change

The plan file, and mock-up files under `docs/plan/mockups/`. Nothing else:
no code, no PRD, and no tickets in a tracker unless the user asked for them.
