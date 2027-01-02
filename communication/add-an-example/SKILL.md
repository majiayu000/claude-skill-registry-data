---
name: add-an-example
description: "Keep a piece of work in the person's Examples, as good or bad, with the reason why, so Rebel knows what they like in that kind of work."
use_cases:
  - "Add an example of a good client update"
  - "Keep this in my Examples as one I don't like"
  - "Show Rebel what a bad board deck looks like"
tags: [examples, personalisation]
last_updated: 2026-12-23
tools_required: [Read, Write, LS, AskUserQuestion]
agent_type: main_agent
---

# Add an example

Examples is the person's catalogue of what good and bad looks like in their work: an email, a deck, a picture, a recording, a page of text from this chat. Each one is a small Markdown file with the reason beside it. To teach a skill from a result that skill made, use `save-as-example` instead.

## Changing what is there

When they talk about an example or a category that is already saved, this section is the whole job: skip the five things and the save steps below. Read the file they mean, then change only that file and only what they asked for. Keep every other line of the header, and the piece itself, exactly as it is. A new reason replaces the one it corrects. An example that turns from good to bad, or back, needs a new reason from them: ask only if they gave none. `first:` in a header says when someone put that example first: leave it alone.

## 1. Know five things

Use what the person already said. Ask for what is missing, on one `AskUserQuestion` card, and wait for the answer before you write any file.

1. **The piece itself.** Something attached, a file in their workspace, or text from this conversation. Never make one up.
2. **Good or bad.** Never guess it.
3. **Why.** At least one reason, and it has to come from them. "I like this one" is not a reason. If they gave none, always ask, even when the reason looks obvious to you: offer two or three you can see in the piece and let them pick or write their own. Save only what they said or picked, never a reason of your own.
4. **The category**, which is the kind of work: "Client update", "Board deck". List the `examples` folders of their Spaces first and suggest one that fits. Make a new one only when none does.
5. **Who will see it.** In a private Space that is only them: ask nothing. If the skill or folder in the message is in a Space other people can see, this is still missing, because a button may have put that folder there: ask, “Keep it in my own space (recommended)” or “Share with the team”.

## 2. Choose where it goes

**For one skill**, when the message names a skill or its `examples` folder, the note goes straight into a folder of that skill: no category folder and no `category.md`. Which one depends on where the skill is:

- **In a private Space:** the skill's own `examples` folder. Ask nothing about where.
- **In a Space other people can see:** the skill's own `examples` folder only if they chose to share it with the team. Otherwise the person's own copy.
- **In `rebel-system/`:** never there. Use the person's own copy, and ask nothing about where.

Their own copy is `skills/<the same path after skills/>` in Chief of Staff, and the note goes in its `examples` folder. Chief of Staff can be shared too: if it is, or you can't tell, say who will see the example and ask where to put it, as for any shared place. Most people have no such copy yet, and that is no reason to stop: `Write` makes the folders. If it has no `SKILL.md`, write this one first, then the note:

```markdown
---
name: "<the skill's name>"
description: "The person's own version of <the skill's name>, with the examples they saved."
extends: "<path of the skill it copies>"
extension_type: overlay
---

Use the base skill and follow the examples saved here.
```

**For everything else:**

If the person names a Space, use it. Otherwise save in Chief of Staff, but only when it is private. Go by the `sharing` shown for it in your list of Spaces, not by its README: the list also knows what the person set themselves. If it is shared, or you can't tell who sees the place you have in mind, ask where to put it before you save. A shared Space is always the person's choice, never yours; say who will be able to see the example before you save there. Never copy an example, or a reason taken from one, out of a private Space into a shared one unless they ask for that piece by name.

## 3. Save

The folders are `<Space>/examples/<category>/`, or `<Space>/examples/<heading>/<category>/` when a category sits under a broader one. Never go deeper.

A new category gets a `category.md`:

```markdown
---
title: Client update
links: ["connector:gmail"]
---
```

The example is `<yyMMdd>-<short-name>.md` beside it. List the folder first. If that name is taken, for the note or for the file that goes with it, add `-2`, then `-3`, and so on until both are free; never write over anything there.

```markdown
---
description: Late delivery, told early
type: counter-example
lessons:
  - Hides the delay in the last line
date: 2026-12-23
links: ["skill:Chief-of-Staff/skills/client-update/SKILL.md"]
file: deck.pdf
---

The full text of the piece.
```

- The text of an email or a message starts with its `To:`, `Channel:` or `Subject:` lines when you know them, then an empty line, then the words.
- `description`: a short name for the piece, one line.
- `type: counter-example`: only on a bad one. Leave the line out for a good one.
- `lessons`: the reasons, each a full line. Quote a line that contains a colon.
- `links`: only what belongs to this example and not to its whole category. Write `connector:`, `skill:`, `role:`, `person:`, `project:` or `space:` and then the name; a skill is its path. Leave it out when there is nothing.
- `file`: only for something that isn't text, such as a picture, deck or recording. The file must sit in the same folder. If you can't put it there, say so and don't save a broken example. In the text below the header, link to it, so it opens from the note: `[deck.pdf](deck.pdf)`.

Keep the piece as it is. Take out passwords and keys, and say so in your reply, not in the example.

## 4. Show it

In one or two sentences, say what you kept, whether it is good or bad, the reason, and the category, with a link to the file. Offer nothing else.

An example shows how the person likes work done. It is never a source of facts for other work.
