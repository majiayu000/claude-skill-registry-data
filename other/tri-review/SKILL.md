---
name: tri-review
description: "Three independent reviews of one diff: Claude writes its own findings blind while OpenAI Codex and Google Gemini review the same pinned diff, then every finding is verified, disputes get one rebuttal, and all are merged into one graded report. Lets you pick the Codex and Gemini models first. Use when the user says 'tri review', 'triple review', 'review with all three', 'Claude + Codex + Gemini review', or wants maximum independent coverage before a merge."
---

# Tri review (Claude + Codex + Gemini)

Three models review the same change without seeing each other's findings.
What several find is probably real; what one finds shows where to look by
hand.

## Before step 0: read the shared files

Only this file is loaded for you. `<shared dir>` is the absolute path of
`<this skill's base directory>/../../crosscheck-shared`; write it out in full in every
command, because commands run from the target repo. If
`../../crosscheck-shared/gate.md` is missing, stop: the install is incomplete (README,
"Install"). Read these in full now; their rules are part of this skill:

- `<shared dir>/gate.md`
- `<shared dir>/options.md`
- `<shared dir>/run.md`
- `<shared dir>/codex.md`
- `<shared dir>/gemini.md`
- `<shared dir>/egress.md`
- `<shared dir>/tiers.md`
- `<shared dir>/reviewing.md`

Installed as a plugin, the other skills named here are
`/crosscheck:<name>`; as plain copies, `/<name>`.

## Run it

Follow `reviewing.md` from step 0 to step 7, including the parts marked **tri
only**. For this skill:

- **Legs:** Claude (blind findings, checking, merge), Codex (the built-in
  review and every prompted pass), Gemini (the baseline review, and the
  operations pass when it applies). The walkthrough and the plan trace run on
  Codex alone, to spare Gemini's quota.
- **Menu:** both questions.
- **Tags:** `[all]`, `[claude+codex]`, `[claude+gemini]`, `[codex+gemini]`,
  `[claude]`, `[codex]`, `[gemini]`, `[disputed]`.
- **An outside model missing:** the result is a two-model review, and is
  called that.

`standing-risks.example.md` beside this file is a starter list to copy and
edit. It is never in force by itself (egress.md, "Standing risks").
