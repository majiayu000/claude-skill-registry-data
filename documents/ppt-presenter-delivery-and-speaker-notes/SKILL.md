---
name: ppt-presenter-delivery-and-speaker-notes
description: PowerPoint Presenter View, Speaker Notes, 5s hooks, shortcuts, ARCS, Rehearse Timings.
---

# Presenter Delivery & Speaker Notes

High-impact live delivery aligned with bespoke `blueprint.json` narrative pacing: **4-step prep**, **`5×5` rule**, **5-Second Silence + 5 Hooks**, Presenter View shortcuts, and **ARCS** workshop pacing.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`16` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --mode live --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## When to Use
- Drafting punchy Speaker Notes, opening hooks, and run-of-show pacing (`15-min + 5-min Q&A`) directly synced to each slide's `blueprint.json` `action_title`, `content_metaphor`, and `mode` (`live` | `preread` | `kiosk`).
- Configuring dual-monitor Presenter View, single-screen Zoom `Window` backup, Gamma Presenter Spotlight, Rehearse Timings, or kiosks.

## Core Rules & Guards
- **Opening Hook:** **`<= 25 words`**, preceded by `[5s SILENCE]`, placed **before** self-introduction (never *"My name is X..."* openers).
- **Spoken cue notes:** 1-line bridge from prior slide + `2–4` punchy cues (`[PAUSE 5s]`, `[CLICK → Q3]`, `[ASK ROOM]`) — never verbatim paragraphs; isolate English acronyms & `<N>+Enter` jumps in BiDi notes.
- **Timing & shortcuts:** Leave **`10–20%`** pacing/Q&A buffer; master Pen/Laser, `B`/`W` blackout, `<N>+Enter` appendix jumps.
- **Verify:** Timing sum `<=` slot, test `Slide Show > Use Presenter View` (or Zoom backup) + ink-discard preference, and confirm deck passes `anti_template_gate.py` + `office/validate.py --strict`.

## Full Reference
- [delivery-hooks-and-presenter-view.md](./references/delivery-hooks-and-presenter-view.md) — 5 hooks, shortcuts, ARCS, Gamma mode & archived skill guide.
