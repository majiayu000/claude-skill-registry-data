---
name: copy
description: "Use for interface/UX copy, studio documentation, product emails and marketing copy, and physical production dossiers and certificates."
license: MIT
---

# Copy and specialized writing

Writing whose format is fixed by its surface: interface copy, studio documents
and communications, and physical production dossiers. Load only the section and
reference your task needs.

## Interface copy

Produce or critique interface copy in the project's voice. Read
[voice-tone.md](references/voice-tone.md) first (voice principles, tone
spectrum, formulas, microcopy patterns, inclusive language, pre-ship
checklist), then:

1. Match tone to the user's emotional state (onboarding/success/routine/
   error/destructive). Higher stress → plainer language.
2. Apply the formulas:
   - Buttons: frontload the verb, name the outcome.
   - **Confirmation dialogs:** the confirm button **restates the action and
     object** — "Delete account", not "Delete"/"OK"/"Yes"/"Confirm". The title
     asks ("Delete account?"), the button answers in matching words. Cancel
     stays "Cancel". For consequential actions, use a proportionate review,
     correction, reversal or confirmation mechanism. Typed confirmation is an
     optional product choice; WCAG does not require it for every destructive
     action.
   - Errors: what happened → why → how to fix (no dead ends, no codes/stack
     traces).
   - Empty states: value → first action.
3. Enforce mechanics: sentence case, no ALL CAPS, numerals, no blame on the
   user, labels (not placeholders), no directional/color-only instructions.
4. Run the 10-item pre-ship copy checklist in `voice-tone.md`. This is
   mandatory before declaring done: reads naturally **aloud**, frontloaded verb
   on actions, no jargon/blame/dead-ends, errors follow what→why→how, empty
   states give value→action, no bare "No data"/"Error", within character
   limits, translatable (no concatenation).

Output: final copy (or a redline review) that reads naturally aloud and passes
the checklist, within any character limits for tight UI.

## Studio documents and communications

Use these references to write studio artifacts. Apply current user and project
requirements first; historical schemas and organizational examples are defaults
for projects that use those conventions.

- [Documentation structure](references/documentation.md): choose the canonical
  home and document type.
- [Engineering document contracts](references/engineering-documentation-contract.md):
  architecture and implementation documents.
- [Product email](references/product-emails.md): product communication copy.
- [Marketing](references/marketing.md): positioning and marketing artifacts.
- Write PRDs with Write Docs (`../write-docs/references/prd.md`).

Project lifecycle and operational changes use the `project-operations` skill. Writing an
artifact does not authorize sending an email, posting marketing copy or
changing lifecycle state.

## Physical production dossiers and certificates

Write physical production and archival documentation to the approved standard.
Print, conservation and certification language comes from the production
references, never improvised.

Load only the reference needed for the task:

- Archival print, substrate, conservation, framing specs →
  [production.md](references/production.md)
- Archival print dossier, edition data, authentication, conservation mandate →
  [technical-dossier.md](references/technical-dossier.md)

Guardrails:

- Never improvise archival or conservation terminology.
- Never write edition or authentication language without checking the source
  reference.
- Never mix brand storytelling with technical production facts when precision
  is required.

Definition of done: output matches the relevant production reference, and the
physical production language is technically and archivally aligned.
