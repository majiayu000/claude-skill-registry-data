---
name: dual-review
description: "Two independent reviews of one diff: Claude writes its own findings blind while OpenAI Codex reviews the same pinned diff, then every finding is verified, disputes get one rebuttal, and both are merged into one graded report. Lets you pick the Codex model first. Use when the user says 'dual review', 'review with both', 'Claude + ChatGPT review', or wants two independent reviewers before a merge."
---

# Dual review (Claude + Codex)

Two models review the same change without seeing each other's findings. What
both find is probably real; what one finds shows where to look by hand.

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
- `<shared dir>/egress.md`
- `<shared dir>/tiers.md`
- `<shared dir>/reviewing.md`

Installed as a plugin, the other skills named here are
`/crosscheck:<name>`; as plain copies, `/<name>`.

## Run it

Follow `reviewing.md` from step 0 to step 7, without the parts marked **tri
only**. For this skill:

- **Legs:** Claude (blind findings, checking, merge) and Codex (the built-in
  review and every prompted pass). Work goes to OpenAI only.
- **Menu:** the Codex question only.
- **Tags:** `[both]`, `[claude]`, `[codex]`, `[disputed]`.
- **No valid Codex pass at all:** the result is a Claude-only review, and is
  called that.
- **High stakes** (tiers.md): offer /tri-review before starting. One outside
  model gives agreement across one pair only.
