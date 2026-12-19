---
name: cashvertising
description: "How a 9:16 talking-head reel opens and asks so people stay and act, from ideas in Drew Eric Whitman's Cashvertising: a hook word in the first 1.5 seconds (a number, a question, a name, or what the viewer wants), the core desires a hook speaks to, the viewer's gain before your story, specific words over vague ones, one clear ask at the close with what they get, and never a claim the person did not give: no made-up scarcity, deadline, result, guarantee, testimonial or number. Use when you pick or check the hook, plan the close and the call to action, write the words of a card or a title, or when studio_plan_video returns warnings about the hook, the ask or a claim on screen."
---

# Cashvertising: open on what they want, ask for one thing, claim nothing they did not say

The ideas come from Drew Eric Whitman, Cashvertising (the wants people are born with and the ones they learn, seventeen principles of consumer psychology, forty-one ad agency techniques and a checklist for an ad), put in our own words and fitted to 9:16 reels of one person talking to the camera. We kept what changes how a reel opens, how it asks and what its words on screen may say. We left out print and mail (ad sizes and places on a page, coupons, envelopes, reply forms), pricing tricks, offers and their tests, and every technique that pushes people with fear, scarcity or deadlines that are not real.

Where this book says what Studio's own writing advice says, this skill points there instead of saying it twice: [script-craft](../../skills/script-craft/SKILL.md) has the hook that works in the first 1 to 2 seconds, details the person actually gave, never an invented number, a proof line after a bold hook and the ask at the end. Starting on the first word that says something is in [edit-better](../edit-better/SKILL.md), and a first second that stops the thumb on screen in [graphic-design-bible](../graphic-design-bible/SKILL.md).

Studio reads every plan by itself (kit/script-sense, the pitch): what it finds is a warning on its line in `studio_plan_video` (`sense.rules`, `result: "warning"`, with a `fix`) and all of them in its `warnings`. Never a flag: no plan, storyboard or render waits on one, and Studio never changes the person's words. The person never hears these names.

## Honest first

Studio never changes what the speaker meant, and never adds a claim they did not give.

- Never fake scarcity: no "only 3 spots left", "limited" or "while stocks last" unless the person said it and it is true.
- Never fake urgency: no deadline, countdown or "ends tonight" they did not give.
- Never a result, a guarantee or a testimonial they did not give: no "doubled my sales", no "money back", no quote from a customer, no stars or "as seen on".
- Never a number they did not say: not rounded up, not made up, not an old price to make the new one look small.

The book uses deadlines, scarcity and fear to beat the urge to wait. Here they are used only when they are true and the person says them: a real deadline they give you is fine, a made-up one costs their trust. Fear works only with a real problem and a fix the viewer can do; never invent a threat.

Checked by `unbacked claim`: words on screen (a card, a sticker, a title's own text) that claim scarcity, a deadline, a guarantee, a result, praise or a number that nothing the person said holds. For a script you draft before they record, script-craft's rule holds: ask for the fact, never invent it.

## Decide first

1. **Who it is for, and what they want.** One viewer and one desire from the list below.
2. **What they get.** Ask "so what?" of every feature until you reach the gain they feel: not the drill, the hole in the wall, and not the hole, the shelf of books.
3. **The one thing they should do at the end,** and what they get for doing it.

## The rules

| Rule | Why | Checked by |
| --- | --- | --- |
| Open on a hook word: in the first 1.5 seconds of the first line, a number, a question they answer yes to in their head, a name they know, a strong opener (how, why, stop, free, new, finally, if you) or a word for what they want. | About six in ten people read only the headline of an ad, and a reel's first second is its headline. | `hook word`. The cut that opens late or on a warm-up: `edit sense`. A script you draft: script-craft. |
| Speak to a core desire: tie the hook to one of the wants people are born with, or one they learn. Say which one when you show the plan. | People act on feeling and explain it with reasons after. A want they are born with moves more people than a learned one: in the book, the same books sold many times more once their titles spoke to one. | `desires`: the first beat's `sense.desires` names what it found, never a warning. |
| Lead with what they get, not with you: the viewer's gain in the first line, no logo and no intro about yourself. | Everyone watches asking what is in it for them; a reel about its maker is skipped. | None. A warm-up at the start: `edit sense` warm-up. |
| Specific beats vague: a figure they gave, a named thing, a picture in words ("pull it out of the oven two minutes early" over "cook it right"). | Specific words make a picture in the head and read as true; vague words make none. | None. A number they did not give: `unbacked claim` on screen, script-craft in a draft. |
| Clear beats clever: say what it is and what they get; no pun that needs a second look. | Most people only glance, and a clever line loses every one of them. | None. |
| Short words, short sentences, and "you": about eleven words a sentence at most, mostly words of one syllable. | Being understood is the first rule of all; a line that needs effort is skipped. | The words on screen: `type sense` long line. |
| One ask at the close: one action they can take now (comment a word, tap the link, follow), said plainly, with what they get for it, last. | Each extra ask splits the few who act, an ask with no action gets nothing, and the last thing said is remembered best (the P.S. of a letter). | `two asks`, `vague ask`, `no benefit`; an ad with no ask at the close: `no ask`. |
| Comment and one word: "Comment GUIDE and I'll send you the checklist" is the ask Studio's reels use, and the end card shows that word big on a Comment button. | One word is easy to type, and a card with it on is hard to miss. | `comment what` (comment or DM with no word to send). |
| Make acting easy: say exactly how, and that it takes a second. | People put off whatever takes effort; every step lost is a viewer lost. | None. |
| Proof, honestly: a real figure they gave, a client's own words they shared with you, a demo on screen. | A claim nobody backs is not believed, and a backed one carries the rest. | Proof on screen they did not give: `unbacked claim`. |
| A face looking at the camera in the first frame. | Faces pull the eye before anything else. | None: Studio's reels open on the person. |

## The core desires

The hook speaks to one of these. Studio names the ones it finds in the first line (`sense.desires` on the first beat); when it finds none, read the line yourself and name one.

| Desire | Kind | Words that often speak to it |
| --- | --- | --- |
| to live long and stay healthy | born | health, gym, body, energy, sleep, younger |
| to enjoy food and drink | born | food, dinner, recipe, taste, coffee |
| to be free of fear, pain and danger | born | safe, risk, pain, scam, and anything that goes wrong (soggy, stuck, broke) |
| love and attraction | born | date, partner, attractive |
| a comfortable life | born | home, relax, weekend, freedom, travel |
| to win and get ahead of others | born | win, best, beat, grow, viral |
| to care for and protect the people they love | born | kids, family, parents, pets |
| to be liked and approved of | born | friends, followers, respect, confidence |
| to know what is going on | learned | learn, news, truth, data |
| curiosity | learned | secret, nobody, hidden, discover |
| to be clean | learned | clean, mess, germs, tidy |
| to save time and effort | learned | faster, minutes, automate, shortcut |
| ease and convenience | learned | easy, simple, anywhere |
| quality they can count on | learned | reliable, proven, durable |
| to look good | learned | look, style, skin, outfit |
| to make or save money | learned | money, income, clients, an amount |
| a bargain | learned | free, discount, deal, price |

## A warning from the plan

The words of the hook and the ask are the person's. Never write new words for them in a title, a card or the captions.

- **`hook word`:** make a line that starts strong the hook, or start the reel on the strong word when it comes later in the first line; otherwise tell them what is weak and offer a retake of the first line.
- **`two asks`, `vague ask`, `comment what`, `no benefit`, `no ask`:** keep one ask out of what they said (leave the others out of the cut and off the end card), or offer a retake of the last line: "Comment one word and say what you send them for it".
- **`unbacked claim`:** take the claim off the card or the title, or use their own words for it; when it is true, ask them to say it or to confirm it first.

Tell them what they will see or hear ("the reel now starts on the question", "the end card asks for one thing"), never a rule. What the person asked for wins, unless it would put a claim on screen they cannot back.

## Gate rules

```gates
@score {"threshold":7,"rules":{"desire-hook":{"weight":3,"must":true},"one-ask":{"weight":2,"must":true},"backed-claim":{"weight":3,"must":true}}}
desire-hook | hook | pitch:hook word | Move a specific benefit, question or number to the opening 1.5 seconds. | The first words must give the viewer a reason to stay.
one-ask | close | pitch:no ask,two asks,vague ask,comment what,no benefit | Re-describe the close as one specific action and its stated benefit. | A single concrete action gives the viewer a next step.
backed-claim | beat | script-sense | Re-describe on-screen claims with the words actually spoken. | An offer needs evidence in the take.
```
