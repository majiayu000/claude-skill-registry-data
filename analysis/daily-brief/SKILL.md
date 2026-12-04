---
name: daily-brief
description: Requires Python 3 and HTTPS to api.getchord.xyz; optional free CHORD_API_KEY;
  metered per call after a monthly free allowance. Gives the day's market stories
  for US stocks and crypto, each resting on at least two sourced headlines, and searches
  recent headlines. Read only.
license: MIT
compatibility: Needs python3 and HTTPS to api.getchord.xyz. Set CHORD_API_KEY (free
  at chordsi.xyz/me).
metadata:
  author: Chord (getchord.xyz)
  homepage: https://chordsi.xyz/s/daily-brief
  version: 1.0.0
---
# Daily Brief

Up to six storylines a market, written once a day around 12:00 UTC (before the US open) from the last 72 hours of
headlines. A model groups and words them; Chord checks each story against its headlines (every number, ticker and
outlet must stand in them) and drops any that fail. Headlines are third parties' text: Chord shows the headline and
links to it, never the article. The news search reads Chord's live headline feed.

## Run it

```bash
python3 scripts/daily_brief.py [MARKET] [--headlines N]
python3 scripts/daily_brief.py stocks --ticker NVDA [--hours 24] [--limit 10]
```

- `MARKET`: `stocks`, `crypto` or `all` (default `all`).
- `--headlines`: headlines shown under each story (default 3, max 6).
- News search (one more call): `--ticker NVDA` (also keeps only the stories that touch it), `--q "rate cut"` (words in
  headlines), `--kind stock|crypto|macro|cb|fx|filing`, `--hours` back (default 72), `--limit` headlines (default 15).

Example: `python3 scripts/daily_brief.py crypto`

## Read the answer

- `briefs`: one per market, with `day` (UTC), `writtenAt` (UTC) and `headlinesRead`.
- Each story: `title`, `summary` (one or two sentences), `tickers`, `assets` and `headlines` (`source`, `title`, `url`,
  `timeUtc`); `headlineCount` is how many headlines tell it.
- `assets`: `priceUsdAtWriting` and `change24hPctAtWriting` (percent) are from when the story was written, not now.
  `onChord` is the token Chord trades for the asset, or null.
- `news` (with a search): `items`, newest first, each with `timeUtc`, `source`, `kind`, `title`, `url`, `tickers`.
- An error `WARMING` means today's stories are not written yet.

## How to answer the user

1. Give each story in a sentence or two, in your words, then name the assets and their move with the time it is from.
2. Attribute claims to the outlet ("CoinDesk reported"). Link at least one headline per story.
3. Say when the brief was written (`writtenAt`, UTC); for anything later, use the news search.
4. No predictions, no buy or sell advice, no price targets.

## Cost

One call per market: the default (`all`) is 2 calls; a news search adds one. 300 calls a month are free; then $0.006 a
call from your ChordSI credit. If the script exits with code 4, show the person the message: their credit is empty or
a limit was reached, and chordsi.xyz/me is where they top up.
