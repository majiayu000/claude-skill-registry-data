---
name: drawing-revision-check
description: Check a drawing issue or drawing set against the drawing register — title block details, revision letters and dates, revision clouds against the revision description, superseded sheets, missing or extra sheets, and status (for construction, for information, preliminary) — and list what changed and what to query. Use when a contractor, estimator or document controller receives a new drawing issue, transmittal or tender set, needs to update the drawing register, or asks "what changed in this revision?" or "are we building from the latest drawings?".
license: CC BY 4.0
section: Quality, documents and closeout
tags: drawings, revisions, document-control
updated: 2026-12-07
source: original (construction-agent-skills)
---

# Drawing revision and title block check

A new drawing issue has arrived and you need to reconcile it against the register, catch superseded
sheets and query revisions that are not explained. Before it goes to site, someone has to confirm that it
is complete, that the revisions are what the transmittal says, and that nobody is still building from the
old sheet.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The issue** — The drawings (PDFs), the transmittal, or a list of sheet numbers, titles, revisions and
  status.
- **The current register** — The latest drawing register or the previous issue, to compare against.
- **The project's conventions** — Numbering, revision codes (P1, C1, A, B...) and status codes
  (for construction, for information, preliminary, for tender).

## Instructions

1. If PDFs are available, read each sheet's title block: number, title, revision, date, status, and the
   revision history table. Report any sheet where the title block could not be read rather than guessing.
2. Compare the issue against the register:
   - sheets with a new revision;
   - sheets in the register but not in the issue (missing, or withdrawn?);
   - sheets in the issue but not in the register (new);
   - sheets issued at the same revision as before (re-issued with no change, or a change without a new
     revision letter?);
   - revisions that go backwards or skip.
3. Check each sheet's title block for internal consistency: the revision in the title block matches the
   latest line of the revision table; the date is not earlier than the previous revision; the status allows
   construction where the work is about to be built.
4. For each new revision, report what the revision description says changed, and whether revision clouds
   are present. A new revision with no cloud and a vague description ("general update") needs a query.
5. Produce: the updated register rows, a list of superseded sheets to withdraw from site, and the queries
   to the design team.

## What good output looks like

- Every sheet is reconciled: new, revised, unchanged, missing or unexpected.
- Sheets that are not for construction are flagged before they reach the site.
- Vague revisions are queried, because "general update" is where unpriced changes hide.

## Follow-ups

- "Draft the transmittal query to the architect for the items we could not reconcile."
- "Which changes in this issue could affect cost or programme? List them for the commercial team."
- "Write the site notice withdrawing the superseded sheets."

## Worked example

[examples/architectural-issue-12.md](examples/architectural-issue-12.md) — reconciling an architectural
drawing issue against the register.

## Guardrails

Document control is a quality requirement, and building from a superseded drawing is a common, costly
error. The person responsible for document control checks the result against the drawings themselves.
Changes found in a revision may be variations: the commercial team decides.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
