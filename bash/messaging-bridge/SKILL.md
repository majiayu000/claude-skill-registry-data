---
disable-model-invocation: true
name: messaging-bridge
description: "Read messaging history, retrieve attachments, and send approved messages in iMessage/SMS, Signal Desktop, Discord, and Facebook Messenger. iMessage uses database reads and AppleScript sends; Signal uses database reads and CDP actions; Discord reuses the existing dce account/API; Messenger uses its logged-in browser. Use for these messaging apps, not generic automation or unrelated files."
allowed-tools: Bash(bun:*) Bash(playwright-cli:*) Bash(bunx:*) Bash(npx:*) Bash(jq:*)
---

# Messaging bridge

Use the app-specific adapter rather than rediscovering private databases or browser internals.
Resolve `MESSAGING_BRIDGE` once to this skill's directory:

```bash
MESSAGING_BRIDGE="$HOME/.agents/skills/messaging-bridge"
```

## Choose the app

| App | Interface | Read next |
| --- | --- | --- |
| iMessage and SMS, macOS | Read-only database history/images; AppleScript sends | [iMessage commands](references/imessage.md) |
| Signal Desktop, macOS | Read-only database history/attachments; CDP actions | [Signal commands](references/signal.md), then [sending](references/signal-sending.md) only when needed |
| Discord | Existing dce account and rate-limited REST API | [Discord commands](references/discord.md) |
| Facebook Messenger | Logged-in browser, decrypted message DOM, optional local cache | [Messenger overview](references/facebook/overview.md) |

## Find a person when the app is not named

Ask nothing; check both by name and use the chat with the newest activity. If the user names
the app, go straight there.

```bash
MESSAGING_BRIDGE="$HOME/.agents/skills/messaging-bridge"
bun "$MESSAGING_BRIDGE/scripts/discord.ts" conversations --query "name" --limit 5   # newest first, lastMessageId
bun "$MESSAGING_BRIDGE/scripts/signal.ts" conversations --query "name" --limit 5    # activeAt ms, null = inactive
```

## Signal

Signal has one default route per job: database for history/search/attachment export; CDP for
opening chats and approved sends. Do not read long chats by scrolling. Native UI is an
explicit recovery fallback only, after a confirmed pre-submission failure; never silently
switch transports or retry an uncertain send.

Signal quick start. `status` needs no Keychain access; `stats` verifies decryption:

```bash
bun "$MESSAGING_BRIDGE/scripts/signal.ts" status
bun "$MESSAGING_BRIDGE/scripts/signal.ts" stats
bun "$MESSAGING_BRIDGE/scripts/signal.ts" conversations --query "name" --limit 10
```

## Boundaries

- Read only the requested people, date range, and amount of history. Start with a bounded recent window. Do not turn an access check into a transcript dump or bulk archive.
- Never print or persist keys, Keychain passwords, browser cookies, or decrypted database files. Message output is private too. Keep requested exports outside this git-tracked skill, with restrictive permissions.
- Signal history reads do not send receipts. Attachment export creates a private plaintext file only when requested. Signal actions use CDP; the database connection remains read-only. Never modify the database to simulate app actions.
- Get approval for the exact recipient, text, and files before sending. A generated approval hash verifies content, not human consent. Honor explicit standing approval only within its stated scope. Never infer permission for other recipients or apps from approval to send to self.
- Opening a thread through Messenger or Signal's sending UI can mark it read. Warn first if preserving unread state matters. Other visible mutations, including reactions and deletions, also require approval. Never retry an uncertain send automatically; inspect persisted history first.
- A browser recipe is subordinate to the host's browser rules. Use a mandated shared browser first; do not attach a different browser or export sessions unless that route is permitted. The Messenger selectors and history caveats still apply.
- For summaries and drafts, use the recent tail and absolute dates. Open the screenshots and attachments in that tail; they often carry the actual question. Older archive is not current context. Before drafting, check who spoke last; sample the user's voice in that conversation. Show the draft before sending. Follow the app's formatting rules (Discord: [formatting](references/discord.md#draft)).

## Adding another messaging app

Add an app-specific reference and, when repeated mechanics justify it, a script under `scripts/`.
Document tested prerequisites, exact commands, authentication and consent boundaries, output,
side effects, verification, and known limits. Prefer an existing supported integration first.
Keep this entrypoint as routing; do not load every app's instructions or generalize one app's
encryption or browser behavior to another.
