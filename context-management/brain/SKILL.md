---
name: brain
description: Optional second brain in the vault, answers with [[links]] or files what the user says. Invoke on /brain, "what's open", "what did we decide", "remember this", "note this", "file this".
---

# brain

optional, only with the brain installed. the vault (`$VAULT`, else `~/vault`) knows what is open, what was decided and what the user likes.

## first

`test -d "${VAULT:-$HOME/vault}"`. missing: "no vault on this machine" in one line, no guess from memory, and one offer to copy this repo's `brain-template/` to `~/vault` (or their path, `VAULT` pointing there). nothing is created without their yes.

## answering

read in this order, stop when the answer is found:

1. `HOME.md`, the map
2. `now.md`, open items across every project
3. `projects/<repo>/<repo>.md` and `<repo>-tbd.md`, the repo from `git remote -v` or the one named
4. `decisions/`, newest first, grep the topic
5. `taste/` for anything visual or copy
6. `memory/` for gotchas, machines, how people work

the answer first, one to five lines, every fact with its `[[note]]` and a date if it can be stale. notes that disagree: name both and which is newer, never pick silently. not there: "not in the vault", and stop.

## filing

on remember, note, file, or a fact worth keeping:

| it is | goes to |
|---|---|
| a decision, what and why | `decisions/YYYY-MM-DD-<slug>.md` |
| a reaction to a design or copy | `taste/` |
| a machine, account, infra gotcha | `systems/` |
| how a person works: role, how they review | `people/<name>.md` |
| a project fact, plan, open item | `projects/<repo>/`, the hub or the tbd |
| a lesson for future sessions | `memory/`, with a line in `MEMORY.md` |
| not sure | `inbox/`, /dream files it later |

folders are created on first use. every note:

- frontmatter `type`, `project`, `date`, `status`, nothing else required. `memory/` keeps its own format (`memory/MEMORY.md` in the vault).
- synthesis on top, rewritten when it changes. a `## timeline` below, append only, newest first, one dated line an entry.
- links both ways: the note links its hub, the hub gets a line back.
- a unique basename, never `plan.md` or `log.md`. dated notes keep the date prefix.
- one line saying where it went: `filed: [[2026-01-15-drop-the-legacy-api]], linked from [[_example]]`.

the per repo log and tbd are cook's, written as the work happens. a repo without a folder gets `projects/_example/` copied and renamed.

## never

- secrets: no keys, tokens, passwords, recovery codes, not even a prefix. a pasted secret gets "not filed, that is a secret" and nothing written.
- people beyond work context: role, projects, how they review, yes. emails, phone numbers, private profiles, scraped lists, no.
- rewording the user's own first person lines. quote them as written.
- deleting a note. the superseded one moves to `archive/`, linked from what replaced it.
