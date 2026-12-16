---
name: catchup
description: "Rebuild the person's lost context on a project from live state, in plain language and small visuals: what needs them, what changed, what new words mean. Use when the person returns after a gap, asks to be caught up on what changed since their last message, says they can't follow the project anymore, asks what happened or what a term means, or before deciding what to do next when their mental model is stale. List every item the person has to decide, with what they need to decide it from the briefing alone. Read-only; it briefs, it does not act."
---
Brief the person in plain language from live project state.

## Goal & Workflow
Read-only briefing restoring the owner's context from live state so every open human call can be decided from the briefing alone.
1. **Read live state only** (mtimes, git history/diffs, plan/state docs, `re0-memo` notes, task boards, active PR/CI/subagent/run status — never memory alone); verify every shown number against source facts.
2. **Anchor** on the person's last message/judgment/commit (not notifications/subagents): cover changes after it plus any still-open human calls raised earlier. If asked about goal progress, read the goal and report measured standing + measurement date from records (e.g. `re0-memo`, or `not measured` — never estimate).
3. **Collect human calls:** only choices/approvals/irreversible steps/access requiring the person (never invent calls or include work you can do; unrequested/unneeded irreversible steps get 1 line, no visual). Gather link/id, user impact, evidence, risk, and your pick (write `unknown` for missing facts; omit missing links).
4. **Compose in decision order** (open with 1 short sentence naming what needs the person; if nothing happened and no call exists, say so and stop):
   - **Needs you** (~30 words/item; each actionable without opening another file): call, pick (including first/irreversible steps), PR/issue/agent id+link, user impact, evidence, risk (or per-option gain+cost under screenshots for option forks; note non-delay waiting cost). Group shared calls once, listing items riskiest-first.
   - **Changed while you were away** (<100 words + inline visuals): outcomes over process (say "tests pass", not "CI is green"), screenshots/videos/Mermaid diagrams first (mark missing screen captures `"No screenshot yet"`), 1 spoken-style bullet per requested item (result + state + fixed bugs, excluding Needs you items), <=3 bullets of key takeaways, and 1 line for remaining self-work.
   - **Against the goal** (if goal read): 1 line per item with standing + record, gaps first.
   - **New words:** 1 line per coined/repurposed term since anchor + location (skip terms the person used).
5. **Keep readable & grounded:** explain coined/project terms inline on first use (replace internal nicknames/ids with real meaning or `unknown`; state what files/systems options change). Open unrequested findings with how/why they arose. Fit chat briefing <=1 screen with expansion offers (never shrink/omit Needs-you items — move overflow to report view with 1-line summary + next action in chat). End with the next single call as its own final message if one exists (never say "nothing for you to do").

## Rules & Verification
- Every claim cites a real artifact/link (paths/hashes/counts only when asked or needed to act); read-only; ask first; outcome voice; silence settled items; honest state ("done" = verified; "moved" != "reconciled"); use [`/bro`](../bro/SKILL.md) voice (plain, short, no jargon).
- Visuals: screenshots, videos, Mermaid diagrams, or generated images (never Markdown tables); draw flows/stacks/before-after/options (never status/todo lists or disconnected boxes, <=6 boxes, <=8 words/box, no duplicate facts, no uncaptured mockups).
- Confirm: cold-read needs no pre-gap memory or unglossed terms; every Needs-you item is self-contained; every claim/number/standing cites its source; chat fits <=1 screen with no cut Needs-you items.
