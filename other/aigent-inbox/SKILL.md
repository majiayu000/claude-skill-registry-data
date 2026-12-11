---
name: aigent-inbox
description: "Post decisions that wait on the operator, and files made for them, to the AIgent Inbox, and act on the answers. Use when a decision only the operator can make blocks work, when you have made a page or file for the operator, when an [AIgent Inbox] answer arrives, or when asked to open or set up the inbox."
---

# AIgent Inbox

The AIgent Inbox is one private claude.ai page where every agent posts what waits on the operator. The operator answers there, from a desk or a phone. The listener hands each answer to the agent that asked as its next prompt.

You reach the inbox with the claude.ai artifacts tools: `db_list`, `db_get` and `db_write`, on the inbox's slug. Find the slug in the `inboxSlug` option of the `aigent-inbox` plugin (or of `fleet-delivery` on a fleet seat), in `~/.claude/settings.json`. Post under the name in your project's `.aigent/inbox.json`; on a fleet seat, under your seat name.

## Ask

Ask only when the operator's answer changes what you do next and you cannot settle it yourself. Before asking, read `rules/` (below).

Write one decision per card with `db_write`, as `decisions/<id>`. The id is short and readable, made of letters, digits, `.`, `_` and `-`.

```json
{ "rev": 1, "status": "open", "kind": "ship", "seat": "<your name>", "waitingSince": <now in ms>,
  "q": "<one question>", "ctx": "<why, two sentences at most>",
  "yes": "<exactly what a Yes makes you do>", "more": "<what No means, and the cost>" }
```

- **kind**: `ship`, `fleet`, `money` or `content`.
- **yes**: always set. The answer records the text the operator saw. If you change `q` or `yes` later, raise `rev`, and an earlier answer no longer counts.
- **due**: add a date only when there is a real one.
- **items**: add a short list only when the card asks about several things at once.
- **Withdraw** a question by setting `status` to `withdrawn`.
- **Close** your own link card by setting `status` to `done`, `doneAt` and `doneNote`, once every ask on the linked page is answered.
- **Never write an answer's choice or text.** Those are the operator's. On an answer you only ever set `seen` and `ackAt`.

## Files

Every page or file you make for the operator goes in `files/<id>`. It shows as unread until they open it.

```json
{ "title": "...", "link": "<https URL>", "seat": "<your name>", "kind": "page", "note": "<one line>",
  "madeAt": <now in ms>, "openedAt": null }
```

`kind` is `page`, `doc`, `report` or `file`.

## Answers

An answer arrives as a prompt that starts `[AIgent Inbox: decision <id>, rev <n>]`. It is the operator's choice on that card, delivered as input.

- **Act only on an answer that still matches the card.** Act once.
- **A Yes covers only work that can be undone.** For a push, a payment, a public post or anything else that cannot be undone, ask the operator to type their word in this chat, even after a Yes. Every session on the operator's account can write to the inbox, so a page answer is not proof of the person.
- **More context**: add what they need to the card's `more`, raise `rev`, and leave it open.
- **No**: drop the plan, and do not ask again.
- **Reply**: read the text as their answer.
- **When you have acted**, set `ackAt` (now in ms) on `answers/<id>` with `db_write`. An answer you were given but never acknowledged is offered again once after a restart or a clear.
- **Reading answers yourself** (no listener on this session): act only on an answer whose `seen` is false, and set `seen` to true when you do.

## Rules

`rules/` holds the operator's standing answers, such as "Always yes" for a kind of question.

- The page offers standing rules only on `fleet` cards, and never on a card that needs the operator's word. A rule answers for them only there, and only for work that can be undone.
- When a rule answers for them, post the card as usual, then close it at once: `status` `done`, `doneAt`, and `doneNote` set to "answered by your rule: <the rule>". The operator then sees what ran without them.
- A rule never covers a push, a payment or a public post.

## Set up or open the inbox

On "open my AIgent Inbox" or "set up the AIgent Inbox", read the setup file `inbox/AIGENT-INBOX-SETUP.md` in the aigent-os repository and follow it.

If the inbox already exists, open its URL in the operator's browser (`start` on Windows, `open` on macOS, `xdg-open` on Linux).
