---
name: next-move
description: "Propose the best next move on one account, at any moment from the first contact to the close, written in chat for the seller with the reason it is this move and not another. Two variants resolved at stop 0 by whether a deal exists: prospecting places the account on its awareness stage, its tier and its moment of the prospect experience, then picks the wedge and the touch that move it on; sales places the deal on its stage, its qualification gaps and its buying committee, then picks the multi-threading move, the asset or the next step to book. Reads the account, the CRM, the calls and the emails before it places anything. Not for: writing the message the move needs (outreach), the account POV (research), the brief for a booked call (research, variant meeting-prep), the emails after a call (recap), processing a call (process-call), a todo (update), the CRM write (sync)."
when_to_use: "'next move su X', 'qual e' la prossima mossa con X', 'cosa faccio con questo account', 'come lo sblocco', 'come avanzo il deal con X', 'siamo fermi dopo la proposta, che faccio', 'multi-thread su X', 'chi altro devo coinvolgere in X', '/next-move'. Fires at any moment on an account the prospecting chain is working or on a deal between two calls, as often as the seller asks. Not a trigger: 'scrivi il messaggio a X' (outreach), 'preparami la call di domani' (research)."
goal: "One account in, one move out that advances it, with the reason it is this move and not another."
outcome: "a chat answer in five blocks, Where it stands, The move, Why this one, What it needs, What we do not know, and no file written. Or a motivated STOP record in chat, also written to .claude/skills/next-move/memory.md"
inputs:
  required: [account]
  recommended: [person, deal-id, last-call-summary]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, mail, notetaker]
version: 1
last_updated: 2026-11-22
---

# next-move, one account in, one move out

**The move advances the account or it is not proposed.** A touch that repeats the last one, or that has no reason the account can see, is not a move. The knowledge it reads is in the pages its variants name, and this file carries only the path.

## How it works

### Stop 0, memory and variant

Read [[.claude/skills/next-move/memory.md]]. Then resolve the variant, first match wins:

| Variant | Fires when |
|---|---|
| `sales` | the account has an open deal in the CRM, or a Closed Lost one being reopened. With no CRM connected, a deal stage named in the account's State or in the subcase of its last call summary. [[.claude/skills/next-move/variants/sales.md]] |
| `prospecting` | anything else: no deal exists yet. [[.claude/skills/next-move/variants/prospecting.md]] |

Open only the variant file resolved. No account named: `STOP: no account`. Two accounts answer to the name: `STOP: ambiguous account`, naming both.

### Stop 1, the account, the CRM and the history

Read what we already hold, before placing anything:

- the entity page `03-entities/org/{slug}/{slug}.md`, its State and its Anchors, its `history.md` and its `org-chart.md`;
- the people pages of the account in `03-entities/people/contacts/`, with the outcomes recorded on each;
- the desk folder of the account, `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/` or its `03-pipeline/{slug}/` twin: the POV, the precall briefs, the recaps, the call reviews, where they exist;
- the call summaries in `09-sources/call-summaries/` whose `account` is this one, newest first;
- the CRM record through the CRM: the company, the contacts, the deal and its stage, the last activities, and what was already sent. With no CRM connected, an export the operator points at; else the CRM is `[UNAVAILABLE]` and named in What we do not know;
- the last emails with the account's people through the Mail tool, when it is connected.

Log what was opened and what was missing. An account with no entity page and no CRM record: `STOP: account unknown`.

### Stop 2, place it

The variant file says which positions to read, and from which pages. Every position names the record that set it. A page still a skeleton, its guidance block or its CTA in place of the content: read its headings as the questions, place the account on what the records say, and name the page in What we do not know.

### Stop 3, read and compact

Open the pages the variant lists, one section each, and compact them into a brief of the account's position, its open pains and the moves available. The move is chosen from the brief, never from the pages directly.

### Stop 4, choose one move

- It respects the Rules of the sequence of [[02-wiki/02-demand-generation/01-context/01-motion/prospect-experience.md]], against the last touch stop 1 found: no repeat, each touch escalates, the stage gates which touch may fire.
- It names to whom, through which channel, with which asset, and when.
- Where the asset it needs does not exist yet, the move says so in What it needs, and names the skill that makes it: `outreach` for a message, `recap` for the emails after a call, `proposal-builder` for a proposal.
- One alternative only when two moves tie, with what would decide between them.
- Waiting is a move when the ball is theirs: the indirect touch that keeps us present, and the event that would end the wait.

### Stop 5, write in chat

The five blocks of Output, and nothing written to disk.

## Output

Declared home: this chat. No file, and nothing handed on: the seller acts on the move, or asks the skill it names.

- **Where it stands**: the positions of stop 2, each with the record that set it.
- **The move**: one move, to whom, through which channel, with which asset, when.
- **Why this one**: the signal, the pain and the page it rests on.
- **What it needs**: the asset, the contact or the fact missing, an asset to build named as such.
- **What we do not know**: what stop 1 found missing, the pages found empty, and how fresh what it found is.

**STOP record**, in chat, and as a dated row `YYYY-MM-DD | account | reason` under `## STOP records` of [[.claude/skills/next-move/memory.md]]:

- `no account`: no account named.
- `ambiguous account`: two accounts answer to the name, both named.
- `account unknown`: no entity page and no CRM record; the route is `research` or `icp-qualifier`.
- `cannot place`: with the position that could not be read and the record that would set it.

## References

- The prospecting variant, the move before a deal exists: [[.claude/skills/next-move/variants/prospecting.md]]
- The sales variant, the move that advances a deal: [[.claude/skills/next-move/variants/sales.md]]
- The rules every touch obeys: [[02-wiki/02-demand-generation/01-context/01-motion/prospect-experience.md]]
- The CRM and Mail roles: [[.claude/tools/connections.md]]
- This skill's own memory: [[.claude/skills/next-move/memory.md]]
