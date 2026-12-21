---
name: icp-builder
description: >
  Work out who the product is for: the ICP assumptions on the PMF map.
  Use when the founder says "define ICP", "ideal customer", "target audience", "who should I sell to",
  "who is my customer", "customer persona", wants to add, change or rule out an ICP,
  or when the playground prompt asks to suggest ICPs.
allowed-tools: Read, Write, Edit, Glob, Bash, WebSearch, AskUserQuestion, Task
---

# ICP Builder

"Who is it for" is the first market assumption and the one every later card hangs from. The goal is not a persona document. It is two or three sharply different guesses about who has this experience and feels it hardest, each honest about how little is known, with the weak ones visibly ruled out.

## The frame

An ICP is built in three layers, in this order. The first two are the person; the third is which of those people to go after.

1. **What they experience** (`experience`). What they see happening in their world that they call a problem. It is their interpretation of reality, in their words, and it is observable: "Lots of tasks get done every day and nothing important moves."
2. **How it makes them feel** (`feeling`). One named emotion, then how they would put it: "I feel anxious: I lie awake before payroll wondering what I missed."
3. **Who exactly** (`name`, `who`, `trigger`). Of everyone who has that experience and that feeling, the ones worth pursuing: role, company, place, what they use today, the event that just changed things, and why they can act (they hold the budget, it is already on their agenda).

Lead with the experience and the feeling. Firmographics come last, because "CFOs at pre-IPO companies" describes where to look, not why anyone would buy. Many founders arrive with the third layer only. Take what they bring, then pull the first two out of it.

### Getting each layer right

**The experience is theirs, not the founder's.** Founders tend to write their own diagnosis ("they lack a system", "their tooling is fragmented") or their solution ("they need automation"). The customer does not see a missing system. They see the fourteen browser tabs and the report that is late again. Write what a camera would record and what they would say about it.

**The feeling names an emotion, then says it their way.** Always in this shape:

> I feel [emotion]: [how they would say it, with what it costs them].

"I feel anxious: I can't sleep the night before a board meeting." "I feel ashamed: my team can see I don't know my own numbers." "I feel resentful: I built this for freedom and my family gets what's left."

The emotion comes first and it is explicit, because a card that only describes a situation ("too busy, nothing moves") has skipped the feeling, however vivid it is. Take the word from the wheel of emotions, and go to the outer ring, where the words are specific:

| Core | Prefer one of these |
|---|---|
| Fear | anxious, worried, insecure, exposed, helpless, overwhelmed, dread |
| Anger | frustrated, resentful, bitter, let down, humiliated, powerless |
| Sadness | disappointed, discouraged, lonely, guilty, ashamed, empty, defeated |
| Disgust | embarrassed, disapproving of myself, fed up |
| Surprise (bad) | blindsided, confused, shocked |

Rules for the word:
- One emotion. If two fit, choose the one that would make them act. "Overwhelmed, frustrated and dissatisfied" is three guesses, not a feeling.
- Not a placeholder. "Bad", "uncomfortable", "stressed", "pain" and "struggling" name nothing; ask what kind.
- It must follow from the experience on the same card. Late reports make someone anxious or ashamed, rarely lonely.
- In the founder's language, the same shape holds: the phrase for "I feel", the emotion, then their words.

The second half is theirs: first person, the words they would use out loud, and the personal cost. If research found their own phrasing, use it. If you are inferring the emotion, it still gets named, with `evidence` at 1 and `scoreWhy` saying the feeling is inferred.

A feeling alone is weak: half the world is overwhelmed. The experience makes it specific; the feeling makes it urgent. The card needs the pair.

To get there in an interview, each follow-up picks up the founder's exact last answer. Not "why does that matter?" but "when a patient cancels at 8am, what happens to her next hour?". Five rounds at most. If you have not reached a real feeling, keep the deepest answer, set `evidence` to 1, and add an open question saying it needs a real conversation to confirm.

**Who exactly is findable and ready.** The name plus the filters point at real, reachable people: you could find ten this week. Role alone is never enough. A `trigger` (a new hire, a funding round, a lost client, a regulation) is what separates people who have the problem from people who will act on it now.

**It differs from its siblings** in kind, not in wording. Three job titles in the same company is one ICP. Two groups with the same experience and feeling but different filters are one ICP with a choice to make.

### Check before it reaches the map

Before you write any ICP to the map, yours or one you are rewriting, hold it against the frame and fix what fails. This is a loop: draft, check, rewrite, check again. Do it silently; the founder sees the result, not the drafts.

1. **Experience:** would they recognise this as their own description? Is there any diagnosis, cause or solution in it? Is it something they observe?
2. **Feeling:** does it open with "I feel" and one named emotion from the wheel, not a placeholder and not a list? Is the rest in words they would say out loud, with a personal cost? Does that emotion follow from that experience?
3. **Who exactly:** could you find ten of them this week from the name and the filters?
4. **Why now:** is there a trigger, or another reason they would act now and not next year?
5. **The pair holds:** read experience and feeling together. Does one follow from the other?
6. **Each field holds its own layer.** Nothing about the experience or the feeling has leaked into the filters, and the filters are a short list, one per line (see the writing rules in `pmf-map`).

If a layer cannot pass because you are guessing, it still goes on the map, with `evidence` at 1 and `scoreWhy` naming the layer that is inferred. A fast draft is allowed to be a guess. It is not allowed to hide that it is one.

When the founder asks you to "check this ICP against the frame" (the playground has a button for it), run the same checks on their card, rewrite only the layers that fail, keep their meaning, and say in one line which layers you changed and why.

### Who decides, who uses it, how it reaches them

For most consumer products one person feels the pain, decides, pays and uses, and you reach them directly. Then these fields stay empty and the card stays simple. Fill them only when the answer is not "the same person, directly", in any kind of business:

- **`buyer`: who decides and pays**, when that is not the user. A head of operations buying for the floor team. A parent buying for a child.
- **`user`: who uses it**, when that is not the buyer.
- **`channel`: how it reaches them.** One of three types:
  - `direct`: the founder sells or markets to them. The default.
  - `person`: someone who has to say yes first, such as a reseller, a coach, an agency or an employer. Name them in `channel.name`.
  - `platform`: a marketplace or app store that nobody decides for, such as Wolt, Salesforce AppExchange or the App Store. Name it in `channel.name`.

Check all three for every ICP, B2B or B2C. A delivery idea is consumer-facing and still lives or dies on a platform.

**When the buyer is not the user,** the experience and the feeling on the card belong to whoever you named in `name`. Say in `who` which of the two that is, and expect the value proposition to need a message for each.

**When the channel is a person,** they have their own pain and their own reason to say yes or no, so naming them is not enough. If the founder has to win them over, add them as their own branch beside the customer, with `who` saying which customer they are the channel for. Test the customer branch first unless there is no way to reach the customer without the partner: a channel that works delivers people to an offer, it cannot make them want it.

**When the channel is a platform,** there is nobody to interview, and it is often the largest risk in the idea. Write it where it will be seen:
- `channel.risk`: what the platform could do to the founder. Its commission against their margin, whether customers can find them inside it, what happens when it changes ranking or rules, and whether the platform could offer the same thing itself.
- `sceptic`: include the dependency in the case against.
- `evidence`: score it lower than you otherwise would, and say so in `scoreWhy`. An assumption that holds only while someone else's algorithm cooperates is less known than it looks.
- `openQuestions`: add the one fact that would settle it, such as the real commission or how listings are ranked.

Do not fold a customer, a price and a channel into one card's name ("owners, sold through coaches at $3,600"): a failed test will not say which part failed. If the founder brings such a bundle, keep it as they wrote it, and add a clean card beside it with the channel in its own field.

## Two ways to run

Ask which the founder wants if they have not said, or follow the mode the calling skill is already in.

### Fast draft (no questions)

For founders who want to see the map first and correct it. Also the mode for prompts pasted from the playground.

1. From the idea and anything else you know, generate **six to eight** candidate ICPs that are different kinds of people. If the founder has given you a brief, call notes or sales data, start there: the segments that have actually bought or stalled are candidates before any you invent, and what happened to them goes on the card as findings (see `assumption-research`).
2. Cut to **three**. Rule out on: cannot be reached, no sign they spend on the problem, pain is real but mild, buyer and user are different people with no path between them, or simply a weaker version of another candidate.
3. Put the three on the map as `guess`, your first pick as `chosen`. Add the two or three most instructive cuts as `ruledOut` with the reason in `scoreWhy`. A map that shows only survivors teaches nothing.
4. Write each survivor in the frame's three layers, run the check, and where a layer is your inference set `evidence` to 1 and say so in `scoreWhy`. For each survivor, fill `buyer`, `user` and `channel` wherever the answer is not "the same person, directly".
5. State the assumptions you made in your reply, in one line, so the founder knows what to fix.

When the map already has ICPs and the request is for one more, add one that is a different kind of person from those already there.

### Interview

For founders who know things you cannot guess. Goals, not a script: ask only what you still need.

1. **The product**, in a sentence or two, if the map has no idea yet.
2. **What they experience.** What does the person this is for see happening that they would call a problem? If the founder starts with a role instead ("CFOs"), take it, then ask what that person is living through.
3. **How it makes them feel**, pursued as above until there is a named emotion. If the founder describes more situation instead ("they're swamped"), offer two or three emotions from the wheel to choose between.
4. **Who exactly.** Of everyone who feels that, which ones: role, company, place, and what just changed for them.
5. **Who is involved.** Only if it is not obvious: does the person with the pain also decide and pay, and does anything stand between the product and them?
6. **Two more guesses.** Offer two or three contrasting candidates of your own plus "I have my own". Drill each once or twice; the founder knows the pattern by now.
7. Show the candidates on the map and ask whether to research them.

Interview rules:
- Ask with the AskUserQuestion tool, one question per turn, then end your turn and wait. The founder's real answer decides what comes next. Never answer for them, however sure you are.
- Every question offers **"Not sure (needs research)"**. When picked, add an entry to `openQuestions` with enough context to act on later, and move on. Uncertainty is data; do not push for a guess.
- Make each question stand alone. "Which type of clinic owner feels a cancelled slot hardest?" not "Which type?".
- Use what you already know. Do not ask what the map or the conversation already answers.

## Research

After the candidates are on the map, offer to research them, or do it straight away in fast mode when asked. Follow `assumption-research`: one researcher and one sceptic per ICP, strict evidence rules. Research fills `findings`, `language`, `channels` and `sceptic`, and moves `evidence`.

## Choosing

Recommend one ICP to pursue first and say why in a sentence: usually the one where the feeling is sharpest, something just changed, and the people are easiest to reach, not the biggest market. Then name the assumption about that ICP you trust least. Do not end with "trust your gut". If the founder disagrees, it is their call and their map.

When the person named on the card answers to someone, find out how that person measures them, and note it in `who`. The value proposition will need it.

## Saving

Write to `pmf/map.json` and build through the `pmf-map` skill after each meaningful step (candidates formed, research done, choice made), so the founder watches the map grow. Report in three lines or fewer.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: adi@adidacta.com
