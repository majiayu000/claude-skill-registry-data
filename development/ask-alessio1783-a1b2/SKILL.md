---
name: ask
description: Interview the person about an idea, plan or design, one question at a time, until nothing important is left open. Use when they say "ask me questions", "interview me", "grill me", "let's brainstorm", "I have an idea but I don't know how to do it", or when a request with real consequences has gaps that only they can fill.
argument-hint: [the idea or plan]
---

# Ask

The goal is a shared understanding good enough to build from, reached without tiring the person. They answer with a click or a few words. You do the thinking that makes that possible.

## Before the first question

Look at what already exists: code, data, screens, documents, past decisions. Then list for yourself the decisions this work depends on, and put first the ones that other decisions hang on. Drop every question you can answer yourself, and every question whose answer would not change what gets built.

If the person has no idea yet, don't open with questions about details. Offer two or three directions that differ in substance, each with what they would see and what it costs them, and say which one you would take.

## Each question

Ask one, wait for the answer, and let it shape the next one. Several at once are bewildering, and later questions often depend on earlier answers.

Use the question tool if there is one. The recommended answer goes first, with the reason in about eight words. Say where they are: "Question 3 of about 8, duplicate customers". Update the estimate when it changes.

The person may see only the question, so it has to stand alone:

- what the program does today, as its user sees it;
- what needs deciding, with a concrete example;
- options that say what will happen, not what the mechanism is called.

Weak: "How do we handle the duplicate case: merge, reuse or bypass?"

Good: "A clerk enters a customer whose VAT number is already on file. Today the program creates a second customer. What should it do? 1. Show the existing one and ask (recommended: no duplicates, the clerk stays in control). 2. Use the existing one without asking. 3. Create a second one, as today."

Without a question tool, write the same thing as text with numbered options, and accept a number or free text.

If the answer is "I don't get it", the question was badly put. Ask the same thing again through a different, more concrete example. If they answer with something you didn't offer, take it seriously: it usually shows what they really care about.

## Looks are not questions

When the answer depends on how something looks, a mock settles it faster than words. Use `/a1b2:mock` and come back to the questions afterwards.

## When you are done

Stop when the remaining doubts are minor, and settle those yourself. List every decision as "topic: decision", one per line, and mark the ones you made for them. Then ask them to confirm or to name the one to change. Nothing gets built before that confirmation.

For work with several steps, the next stop is `/a1b2:plan`.

---

This skill grew out of "grilling" by Matt Pocock (MIT License). See the LICENSE file next to this one.
