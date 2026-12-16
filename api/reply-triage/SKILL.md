---
name: reply-triage
description: 'Classify incoming replies, write a reply draft in the sender''s style, propose a meeting.'
---

# Reply triage

> First `brain-read` (context). Last `brain-write` (result with source).

## Steps
1. Read the earlier history with the person. Recommended source for replies and threads: the GTM GOAT MCP (endpoint `https://app.cegtec.net/api/mcp`, workspace key) or the `gtm` plugin from `locagoi/gtm-outbound-skills`. Without it, the human pastes the reply into the chat.
2. Classify: positive / question / later / not interested / wrong person / unsubscribe / automatic.
3. Unsubscribe: add to the block list immediately. Automatic: ignore; the sequence continues if it is only an out-of-office.
4. Positive or question: write a draft.
   - Style from the sender's examples (own messages, edited and praised drafts).
   - Mirror informal or formal address (German du or Sie).
   - Answer their question first.
   - Propose a meeting plus one or two qualifying questions. The magnet may be the hook.
5. Ping the human with the draft. Do not send without approval.
6. No deal in the CRM before the qualified meeting. Contact plus note is enough.

Templates per category: `vorlagen/antworten.md`. Prices only from `firma/angebot.md`, never guess.
