---
name: pipeline-board
description: Use to draw a static SVG board of which active runs sit on which pipeline stage, at a glance. Not assembly-line (animated factory view and history replay) or the process-dashboard server. Changes nothing.
metadata:
  author: Matt Butler
---

# Pipeline Board

Produce a single `.svg` — the swimlane board that answers "which step
is each task on?" in one glance. The facts are stated by `board.py`
and rendered verbatim; the taste comes from the family design system.
The board is a snapshot: generated on demand, written outside the
repo's tracked tree, never committed.

Two resources document the contract `board.py --svg` implements:

- **`references/board-grammar.md`** — lane geometry, the glyph roster,
  the model's keys, empty/attention states, and the aesthetic
  checklist. Shared visual values defer to
  `references/design-system.md`.
- **`assets/boilerplate.svg`** — the visual reference scaffold:
  theme-aware tokens and a complete four-run sample demonstrating every
  pattern (capture span, progress ring, skip marks, attention strip,
  legend). Never edit the asset itself.

Work these steps in order.

## 1. Generate the board

Run the shipped tool — it lives two directories above this skill's
directory in the same checkout:

    python3 <this skill's directory>/../../tools/board.py [repo root] --svg

(Drop `--svg` for the JSON model, or pass `--out <path.svg>` outside the
repo's tracked tree to choose the destination.) The repo root defaults to
the working directory. With `--svg`, the tool derives run placement from
`protocol.py`, XML-escapes every model string, renders a self-contained
SVG matching `references/board-grammar.md` and `assets/boilerplate.svg`,
and prints its absolute path.

**A nonzero exit means no board.** Print the tool's problem output and
stop — never draw from guessed or remembered state, and never derive a
run's stage or edit SVG coordinates by hand. The tool is the only owner
of placement and rendering.

Done when: the SVG path exists outside the tracked tree, or the failure
has been surfaced and work has stopped.

## 2. Verify and hand over

Confirm the generated file with the shipped checker:

    python3 -I <this skill's directory>/../../tools/svg_check.py <file.svg>

(It checks XML well-formedness, refuses DTD/entities, verifies root
`width`/`height`, duplicate IDs, dangling refs, and external requests.)

Then show the file — open it or hand its path to the user, whichever
the session supports. Regenerate any time by running step 1 again;
the board is disposable by design.

Done when: the check exits 0, the user has the rendered board, and the
repo tree is untouched.
