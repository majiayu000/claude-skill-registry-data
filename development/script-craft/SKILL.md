---
name: script-craft
description: "Write and tighten a short talking-head script for AIgent Studio so it holds a scroller: a hook that is already doing work in the first 1 to 2 seconds, details the person actually gave you, and a body that keeps moving. Use when you draft, rewrite, or audit a Studio script, and once more before you load the teleprompter. Skip it for a word-for-word recreate of a reference."
---

# Script craft

This is Studio's own writing advice for a short talking-head script, drawn from general short-form craft and from how Studio already cuts a reel (a hook, a body, a call to action, and a hook that has to land early). Use it when you draft, tighten, or audit a script, and again before you put that script in the teleprompter.

Do the work in the lines themselves. Do not lecture the person with a list of rules in the chat.

## When to leave the script alone

A word-for-word recreate must stay the reference's spoken lines, in order, as they were said. Do not rewrite those. This skill is for an original script, a remix on the person's own topic, "write me a script", "tighten this", or "check my script".

## How Studio stores a script

Keep the file format Studio already uses:

```
[hook]
...
[body]
...
[cta]
```

Put `[pause]` on its own beat where they should breathe. Aim for about 150 words a minute (a 30 second reel is about 75 words). The hook should already be doing its job in the first 1 to 2 seconds of speech.

After the craft pass, run the humanizer (`skills/humanizer/SKILL.md`, or an equivalent skill you already have) so it sounds like a person talking, not a chatbot. No em dashes. No hype words the humanizer already flags (game-changer, unlock, supercharge, seamless, and the rest). Save with `write_script`, then load the spoken lines into the teleprompter with `load_teleprompter` and tell them to click Record.

## One person, one point

If you do not already have the point of the video, ask what it is for and save that as `point`. If you need it, ask who they are talking to: what that person already knows, and what they are stuck on. Write as if you are speaking to that one person, not announcing to a room. Drop "hey guys", a long warm-up, and "in this video I will show you".

## The opening has to earn the next line

The first line has to make someone stay for the second. Name the useful thing early, and make the time feel short. In the first 1 to 2 seconds, something real should already be happening: a result, a problem they recognize, or a concrete claim they can picture. A few seconds later they should have heard one useful piece, not only a promise that one is coming.

A stall:

> Today I want to talk about how AI agents can help you run a business.

A start:

> I left my computer at home, went hiking, and the newsletter still went out.

Another stall:

> Here are some Claude Code tips you might find useful.

Another start:

> Claude Code kept rereading the same project files, so I made one skill that loads them once.

## Say the concrete thing, or ask for it

Vague lines go quiet on a phone. "I use some AI tools" is weaker than "I use Claude Code and Studio." "It made editing faster" is weaker than a time they actually lived through.

If you do not have the number, the date, the tool, or the result, ask them. Never invent a figure, a subscriber count, a dollar amount, or a before-and-after. "I run a newsletter" stays that way until they tell you how many people are on it. Then you can say the number they gave you.

## Say it for a stranger

The person watching does not know the user's team, tools or inside jokes. Use plain roles, not insider names. "We have four agents, and each one does a job" lands; "Ava runs the team, Ben does the newsletter, Cal builds and Dee hands out tasks" is a list of names nobody knows, and it reads like a list. Name one thing only when a stranger can picture it (the newsletter, the reels). If they ask for the names on purpose, use them: their pick wins.

## Prove the claim

A bold hook needs one concrete proof line right after it, from what the user told you: what kept happening, what never missed, what they did not have to do. "The newsletter never missed a send" proves "our business kept growing" in eight words. If they have not given you a proof, ask for one. Never make one up.

## Credit the people

If people set the direction or check the work (a partner, a co-founder, a team), say so in one short line ("Mike and I just set the direction"). It answers the doubt that nobody is in charge, and it is true.

## What the hook pulls on, and the one ask

[Cashvertising](../../video-ai-skills/cashvertising/SKILL.md) (ideas from Drew Eric Whitman's book) adds two things to a draft. Know which core desire the hook speaks to (to look good, to save time, money, the people they love, and the rest of its list), and end on one ask: an action they can take now and what they get for it ("Comment GUIDE and I'll send you the checklist"). Never add scarcity, a deadline, a result or a guarantee they did not give you. Studio warns about the hook and the ask again in the plan of the recorded take.

## Scenes, order and the call to action

When the video asks for something (comment a word, join, buy), the order is the claim, then the proof, then how it works, then the pitch and the call to action together at the end. The ask lands right after the pitch, never before the proof. An organic reel with no ask can still end on a loop, as above.

When the video has several scenes or places (takes made in different locations, a background swap per scene, separate pastes into an avatar tool):

- Write one short script per scene, each in its own ```script block, with about how many seconds it runs and the running total.
- Put the pitch and the call to action in the last scene, after the proof. A scene that only holds the call to action is too short to carry it.
- Keep each scene's place, time of day and order as the user set them. If a line clashes with one ("every morning" in a scene they set at night), change the line, or ask. Never quietly move their scene to another time or place to fit your line.
- Say which word each cut lands on.

## Paste-ready blocks hold only the words to say

A ```script block is what they read out or paste into a teleprompter, HeyGen or another tool, so it holds only the spoken words: no [CONFIRM], [TODO], notes, times or headings. Studio's own `[hook]`, `[body]`, `[cta]` and `[pause]` marks go in the file you save with `write_script`, not in a block meant for another tool. When a line needs their check (a detail you were not sure of), put the question in the chat above the block and quote the line there.

## Keep the thread moving

Each sentence should make the next one feel necessary. If you can drop a line and the point still holds, drop it. Warm-up, "why I am filming this", and a favourite aside that does not serve the hook all go.

Prefer short spoken lines and one idea at a time, said so someone new to the topic could follow it. A technical term is fine when it is the right word; say what it means in the same breath ("the context window, that is how much the model can hold at once").

If the person watching is about to doubt the video (this only works if you can code, this is an ad, I have seen this already), answer that doubt in the line where it comes up, not in a speech at the end.

For an ad, the call to action is last. For an organic reel, end in a way that can loop. Do not let the video feel finished before the last thing they need to hear.

## Before they hit Record

Read the script once as speech:

- Does the first 1 to 2 seconds already have a real hook?
- Does any line stall, or wander off the point?
- Did a number sneak in that they did not give you? Take it out and ask.
- Would a stranger follow every name? Is there a proof line after the hook? Do the pitch and the call to action come last, after the proof?
- Is every ```script block only words to say, with any line to check asked about in the chat instead?
- Then run the humanizer and save with `write_script`.
- Load the teleprompter with only the spoken lines, and tell them to click Record.

If they say "check my script", do this pass, suggest specific line changes, and wait for their ok before you overwrite it.

## After they have recorded

This skill is for the words, not the edit. If a recorded hook is late or a line is soft, say so when you pick cuts or walk the storyboard, and offer a retake. Do not invent words in the transcript.
