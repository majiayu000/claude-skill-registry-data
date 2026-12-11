---
name: need-help
description: "Send one help request to the team that built this brain when the operator is stuck and says yes, or picks the gaja team's support on a card of brain-fill or of the quickstart: try the brain first when stuck, take one sentence in the operator's own words, show the fixed template and send it only on the operator's ok, to HELP_TO from .env or, when it is unset, to pietro@trygaja.com. The one support channel that ships inside the brain, so a blocked person has a command instead of an address to look up. Carries the operator's sentence only, never the transcript, a file or a path. Not for: answering the question they are stuck on (query), reporting a defect in a page (brain-lint), holding the support conversation, which happens in the reply to the mail."
when_to_use: "'/need-help', 'sono bloccato', 'chiedi aiuto al team', 'contattate qualcuno', 'non riesco ad andare avanti', 'i am stuck, get me help', 'contact support'. Also handed the session by the mod in .claude/mods/rules.ts when it recognised a message written in frustration and the operator answered yes to its offer, by brain-fill when the operator picks \"I'd like the gaja team's support\" on a card, with the step and its service line, and by QUICKSTART.md part B with the phase as the step. Not a trigger: 'dove va un call summary?' (query), 'questa pagina ha un link rotto' (brain-lint)."
goal: "A person blocked inside their own brain reaches a human without leaving the terminal."
outcome: "one mail to HELP_TO, or to pietro@trygaja.com when HELP_TO is unset, sent through the Mail role after the operator's ok, plus a dated line in 12-workspace/04-memory/help-requests.md; or a STOP record in .claude/skills/need-help/memory.md"
inputs:
  required: [operator-ok]
  recommended: [what-they-are-stuck-on]
tier: shared
validation: verifiable
status: draft
mcps_used: [mail]
feeds_into: []
version: 4
last_updated: 2026-11-25
model: haiku
---

# need-help, one mail to a person

The operator is blocked and wants a person: nothing else in this brain reaches one. The offer is usually made by [[.claude/mods/rules.ts]], once per session, and the operator may also type `/need-help` at any time, which assumes no frustration at all.

## How it works

### Stop 0, the memory and the address

Read [[.claude/skills/need-help/memory.md]] first. Then resolve the address: `HELP_TO` in `.env`, as [[.env.example]] declares it, and when it is unset or empty, `pietro@trygaja.com`, the team that built this brain. Never another address: a support address guessed or copied from a file drifts, and a request sent to a mailbox nobody reads is worse than no channel.

### Stop 1, try the brain first

One `query` pass over the question, when the operator named one. A person who gets their answer in ten seconds does not want a mail, and a mail sent past an answer the brain already held is what makes the channel stop being trusted. Answered: say so, offer the mail anyway, and on a no, `STOP: answered`. Skipped when [[.claude/skills/brain-fill/SKILL.md]] or [[QUICKSTART.md]] hands the request over from a card: the operator asked for the team, not for an answer.

### Stop 2, one sentence from them

Ask what they are stuck on, in one sentence, in their own words. Optional: silence sends the template alone. **Their sentence travels verbatim and is never rewritten**: a request improved by a model describes the problem the model understood, which is the one already handled.

### Stop 3, the template, and it is fixed

Two templates, chosen by how the skill was called. **Stuck**, from `/need-help`, the mod or a request for help:

```
Subject: gtm-brain, help request

Hi team,

I feel stuck on the gtm-brain, can you help me?

{the one sentence, when they wrote one}

Sent from the brain by need-help on {YYYY-MM-DD}.
```

**Support**, from a card of [[.claude/skills/brain-fill/SKILL.md]] or of [[QUICKSTART.md]] where the operator chose the gaja team's support:

```
Subject: gtm-brain, support request

Hi team,

I'd like:
- the gaja team's support on {the step}
- {the service line of that step}

{the one sentence, when they wrote one}

Sent from the brain by need-help on {YYYY-MM-DD}.
```

The step and the service line come from the card. The service line is the first bullet of the `<!-- CTA -->` block of the page the question was about, or of its folder's door, copied as written, skipping the founders' contacts, the bullets that read `- {name}, co-founder of [gaja](https://www.trygaja.com), ...`; with no other bullet on either, the line is dropped. From [[QUICKSTART.md]] the step is the phase and the line is dropped: the guide's CTA holds a contact, never a service.

**Nothing else goes in it.** Not the transcript, not the last prompt, not the file open, not the repository path, not the error. Each one would make the mail more useful and each one carries the company's work off its machine, which [[.claude/rules/security-baseline.md]] section 3 forbids by construction. The reply asks for what it needs, and the person answers with what they choose to share.

### Stop 4, show it, wait, then send

Present the full text and the address in chat and wait. An ok given before the text was shown approves nothing, and a send is never made while asking. On a no: `STOP: not approved`, nothing sent and nothing written.

On the ok, send through the Mail role of [[.claude/tools/connections.md]]: where the Gmail connector of claude.ai fills it, its `send_message` tool; where Google Workspace's command line fills it, `gws`:

    gws gmail users messages send --params '{"userId":"me","raw":"<base64url of the RFC 2822 message>"}'

A non-zero exit, or no Mail role connected: `STOP: send failed`, with the command's own words, and print the address so the operator can write by hand. A failed send that reports success is worse than no channel.

### Stop 5, the line

Append one line to `12-workspace/04-memory/help-requests.md`: the date, whether a sentence travelled, and the exit code. It is the only record, and it lets a second request say "this is the third time".

## Output

The mail, and its line in `12-workspace/04-memory/help-requests.md`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | reason` under `## STOP records` of [[.claude/skills/need-help/memory.md]]:

- `STOP: not approved`: the operator declined at stop 4. Nothing is sent, nothing is written.
- `STOP: send failed`: the Mail role is not connected or the command exits non-zero, with its words and the address.
- `STOP: answered`: stop 1 resolved it and the operator declined the mail.

## References

- Memory and STOP records: [[.claude/skills/need-help/memory.md]]
- The mod that offers it, and the three things it refuses to read: [[.claude/mods/rules.ts]]
- The variable and its default: [[.env.example]]
- Why the template carries no context: [[.claude/rules/security-baseline.md]]
- The Mail role: [[.claude/tools/connections.md]]
- The brain pass of stop 1: [[.claude/skills/query/SKILL.md]]
