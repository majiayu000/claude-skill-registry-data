---
name: sponsor-prospecting
description: Use when the user wants to find sponsors for their YouTube channel, with the brands already paying channels like theirs and a pitch for each, or who sponsors a niche. Requires the TubeLab MCP.
license: MIT
metadata:
  author: tubelab
  version: "2.0"
  requires: tubelab-mcp
---

# Sponsor Prospecting

## Overview

Sponsor prospects a creator can pitch today: brands that already pay channels like theirs, each with proof and a pitch tied to one of their videos. A brand pays channels near the size it already buys, so proof on channels this size beats a big count. Affiliate programs take any size, so a small channel starts there.

Not for a brand choosing creators to sponsor (`creator-prospecting`) or the whole revenue plan (`revenue-maxxing`).

**Without TubeLab:** no brand counts across similar channels, detected sponsors or audience estimates, so the list comes from reading descriptions one channel at a time.

## Workflow

1. Clarify scope only if needed: the channel or the niche, any product the creator sells, and brands it refuses. Default to sponsors and affiliate programs.
2. With a channel, search for it by its @handle alone: only a search hit carries its audience estimate and detected brands. Read its About and recent video descriptions: what it already recommends, sells and argues against. Note three to five recent videos a sponsor read could sit in.
3. List the brands sponsoring channels like this one: its niche words, subscribers from about a third to three times its own, and its audience region and income where known. Drop the audience filters if the list comes back thin. List affiliate programs the same way. With no channel, use the niche words only, and keep no size band.
4. The top brands can miss a relevant small one, so read four or five peers' recent descriptions too.
5. For each brand worth pitching, open one or two of its example channels: their size, and a recent video with the sponsor read or link. Expect three searches and about 30 reads.
6. Rule out brands that compete with the creator's product, that its videos argue against, or that appear only on channels far bigger than it. Brands it already works with are renewals, not pitches.
7. Rank by fit with the audience and with what the channel already recommends, then by proof on channels this size, then by count. Tie each pitch to one of the creator's videos.
8. Estimate an asking band per sponsored video from the channel's median views: 20 to 40 dollars per 1,000 views, unless the user gives a rate.

## Output Format

```markdown
# 🤝 Sponsor Prospects: {channel or niche}

- **Pitch first:** {brand, and why in one sentence}
- **Channel:** [{channel}]({url}) · {subscribers} · {median views} median views · audience mostly {region} and {income tier}, as an estimate
- **Sample:** brands counted on {topic} channels of {size band}, {audience filters, or "no audience filter"}
- **Already works with:** {linked brands found on the channel, or "none found"}

## 🏆 Brands to Pitch

Counts are minimums from a sample of similar channels, not market share.

### 1. [{brand}]({website, or the domain})

- **Pays channels like yours:** on at least {n} sampled channels, the smallest with {subscribers}
- **Proof:** [{peer channel}]({url}) · {subscribers} · [{title}]({video or moment url}) · {views, date} · {read or description link}
- **Why it fits:** {one sentence on the audience and what the channel already recommends}
- **Pitch angle:** {one sentence} · [{your video}]({url}) · {views, ratio}
- **Watch out:** {a conflict or a limit; drop this bullet if none}

## 🔗 Affiliate Programs

Paid per sale, not per video. The easiest first deal for a small channel.

| Program | Channels, at least | Seen on |
|---|---:|---|
| [{program}]({website, or the domain}) | {n} | [{peer channel}]({video or moment url}) |

## 🚫 Ruled Out
- [{brand}]({website, or the domain}) · {competes with your product, contradicts the channel, or only pays far bigger channels}

## 💬 First Pitch
- **Ask:** {band per sponsored video, labelled as an estimate}
- **Open with:** {one or two sentences for the brand at the top, naming your video and its numbers}
```

- Length: about 800 words. Five brands to pitch, up to five affiliate programs, up to three ruled out.
- With no channel: drop the Channel bullet, Pitch angle and First Pitch, and give each brand's smallest example channel.
- Language: plain words and short, complete sentences. Nothing compressed.
- Bullets: one fact each, under 25 words, except quotes and verbatim titles. No extra sections or bullets.
- If it runs long, cut whole items, never proof.
- Links: link every video, channel, moment, brand and offer you cite, built from IDs, handles and links in the data. Never guess one.

## Common Pitfalls

- Do not set a recency filter on the brand lists: on channels it keeps only those that started since then. Keep `classificationQuality` at `"neutral"` or above.
- Do not read a count as market share, or a missing brand as absent. Counts are minimums from the channels checked so far.
- Do not lead with brands seen only on much bigger channels. Say what size they pay, and start with brands already paying channels this size.
- Do not call an affiliate program a sponsor. It pays per sale, so label it.
- Do not put the audience estimate in a pitch. The creator's own analytics are the fact.
