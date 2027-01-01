---
name: flow
description: Draw the kodflow workflow as an ASCII diagram — the whole map, the nominal path
  through it, one skill in detail, the artifacts skills pass to each other, the hook lifecycle,
  or the specialist dispatch tree. Every node carries the command to type and the file it
  leaves behind, so the diagram doubles as the prompt for what to run next. Use when to see
  how the skills fit together — at the start of a session, when you know what you want but
  not which skill opens it, when handing the setup to someone else, or when a README needs
  the map. Also to check the diagram still matches the installed plugins.
metadata:
  short-description: Draw the kodflow workflow as an ASCII diagram — the whole map, the nominal
    path
  generated-from: plugins/*/skills/flow
  argument-hint: '[<skill>] [--path|--artifacts|--hooks|--agents|--all] [--ascii] [--check]'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /flow — The Workflow, Drawn

the arguments

## Overview

A reference view of the kodflow marketplace. The diagrams are **pre-rendered** in
`diagrams.md` and the per-skill cards in `reference.md`; a script prints the one
that was asked for. Print its output verbatim — do not redraw it, do not
summarise it, do not add arrows that are not there.

**Principle**: the map is the menu. Every box names the command that opens it and
the artifact it writes, so reading the diagram answers "what do I type now?".

---

## Arguments

| Pattern | View | `flow-view.sh` argument |
|---------|------|--------|
| (no args) | The whole map — lanes, skills, and the artifacts between them | `map` |
| `--path` | The nominal path only: idea to merged, one line of boxes | `path` |
| `--artifacts` | Who writes each file and who reads it back | `artifacts` |
| `--hooks` | What the hooks refuse and what they add | `hooks` |
| `--agents` | Orchestrator to executor to specialist dispatch tree | `agents` |
| `<skill>` | One skill: phases, artifacts, what it hands to next | `card <skill>` |
| several words | The table "I want to… so I type", by intent | `choose` |
| `--all` | Every view, in the order above, the last one included | `all` |
| `--check` | Compare the cards against the plugins actually installed | see below |
| `--help` | This argument table | — |

`--ascii` combines with any view: 7-bit characters, for a README, a CI log or a
commit body. `--check` runs alone.

---

## Routing

```bash
bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5"/skills/flow/scripts/flow-view.sh <argument> [--ascii]
```

Print what it printed, byte for byte, in a fenced code block (a card needs no
fence), and stop. No commentary, no restatement, no summary of what the diagram
shows. The legend is already under it. For several words, add one line under the
table: the row that matches the request.

- Never re-wrap: it breaks the alignment, and a misaligned box tree is harder to
  read than no diagram. Both modes need 88 columns.
- Never colourise. The diagram is copied more often than it is admired.

When the user types the command, kodflow-hooks may print the view itself: you
then never see that turn. If a later question refers to a diagram you have not
seen, run the script.

### An unknown bare word

When the script answers `no card for <skill>`, do not guess and do not draw a
box for it. Run the inventory script, then:

- **present in the inventory, absent from `reference.md`** — say the skill is
  installed but not yet on the map, and name the file that needs the card.
- **absent from both** — list the nearest names from the inventory and stop.

---

## --check

The diagrams are laid out by hand, because a generated box tree is unreadable.
Hand-laid-out means they can fall behind the plugins. This is the other half of
that bargain.

```bash
bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5"/skills/flow/scripts/flow-inventory.sh --names-only
```

Compare that list against the `## /<name>` headings of `reference.md` (`goal` is
not a skill; the `kodflow-gamedev` skills share one line and have no card):

| Condition | Report |
|-----------|--------|
| Installed, not in `reference.md` | `+ <name>` — on disk, missing from the map |
| In `reference.md`, not installed | `- <name>` — on the map, not installed here |
| Sets match | `map matches the N installed skills` |

```text
═══════════════════════════════════════════════
  /flow --check
═══════════════════════════════════════════════

  Installed : N skills · M agents · K hook scripts
  On the map: N skills

  + <name>   installed, missing from reference.md
  - <name>   on the map, not installed here

  Verdict   : <in sync | drifted>

═══════════════════════════════════════════════
```

A drift report is the output. Do **not** edit `diagrams.md` or `reference.md` to
resolve it — say which file needs the entry and let the caller decide. A diagram
edited by the tool that reads it stops being a reviewed artifact.

---

## What a node carries

Every box in every view carries three things, and a card in `reference.md`
carries the same three expanded:

| Field | Meaning |
|-------|---------|
| **command** | what to type; the legend gives the full name when Claude Code owns the short one |
| **writes** | the artifact it leaves behind, by path |
| **next** | what the artifact unblocks |

A box whose `writes` is blank performs an action without leaving a trail, and the
diagram marks it so — that is information, not an omission.

---

## Guardrails

| Action | Status |
|--------|--------|
| Draw an arrow that is not in `diagrams.md` | FORBIDDEN |
| Redraw, reflow or re-wrap a stored block | FORBIDDEN |
| Invent a skill, flag or artifact path | FORBIDDEN |
| Edit `diagrams.md` or `reference.md` from `--check` | FORBIDDEN |
| Read `diagrams.md` or `reference.md` to print a view | FORBIDDEN |
| Summarise the diagram in prose after printing it | FORBIDDEN |
| Report `in sync` without running the inventory script | FORBIDDEN |

The first and the last are the ones that matter. A workflow diagram is trusted on
sight; an arrow nobody checked is worse than a gap, and an `in sync` nobody
measured is worse than an unanswered question.
