---
name: review-hub
description: "Present work for approval in a browser review hub."
when_to_use: "Use when work needs the user's approval or revision notes: screens, flows, scripts, docs, videos, audio, PDFs or a choice."
---

# Review hub

Every project gets one review hub at `.ac/review/`, committed with the project. You register what the user should judge (a screen, an HTML page, a video, a script or document, a PDF, or a decision with options); the user opens a local page and approves each one, asks for a revision with a note and numbered pins, or picks an option. Each answer reaches you as one line from `ac review watch`, and every item keeps its full history, so a later session picks up where this one stopped. Not for code review (`/code-review`) or a QA pass (`ac:qa`).

## Rules

- Change the hub only through `ac review`: it writes under a lock with an event per change, and a hand edit skips the event the user and the next session rely on.
- Keep each artifact at a stable project path and redraw it in place; the page reads files uncached, so the new version shows on the same item with its history above it.
- Give every item a `--brief` (what to look at, what changed). A decision carries its options, one `--recommend`, and an `--example` that makes the consequence concrete. Write them in the language you speak with the user; it is the hub's `--lang`.
- Act on each `REVISE` as it arrives; wait only when two revisions touch the same artifact. A revision note asks for that item only: raise anything wider with the user.
- After redrawing, record it with `redrawn` and a note that says what changed; "done" tells the user nothing.
- Never approve, choose or send a round yourself. The answers are the user's.

The CLI is `node "${CLAUDE_PLUGIN_ROOT}/cli/ac.js" review`, written `ac review` below; run it from the project root or pass `--dir <root>`. `ac review <command> --help` lists every flag.

## 1. Set up and present

```bash
ac review init --title "<project name>" --lang tr          # once; idempotent
ac review group onboarding --name "Onboarding" --description "First-run screens, in flow order"
ac review add welcome --group onboarding --name "Welcome" \
  --src designs/welcome.html --width 390 --link goal="Start" \
  --brief "First screen; check the headline and the single primary button."
ac review decision nav --title "How many tabs?" \
  --option "4 tabs::Matches the current screens" --option "3 tabs::Community moves into Profile" \
  --recommend "4 tabs" --example "Mert reaches Community in one tap."
```

`add` on an existing id updates it in place and keeps its history; the kind follows from the `--src` extension. Read `${CLAUDE_SKILL_DIR}/references/presenting.md` for the kind table, variants as a decision (`--option-src`, one artifact per option), `--body` for an item with no file yet, `--previous`, planned and archived items, `import`, and flow links.

## 2. Open the page and watch

```bash
ac review serve --detach --open
node "${CLAUDE_PLUGIN_ROOT}/cli/ac.js" lease add --kind pid --pid <pid from the SERVE line> --match "review serve"
```

`ALREADY url=... pid=...` means a server for this project already runs: use its URL and do not lease it again. Both lines end in `seq=<n>`; pass it as `--after` so no answer is lost. Load `Monitor` with `ToolSearch` query `select:Monitor`, then:

```
Monitor({ description: "review answers", timeout_ms: 1800000,
  command: "node \"${CLAUDE_PLUGIN_ROOT}/cli/ac.js\" review watch --after <seq>" })
```

Tell the user the review URL (`<url>review`) and what is waiting, then end the turn; each answer wakes you. In a later session, start with `ac review list --status review` before arming a new watch.

## 3. Handle answers

- `APPROVED`, `SKIPPED`: nothing to do.
- `REVISE`: `ac review show <id>` for the full note, every pin and the history; change the artifact; `ac review redrawn <id> --note "<what changed>"`.
- `CHOSE`: apply the choice where it matters (the artifacts, the project's decisions document).
- `ROUND`: the user finished a pass; `ac review list` for every open revision, finish them, summarise what changed.

Pin formats, watch-line shapes, re-arming after 30 minutes and the no-Monitor fallback are in `${CLAUDE_SKILL_DIR}/references/presenting.md`.

## 4. Publish and leave it in a known state

Every hub change also rewrites `.ac/review/README.md`, the hub as Markdown that GitHub renders (groups, statuses, decisions, the flow as Mermaid, images by relative path); it is generated, never edited by hand, and committed with the hub, so anyone with access to the repository sees the review without a server. For someone without access, read `${CLAUDE_SKILL_DIR}/references/publish.md`; sending or hosting a copy is an outward action, so ask first.

Before you report, every `REVISE` you saw has a `redrawn` or a note explaining why it is still open. The `.ac/review/` changes go into the same commit as the artifacts they describe.
