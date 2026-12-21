---
name: assumption-research
description: >
  Research a market assumption with a researcher and a sceptic, under strict evidence rules.
  Use when the founder asks to "research this ICP", "find evidence", "is this pain real",
  "validate this assumption with research", picks "Not sure (needs research)", or when a
  map update asks to research a card "with a sceptic".
allowed-tools: Read, Glob, Grep
---

# Assumption Research

Desk research cannot validate an assumption. Only an experiment can. What research can do is move the `evidence` score honestly, give the founder the customer's own words, and find the reason an idea is wrong before they spend two weeks on it.

So research here has two voices, and the second one matters more.

This directory edition does not pre-approve web tools. Use whatever search and page-reading tools the session offers, ask permission when needed, and still follow every evidence rule below. If you cannot open a page, say "not found" rather than citing a snippet.

## Two roles per assumption

**The researcher** looks for evidence of both halves of the ICP: people describing the experience unprompted, and saying how it makes them feel. Then for signs it matters enough to act on: paying for imperfect fixes, building workarounds.

**The sceptic** tries to knock the assumption down. Its brief: "Assume this is wrong. Find out why." It looks for people who have the situation and do not feel the pain, cheap fixes that already work, reasons this group cannot or will not buy, and signs the pain is loud but not expensive.

When you can run subagents, give each assumption one researcher and one sceptic as separate agents, so the sceptic has not read the researcher's case. Research several assumptions in parallel. Without subagents, do both passes yourself, sceptic second, and say you did.

Never let the same pass both gather the evidence and grade it.

## The founder's own evidence comes first

Sales calls, customer interviews, signups, payments, usage: if the founder has any, it outranks anything on the web. Before searching, ask for it or read what they gave you, and put it on the map as findings with a `source` that names it ("Sales calls, Nov 2026") and no `url`.

Treat it with the same honesty as web evidence:
- Quote only words that are actually in what you were given. A summary of call notes is a `claim`, not a `quote`.
- Behaviour beats opinion. A payment is worth more than a "verbal yes", which is worth more than "they loved it".
- Count the sample. Five closes from twelve calls is a signal, not a rate.
- The sceptic reads the founder's data too, and asks what else would explain it: who referred these buyers, who is missing from the sample, what the losses have in common.

Then use web research for what their data cannot show: people outside their network, what the alternatives cost, and reasons the pattern might not travel.

## Evidence rules

These are not negotiable, because a made-up quote on the map is worse than an empty card.

1. **Open the page.** A search-result snippet is not a source. If you did not read it, you may not cite it.
2. **Quote exactly.** Copy the words. No tidying, no merging two people into one quote. Keep quotes short.
3. **Link everything.** Every finding carries the `https://` address where it can be checked.
4. **Say "not found".** If you looked and found nothing, record a finding with no `url` and no `source` that says what you looked for. Silence reads as "nobody checked".
5. **One person is one data point.** Ten upvotes on one complaint is still one complaint. Say how many independent sources there are.
6. **Complaining is not paying.** Mark separately whether anyone spends money or serious time on the problem today.
7. **Date it.** A 2019 thread is evidence about 2019.
8. **Vendors are not customers.** A competitor's marketing page shows a market exists, not that the pain does.

## What to bring back, per ICP

- `findings`: three to six entries, `kind: "for"` or `"against"`, each with `quote` and/or `claim`, `source`, `url`. Include the sceptic's best finds as `against`.
- `language`: the phrases this group uses about the experience, the feeling and themselves. If their words for either differ from what is on the card, say so: the card should use theirs. These feed the value proposition, so prefer the words that would make them say "that's me".
- `channels`: where they read and where they talk, named precisely (the subreddit, the Slack, the newsletter), not "social media".
- `sceptic`: the strongest case against, in one or two lines, written plainly.
- A proposed `evidence` score with `scoreWhy`. Be stingy: forum complaints alone are a 2. Several independent sources plus signs of spending is a 3. Nothing from desk research earns a 5.

Do not award separate "pain", "reach" or "confidence" scores. The map has two numbers per assumption and the founder owns both.

## When research changes the picture

If the sceptic wins, say so first, not last. Recommend `ruledOut` or `backup` with the reason in `scoreWhy`, and leave the decision to the founder: set the status only if they asked you to choose.

If research suggests a sharper version of the ICP (a narrower group that feels the pain harder), propose it as a new ICP beside the old one. Do not silently rewrite the founder's card.

## Saving

Write the results into the ICP on `pmf/map.json`, then save and summarize the map through the `pmf-map` skill. Report in three lines: the strongest finding for, the strongest against, and what you would do about it.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: `adi@adidacta.com`
