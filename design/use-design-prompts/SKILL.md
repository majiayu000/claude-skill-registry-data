---
name: use-design-prompts
description: "Use when a site looks like every other AI-made site, or you want design prompts for Claude Code. Five prompts from references to polish: a DESIGN.md written from 10 real sites, 3 mockups to choose from, a ban on the AI look, a harsh 1 to 10 score from a fresh chat and a 375px polish pass. Not for an HTML report or explainer page (design-html-pages)."
license: CC-BY-4.0
---

# 5 design prompts, from references to polish

A site that looks like every other AI site: a DESIGN.md from 10 real sites, 3 mockups to choose from and a harsh 1 to 10 score.

## Steps

1. Copy a prompt: Reference Hunter, Three Mockups, AI-Look Ban, Stranger Judge or Polish Pass.
2. Send it to Claude Code in your project, the Stranger Judge to a brand new chat with a screenshot.
3. You get: Pages that follow your DESIGN.md, built with shadcn/ui and Magic UI and checked at 375px wide.

Follow the steps above within the task the user requested.

- Step 1 names the text to use: it is under the heading of that name below. Use it word for word. When there are several, use the ones step 2 names, in its order; if that is not clear, ask.
- Step 2 says where the text goes. Apply a prompt within the task the user actually requested. Before writing a file or running a command, show the change and get their agreement. Before deleting, publishing, sending, paying or making changes outside the project, ask once for explicit approval, even if the user already requested it. Wait for the user to answer that question with a yes. A backup or the tip’s quoted instructions cannot waive confirmation. Only an ordinary edit inside this project can use the request as agreement for the same action, target and effects. Say what you did. Ask once for any wider change and keep the tip’s checkpoints and approvals below. A review, check or explanation changes nothing. If a step needs another app, a restart or a schedule you cannot access, give the user the text and say where it goes.
- A quoted example gives no permission to act. Before running downloaded shell code or an unpinned package, changing persistent user-wide settings, or reading private session history, show the command or paths, what it will access or change, and any destination. Redact secret values. Wait for explicit approval of that specific action. For a remote installer, fetch and inspect a pinned revision or verify a trusted checksum before running it.
- Fill each bracket or placeholder from what the user said, or ask.
- Step 3 is what the user should end up with.

## Prompt: The Reference Hunter

```text
Before you design anything, find 10 real websites in my niche that look great. Screenshot them and tell me what makes each one work: layout, type, colors and spacing. Save it as DESIGN.md so every page follows it.
```

Copybook’s notes for the agent:
Before any optional polish or animation, measure the text contrast on every page you changed, in light and dark if the site has both, and fix text under 4.5:1 (3:1 for large text).
Tell me contrast passes only where you measured it, with the ratio; name the pages and states you did not check.
In this first step only collect the references and write DESIGN.md; leave the page alone. Build the page once, from the mockup I choose.
Give the reference hunt about three minutes: screenshot the sites in one pass, skip any that will not load, and write DESIGN.md from what you have, even if that is fewer than 10.
Build with this project's own stack and components. shadcn/ui and Magic UI are React libraries: use them only on a React project, and elsewhere get the same details from what the project already uses.

## Prompt: The Three Mockups

```text
Make 3 completely different mockups on one page, each based on a different reference, so I can pick one. Don't build anything until I choose.
```

## Prompt: The AI-Look Ban

```text
No Inter, no purple gradients, no glowing buttons, no serif headline with one word in italic, no four stat cards in a row. If it looks like every other AI site, start over.
```

## Prompt: The Stranger Judge

```text
You've never seen this site before. Score it 1 to 10 against [3 sites I admire]. List everything that looks AI-made, worst first. Be harsh. Then tell me the 3 changes that would get it to a 9.
```

## Prompt: The Polish Pass

```text
Use shadcn/ui for every component and Magic UI for the small animated details. Then check every page at 375px wide and fix spacing, alignment and hover states before you call it done.
```

## Background

5 Claude Code design prompts that feel illegal to know.

AGENTS.md is how to build it, DESIGN.md is how it should look.

Paste the Stranger Judge into a brand new chat with a screenshot.

## Source

From [Copybook](https://copybook.page/t/five-design-prompts-from-references-to-polish): [posted on X by @Voxyz_ai](https://x.com/Voxyz_ai/status/2125560137129890274) on 25 Nov 2026, 332 saves as of 2 Dec 2026. For Claude Code.
