---
name: contract-risk-review
description: Prepare a construction contract or subcontract for legal review — the clauses to read closely, where risk shifts from the standard form, notices and time bars, payment, change, delay, termination and disputes — and the specific questions to put to the lawyer, without giving legal advice. Use when a contractor, subcontractor or consultant has a contract, subcontract, amendments or a schedule of amendments to review, asks "what's risky in this contract?", or is preparing for negotiation or signing.
license: CC BY 4.0
section: Contracts and commercial
tags: contracts, risk, commercial
updated: 2026-12-07
source: construction-prompts/prompts/09-contracts-and-commercial/01-contract-risk-review.md
---

# Contract risk review preparation

A contract or subcontract is on your desk and you want the risk topics organised before it goes to your
lawyer, so the expensive hours are spent on judgement rather than on reading out loud.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never state what a clause says unless the user has given you its text.

- **The contract** — Type and form (a standard form with amendments, or bespoke), and the parties.
- **Clauses of concern** — The clauses, or the text, that already worry the user.
- **Scope and price** — Lump sum, remeasure, cost plus, guaranteed maximum price; what is included.
- **Time** — Completion dates, sectional completion, liquidated damages and caps.
- **Payment and security** — Payment terms, retention, bonds, guarantees, pay-when-paid.
- **Standard position** — The unamended standard form, or the company's usual position, to compare against.

## Instructions

1. Build the review agenda:
   1. The clauses to read carefully, with the question each one raises.
   2. Where the contract shifts risk away from the standard form or the company's usual position, and onto
      the user.
   3. The provisions to understand before signing: notices and time bars, payment conditions, delay and
      change mechanisms, liquidated damages and caps, design responsibility, insurance and indemnities,
      termination, and dispute resolution.
   4. The five questions for the lawyer, each tied to a specific clause.
2. Build a notice calendar from the notice provisions: the event, the time limit, the form, who sends
   it, and to whom. Mark each as "from the contract text" or `[confirm in the contract]`.
3. Do not state what the law says or whether a clause is enforceable. Give structure and questions, not
   conclusions.
4. Treat every clause reference as unverified unless it came from text the user supplied.

## What good output looks like

- Produces a genuinely structured agenda — notices, time bars, payment, change, termination — rather
  than a summary of the contract.
- Sends specific questions with clause references to the lawyer, which is a better use of them.
- Declines to give legal conclusions, which is the correct boundary.

## Follow-ups

- "Rewrite this as a one-page summary for the directors explaining the top three risks."
- "What questions should we ask the subcontractor about their insurance and bonding?"
- "Turn the notice provisions into a calendar of dates and owners for the job."

## Worked example

[examples/amended-subcontract.md](examples/amended-subcontract.md) — a heavily amended mechanical
subcontract.

## Guardrails

Contracts are legal documents and only your lawyer's advice governs. Never paste contracts under
negotiation into a consumer tier tool, check confidentiality obligations in the underlying
agreement, and treat every clause reference produced as unverified until a person has found it in
the document.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
