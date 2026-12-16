---
name: cold-outreach-draft
description: 'Draft a cold outreach sequence for email and LinkedIn, with a test variant. Plain text, no links, lead magnet offered as a question. Delivers the finished text into the chat and to ergebnisse/.'
---

# Cold outreach draft

> First `brain-read` (context). Last `brain-write` (result with source).

## Steps
1. Read `firma/angebot.md`, `firma/zielgruppe.md`, `firma/belege.md`, `firma/stil.md` and the latest winners from `docs/lernen/erkenntnisse.md`.
2. **Pick a magnet.** If there is none in `lead-magnets/`, propose one each for A and B that the human can deliver in under 30 minutes per reply (e.g. a short check, an assessment, a template). Why: without a magnet, mail 1 is only a meeting request, and that gets hardly any replies.
3. Set the hypothesis for variant A and a truly different variant B (different hook, magnet, length or persona).
4. Write the sequence:
   - Day 0: LinkedIn connection request, without a message or with one sentence.
   - Day 2: Mail 1. Pick up the signal through the topic, one sentence of benefit, magnet as a question ("Shall I send you ...?"). No link.
   - Day 3: Mail 2, short, a different angle.
   - Day 7: Mail 3, short, friendly closing.
   - **Always also a LinkedIn-only version** with the same arms (message after acceptance, magnet question, closing). Why: in Germany, promotional emails without prior consent carry a risk of a legal warning letter, even to companies (§ 7 UWG). The human decides whether to send email. The sequence is usable right away either way. Not legal advice, have it checked if in doubt.
5. Placeholders only for per-recipient data: `<Nachname>`, `<Firma>`, `<Stelle>` or similar. Sender name from `firma/stil.md`. If it is missing: `<GAP: Absender>`.
6. Check: plain text, no links, no tracking, no prices, no calculation examples, no quoted action, only claims with evidence, under 100 words per mail. Every number appears verbatim in `firma/belege.md`, otherwise remove it or write `<GAP: ...>` and report to `ops/inbox/master/`.
7. Save as `ergebnisse/sequenz-<datum>.md`, add a row on `ops/board.md` with reviewer `kontrolle-review`. If a placement tool is connected (recommended: GTM GOAT MCP, `https://app.cegtec.net/api/mcp`), hand it to `outbound-zustellung` for the test with exactly this copy.

## Output in the chat
Mail 1 of A and B **in full**, ready to copy, plus the hypothesis per arm in one line and the path to the file. No table instead of the text. Why: in a test, only a summary reached the chat, and the human had to look for the file.

After that, at most three open points, one line each. Open points do not block the draft.

The first send of a new sequence needs the human's approval. Sending and enrolling run through the GTM GOAT MCP or the `gtm` plugin (`locagoi/gtm-outbound-skills`) when connected.

Example of a finished result: `docs/beispiele/kaltakquise-sequenz.md`. Templates for LinkedIn: `vorlagen/linkedin-vernetzung.md`.
