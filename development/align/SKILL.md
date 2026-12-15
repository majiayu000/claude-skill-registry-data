---
name: align
category: orchestration
description: >-
  Align with the user on what to build before editing code using blast-radius-ordered
  declarative proposals, collapsed rationale/alternative foldouts, terse prefix-accept
  replies (like `3b`), one-way-door sign-off guards, and a durable Markdown decision log.
  Ships a deterministic stdlib engine (`scripts/align_round.py`) that validates rounds,
  parses terse replies without letting prefix shortcuts silently approve irreversible
  one-way-door proposals, renders theme-aware inline HTML for T3 (`html_render`) or
  self-contained `#pN` fallback HTML for terminal hosts, and exports settled decisions
  to Markdown. USE WHEN: aligning on an implementation plan before coding without a
  wall-of-text interview, presenting design choices with hidden-by-default rationale
  and alternatives, fast pre-code plan convergence, or when the user says "align on the
  plan", "/align", "propose a plan with foldouts", "quick alignment before coding", or
  wants a lower-friction alternative to multi-question grilling. NOT FOR: adversarial
  stress-testing of an existing spec with no human present (use `autoreview`), writing
  a full architectural design doc or RFC (use `spec-contract` / `make-spec`),
  asynchronous cross-session owner holds (use `handback` / Maestro asks), or executing
  an already-agreed plan (use `autonomous`).
---

# align — low-friction pre-code plan alignment with one-way-door guards

Align on what to build before touching code. Instead of dumping a wall of open
questions with four inline options each, present numbered **declarative recommendations**
ordered by blast radius, tuck rationale and lettered alternatives behind collapsed
foldouts, accept terse prefix replies (`3b`), protect irreversible **one-way doors**
from silent prefix-acceptance, and export settled decisions to Markdown when done.

## Core Rules

1. **Research before proposing.** Read the codebase, tests, and config until reading
   more no longer sharpens the proposals. Never ask the user for facts you can verify
   directly — every item in a round must be a genuine decision.
2. **Order by blast radius.** Put the decision whose pushback would reshape the largest
   part of the plan at `#1`. Keep each round to **3–8 proposals** (hard cap 10).
3. **Phrase proposals as statements, foldouts as challenge questions.**
   - Statement: *"Process CSV imports in a background worker and poll status from the UI."*
   - Foldout title: *"Why not import synchronously inside the request?"*
   - Inside the foldout: a 1–3 sentence rationale plus lettered `Alternatives` (`A`, `B`, `C`).
   - When the user agrees with a statement, they never open the foldout.
4. **Tag reversibility honestly (`reversible` vs `one-way`).**
   - `reversible`: local refactor, internal helper, UI copy, easily reversed in one PR.
   - `one-way`: public API contract, schema migration, destructive op, external spend,
     or architectural choice expensive to reverse.
   - **Invariant (enforced in code):** prefix shortcuts (`3b`, `accept`, `implement`)
     **never** silently approve a `one-way` proposal. The state machine holds unconfirmed
     `one-way` proposals open until the user explicitly confirms them (`1 ok` or `accept-all`).
5. **Never emit raw `<details>` HTML in chat markdown.** Use `align_round.py render`:
   - **Preferred (hosts with inline HTML rendering, e.g. T3 Code `html_render`):**
     render `--mode t3`, check with `html_preview`, and display inline via `html_render`.
     Do not duplicate the full proposals as prose below the rendered view — keep your
     text reply to the one-line state echo (round 2+) or a one-sentence prompt.
   - **Fallback (plain terminal CLIs):** render `--mode standalone` to a temp HTML file,
     print the numbered statements inline (without rationale/alternatives), and append
     a `#pN` link to each item so clicking it opens the file with foldout `#pN` expanded.
6. **Persist settled decisions before coding.** Once all proposals are settled (or on
   `implement` with zero open one-way doors), run `export-decisions` to write the
   settled decision log into the plan/PR context before starting implementation.

## Workflow

All state transitions run through `scripts/align_round.py` (stdlib-only Python 3.11+,
resolved relative to this skill's directory).

### Step 1 — Draft Round 1 JSON and initialize state

Write `round1.json` in a temp directory (never commit temp round state to the repo):

```json
{
  "title": "CSV import pipeline",
  "context": "100k-row uploads into the Rails CRM contacts table.",
  "proposals": [
    {
      "id": 1,
      "statement": "Enforce email uniqueness at the database layer with a unique index on contacts.email.",
      "foldout_title": "Why enforce uniqueness in Postgres instead of the application?",
      "rationale": "Concurrent imports race past application checks; a unique index guarantees integrity across workers.",
      "reversibility": "one-way",
      "alternatives": {
        "A": "Validate uniqueness only in ActiveRecord and reconcile duplicates in a nightly job.",
        "B": "Allow duplicate emails and key contacts by an external import ID."
      }
    },
    {
      "id": 2,
      "statement": "Run imports asynchronously in a background job and stream progress to the UI.",
      "foldout_title": "Why not import during the HTTP request?",
      "rationale": "100k rows exceed typical 30s request timeouts and block web workers.",
      "reversibility": "reversible",
      "alternatives": {
        "A": "Process synchronously up to 5,000 rows and reject larger files.",
        "B": "Chunk uploads from the browser in 500-row API requests."
      }
    }
  ]
}
```

Initialize and validate:

```bash
python3 scripts/align_round.py validate /tmp/align-round1.json
python3 scripts/align_round.py init /tmp/align-round1.json --state /tmp/align-state.json
```

### Step 2 — Render the round

- **In T3 Code (`html_render` available):**
  ```bash
  python3 scripts/align_round.py render --state /tmp/align-state.json --mode t3 --out /tmp/align-r1.html
  ```
  Pass `/tmp/align-r1.html` to `html_preview`, then `html_render` using the measured `contentHeight`.
- **In terminal/CLI hosts (no inline HTML tool):**
  ```bash
  python3 scripts/align_round.py render --state /tmp/align-state.json --mode standalone --out /tmp/align-r1.html
  ```
  List the numbered statements inline and link each one to `file:///tmp/align-r1.html#pN`.

### Step 3 — Apply terse user replies deterministically

| Reply | Meaning |
|---|---|
| `accept` | Accept all `reversible` open proposals; hold any unconfirmed `one-way` doors open |
| `accept-all` | Explicitly confirm every open proposal, including `one-way` doors |
| `3b` | Accept reversible `1..2`, pick alternative `B` for `3`, hold any unconfirmed `one-way` in `1..2`, mark `4..N` unread |
| `1 ok, 3b` | Explicitly confirm `one-way` `#1`, accept reversible `#2`, pick `B` for `#3`, mark `4..N` unread |
| `accept, 4..` | Accept reversible `1..3`, keep `4..N` unread |
| `hold 2` / `skip 2` | Keep `#2` open without deciding it |
| `implement` | Accept remaining reversible items and exit alignment **only if zero `one-way` doors remain open** |

You can also append a freeform note after ` -- ` or ` — ` (e.g., `1 ok, 3b -- keep Postgres`).

Apply the reply:

```bash
python3 scripts/align_round.py apply --state /tmp/align-state.json --reply "1 ok, 3b"
```

Always start your next response with the returned `header` line verbatim:

```text
Read as: 1 accepted; 2 accepted; 3 switched to B; 4 unread. Decided: 3 · Open: 1
```

If follow-up choices are unlocked by an override, write `round2-new.json` (a JSON list or
`{"proposals": [...]}`) and advance the state — still-open and unread items carry forward
automatically:

```bash
python3 scripts/align_round.py next-round --state /tmp/align-state.json --proposals /tmp/round2-new.json
```

### Step 4 — Export settled decisions before coding

When `ready_to_implement` is `true` (or `open_count == 0`):

```bash
python3 scripts/align_round.py export-decisions --state /tmp/align-state.json --out docs/plans/align-decisions.md
```

Use `--out` into your plan/ADR path or stdout to include in the PR description so every
accepted choice, overridden option, and rejected alternative survives the session.
