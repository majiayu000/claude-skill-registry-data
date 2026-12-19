---
name: research-and-attack
description: Research a business question deeply, draft an answer, then have fresh agents attack it from several angles and fact-check it against the code before anyone acts on it. Use for go-to-market, sales, marketing, pricing, positioning, competitor, customer-feedback, "how do we get customers", "how do we convert these leads", "what should we build to sell more", "research X and make a plan", "be thorough", or "attack this plan / find holes / poke at it". Also use when the owner asks to re-check or harden a plan or a section already written. Not for code changes (issue-intake) or a single claim (verify-claim).
---

# Research and attack

A plan that was never attacked carries the author's blind spots. In the session this skill came from, a first draft set a target that needed 3 times the normal conversion rate, offered a refund the Terms forbid, and claimed two product gaps that the code showed did not exist. Each was caught only by a fresh agent that saw the draft and the source, not the reasoning. The loop below is how that work gets done on purpose.

The shape: **ground, ask once, research in parallel, check, draft, attack, verify the attack, revise, attack the pages, publish.**

## 1. Ground in what exists

Before any web research, learn what the product already does, charges and promises. Read the product doc, the landing copy, the billing or pricing code, and the module notes. Run one code-inventory agent (template in `references/agent-briefs.md`) for anything you can't read quickly: signup and trial, payments, onboarding, emails, referral, lead capture, analytics, the compare page.

Why first: research that doesn't know the product recommends building what exists and selling what is missing.

## 2. Ask the owner once, only what changes the plan

Batch everything into one question set with a recommended default each. The usual blockers:
- **Who the leads are.** Inbound or a list we built. This decides warm follow-up versus cold-outreach rules.
- **Can we take money today.** Payment provider status, trial state.
- **Who executes and how many hours.**
- **Where the output goes.** Shareable doc, team page, or chat.

Everything else gets a sensible default you state in the output.

## 3. Find skills, then research in parallel

Look for installed skills that fit (marketing-plan, cold-email, pricing, customer-research, competitor-profiling, launch, referrals, onboarding). If the user asked you to, or the domain has none, search the skills registry (`npx skills find <query>`), check installs and source, and install the best global pack (`npx skills add <owner/repo> -g -y`). Name the skills you used in the output.

Then launch independent research agents in one message, all in the background:
1. **Market and competitors.** Pricing, trials, who they target, how they got early customers, complaints and switching triggers, where the buyers gather, and seasonality.
2. **Tactics with benchmarks.** How companies at this stage convert, timing, deliverability and legal rules, trial-to-paid numbers. Every number needs a source.
3. **Voice of customer.** Real quotes from Reddit, X, reviews and forums: pains, tools, attitudes, price and switching. Load `customer-research`.
4. **Feature gap.** What we lack, what only we have, and what not to build, checked against the product docs.

Briefs are in `references/agent-briefs.md`. Each brief gives the objective, scope, an output cap, URLs per claim, UNCONFIRMED marks, and a stop condition. Never pass `model:`. Subagents run on the session's model.

**Blocked sources.** Agents usually cannot fetch Reddit, Capterra or G2, and the browser often blocks Reddit too. A Google `site:reddit.com …` search, read with `get_page_text`, still returns thread titles and snippets: label them "Google snippet". X rarely has small-business owners talking shop, so say so rather than padding with noise.

## 4. Check what the agents hand back

Treat every subagent claim as inferred until you have looked yourself. Spot-check the claims the plan will rest on: prices, payment status, what the product can and cannot do, and dates. Use grep or a file read, then tag each one `[V]` with its receipt.

**Absence claims fail most often.** "There is no X" and "X is copy only" were wrong twice in the source session. Product docs phrased things loosely ("typed in by hand" meant "paste a transcript"). Before saying a capability is missing, open the UI component or route that would hold it, not just the doc.

For a company whose code you can't read, the same rule needs the running product or its own help pages. A plan list, a feature-flag file or marketing copy that doesn't mention a feature is not evidence that it is missing. "Only X does this" needs every rival's own documentation opened; until then write "X does; N others not confirmed".

When a browser is available, look for yourself instead of asking the owner to check or asking leave to look. Viewing public pages needs no permission. Signing up, sending a form or contacting anyone does.

Counts that live only in the database (users, trials, leads) stay unverified unless the owner confirmed them. Say so.

## 5. Save the research, then draft locally

Research is kept, never left in the chat or a temp folder. Create
`research/<YYYY-MM-DD>-<short-slug>/` in the project root (or the folder the
project already uses for such notes) and write:
- `sources.md`: every URL used, one line each on what it supports, date read.
- `findings.md`: each agent's hand-back, trimmed, with its `[V]` or UNCONFIRMED marks.
- `draft.md`: the draft below.
- `attack.md`: added in step 7 (angle, finding, verdict, change made).
Update the same folder when the question is re-opened; do not start a second one.

Write the draft to `draft.md` in that folder: facts, target, moves, offer, channels, product changes, positioning, and weekly numbers. The attack agents read this file. It also means the published version can carry the fixes rather than patches.

Ground the target in funnel math with sourced rates. Count only what the business counts, such as cash collected, never promises.

## 6. Attack with fresh agents, several angles at once

Launch 4 attackers in one message, in the background. Each reads only the draft file and its own sources, never your reasoning. Each defaults to "the plan fails" when unsure. The angles:
- **The buyer:** a skeptical customer in their actual season. Would they open, reply, switch and pay? Legal fears, trust, timing.
- **Money:** price against competitors, the offer against what is already promised publicly, payment path realism, target arithmetic, refunds, tax and renewal law.
- **Execution, legal and code reality:** every product claim checked against code with file and line. Promises against the Terms and landing, consent, unsubscribe and sender domain, and whether the team can do it in the time.
- **Pre-mortem and strategy:** "it's 3 months later and it failed, why?" Ranked causes, the wedge, the audience, channel order, missing channels.

Briefs are in `references/agent-briefs.md`.

## 7. Verify the attack, then revise

Write each attacker's findings to `attack.md` in the research folder as they come in (angle, finding, your verdict after checking, change made).

Attackers are wrong sometimes too. For each finding that would change the plan, check the decisive fact yourself. When a finding contradicts something you said earlier, say so out loud: what you said, what is true now, and which side had a receipt.

When an attacker's fix would change a public promise (price, deadline, refund, lock-in), don't adopt it silently. Make it an owner decision with a recommendation.

Revise the draft. Keep a table of what the attack found and what changed, because the owner wants to see the plan was tested.

## 8. Attack the pages before they go live

Writing the page adds claims the draft never had. Any new section that makes claims gets its own two-agent round on the finished file, before it is published:
- a **cold fact-check** of every claim against code and sources, verdicts CONFIRMED, PARTLY or REFUTED
- a **domain-expert attack** for wrong rankings, contradictions between rules, missing levers, and rules too vague to act on Monday morning

Apply the fixes. Correct the same claim everywhere it appears: page, doc and checklist. Leave a dated correction note in the doc.

## 9. Publish

- **The plan, for people to edit and comment on:** a shared document if the harness has one (in Claude, a Claude Doc, filled from the checked file once the gate below passes), otherwise a markdown file in the repo or scratchpad. Include an as-of date and a sources list, an Attack section (angle, finding, severity, change made), and open decisions with a recommended default each.
- **For a team that has to act on it:** a separate visual page. Include the one-line message, do and don't rules with evidence tags, a calendar, a checklist with owners, copy-ready scripts, objections, a competitor cheat sheet and a weekly scoreboard. Where the page can keep shared state (in Claude, an artifact with the `db` and `user` capabilities), let the team tick tasks and fill the scoreboard. Do one functional check after publishing: write a probe, read it back, delete it.
- Pin facts to the product's own words: real prices, real promises, the brand palette.

**Gate, in the turn you publish.** Write these four lines with their answers; publish when all four are filled:
1. Readers: who can open this, outside guests included.
2. Private: searched the file for call notes, client figures and names, and security findings. Result.
3. Claims: the fact-check of this exact text is back and its fixes are in. If the owner needs it before the step 8 agents are back, publish only the lines you checked yourself, say which are held back, and finish the round and its fixes after.
4. Copies: every output that repeats a changed fact (page, document, PDF, film, captions), each fixed or named to the owner as out of date.

## 10. Close

Tell the owner, in plain words:
- What exists now, as links on their own line.
- What the attack changed.
- Any earlier claims of yours that turned out wrong.
- Open decisions, each with a default.
- What you could not verify.

Give the path of the saved research folder on its own line. Save a one-line project memory pointing at the doc, the research folder and the business state it rests on, such as payment status or lead counts.

## Cost note

Steps 3 to 9 spawn about 10 agents. That fits a plan someone will act on for weeks. For a quick question ("what does competitor X charge?"), answer directly and skip this skill.
