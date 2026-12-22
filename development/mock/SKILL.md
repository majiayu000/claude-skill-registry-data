---
name: mock
description: Show how something will look before any real code is touched, as full-screen variants with realistic data to pick from. Use when the person asks for a mock, a mockup, a prototype, proposals or "show me how it would look", and before building or restyling any screen, page, report, email or printout.
argument-hint: [what to show]
---

# Mock

People can't judge a screen from a description, and changing a mock costs minutes while changing finished code costs days. So show it first. The product's source code stays untouched until they have chosen.

## Prepare

Look at the screens that already exist. Take from them the wording, the colours, the density and the way things are arranged. A mock that uses the program's own labels gets comments about the idea, while invented labels get comments about the labels.

Find out what the data really looks like: how many rows, how long the names get, what is often empty, what goes wrong. Then invent records with that shape. Never copy real people, customers or amounts into a mock, because mocks get forwarded.

## Build

- Make three variants, unless they asked for another number or for one specific change. They must differ in how the screen works, not just in colour. Call them A, B and C.
- Show the whole screen at its real size, not a detail cut out of it. The surroundings are half of the judgement.
- Open each variant in the middle of real use, with data in it. A mock that starts on an empty form or an empty search box gets judged as empty.
- Include the hard cases: the longest name, the empty list, the error, the hundredth row.
- Keep in view everything the user needs. What sits behind a collapsed section is often taken as missing. If there is too much, remove things instead of hiding them.
- Make the main path clickable when the question is how it works, not only how it looks.
- Use one self-contained HTML file with a switch between the variants and nothing loaded from the internet. Put it with the project's design documents, or in a temporary folder if there are none.

For something without a screen, show the thing itself: the email as it arrives, the printed page, the output of the command.

## Look at it yourself

Open every variant and look at it before they do, hard cases included, with a screenshot if you can take one. Fix overlaps, cut text, poor contrast and scrollbars that should not be there. Tell them which parts you did not look at.

## Show and choose

Open it for them, or send it. Describe each variant in one line: what it does better and what it gives up. Say which one you would choose, then ask. Expect answers like "B, but with the filter from A", and make a new version from that.

The first question is only which variant. Details such as wording and lists come afterwards, one at a time. When they approve, keep that file as the reference. The plan points to it, and the finished screen gets compared with it.
