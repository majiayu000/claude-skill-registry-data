---
name: nba-season-odds
description: "Use when the user asks about an NBA team's chances over the rest of the season, in fan or analyst wording: 'will the Lakers make the playoffs', 'playoff odds for the Hawks', 'who makes the play-in', 'chance the Celtics get the 1 seed', 'title odds for OKC', 'who wins the West', 'the lottery race', 'who has the best odds at the first pick', 'how many wins will the Spurs get', 'is my team tanking into the top 4'. Reads our daily simulation of the rest of the season, play-in and playoffs: seed odds, play-in, playoffs, conference finals, Finals, title, expected wins and draft lottery odds. Load this skill first, before calling any data tool, for short fragments and follow-ups too; it says which tools to call. It does not pick a champion or compare our odds with futures prices. Not for one game (see nba-game-preview), college tournament fields (see ncaam-bracket-research), the WNBA, or building your own simulation (see model-building)."
metadata:
  version: 2.4.0
  author: SportsDataHQ
---

# NBA season odds

Each NBA team's chances over the rest of the season: every conference seed, the play-in, the playoffs, each playoff round, the title, expected wins, and for the teams at the bottom, the draft lottery. The numbers come from our model's simulation of the remaining regular season, the play-in and the playoffs, run 20,000 times each day. They are our model's view, not the betting market's and not a pick.

## Before you start
- For anything across teams or seasons, apply the data checks in data-pipeline first (ids from lookups, the season convention, one league, enough data).
- Tools come from the DunkAPI MCP server. Odds change every day; always call, never recall.
- NBA only. `get_season_projections` has no WNBA or college version. For the college tournament field and seed lines use ncaam-bracket-research; for the WNBA, say there are no season projections and offer `get_standings` and `get_ratings`.
- `season` is the year the season ends (2027 = 2026-27). The tool always returns the current season's latest run; quote its `as_of` date and `simulations` count.
- Teams accept abbreviations (BOS, LAL, OKC); `list_teams` (1 cr) if unsure.

## Default path (about 9 credits)
1. **The odds.** `get_season_projections(conference)` (5 cr) for a race (the East, the West, the play-in, the lottery), or `get_season_projections(team)` for one team. One call with no filter returns all 30 teams; use that for "who wins the title" or the whole lottery race. Fields per team: `wins`, `losses`, `games_left`, `expected_wins`, `seed_odds` (1-10), `top_6`, `play_in` (seeds 7-10), `play_in_or_better`, `playoffs`, `conference_finals`, `finals`, `title`, `lottery` and `lottery_picks` (`first_pick`, `top_4`, `expected_pick`; null for a team in the lottery in under 1% of runs).
2. **Where the race stands now.** `get_standings(season)` (2 cr): record, conference record, games back, last 10. The odds say where a team is likely to finish; the standings say where it is today. Show both.
3. **Why the model rates them (optional).** `get_ratings(season)` (2 cr): our Elo, so a team whose odds look high for its record can be explained by its rating (a strong team that started slow). Add `get_team_stats(team, season)` (5 cr) only when the user asks how a team plays.

## How to read the odds
- **Display limits.** Odds are shown between 1% and 99%. A value of `0.01` means "1% or less" and `0.99` means "99% or more"; a `0` means the outcome came up in under 0.5% of runs. Write "under 1%", "over 99%" and "almost never" for these, never "1%" or "certain".
- **Playoffs vs play-in.** `playoffs` counts teams that get in through the play-in. `top_6` is a guaranteed series; `play_in` is seeds 7-10, where seeds 9 and 10 need two wins to get in. A team with a high `play_in` and a modest `playoffs` lives in that gap; say so.
- **Seed odds** are a distribution, not a forecast seed. Give the two or three most likely seeds with their chances, and the expected wins.
- **Title odds are a rough ranking.** The backtest has only five seasons' champions to grade them against. Say "the model ranks them first, about <x>%", not a precise number, and do not compare two teams' title odds to a decimal.
- **Calibration.** In a backtest of 2021-22 to 2025-26 the confident end ran a little high: treat a 95% as "very likely", not a lock.
- **What the model does not see.** Injuries, trades, rest and minutes are not modelled. If a star is out long term, check `get_injuries(team)` (2 cr) and say the odds do not include it.
- **Lottery.** `lottery` is the chance of missing the playoffs (the 14 lottery teams). `lottery_picks` is the team's own pick by its own record; pick swaps, protections and traded picks are not in the data, so never say who owns a pick. `expected_pick` is the average pick when the team is in the lottery.
- **Early season.** With most of the season left, a team's odds lean on its rating more than its record. Show `games_left` beside the odds.
- **The market.** There are no season-long or title prices in these tools, so there is no market to compare with. Say so if asked; never quote futures odds from memory.

## Output template
```
<TEAM> (<W-L>, <games_left> left) | <conference>, <standings position, games back> | as of <as_of>, <simulations> runs
Expected wins: <x> | Playoffs <x%> (top 6 <x%>, play-in <x%>) | Most likely seeds: <seed: x%>, <seed: x%>
Deep run: conference finals <x%> | Finals <x%> | title <x%> (a rough ranking)
Lottery: <x%> to miss the playoffs | first pick <x%>, top 4 <x%>, average pick <x> (own pick, trades not counted)
Why: <Elo rank and the gap between rating and record, if it explains the odds>
Not in the model: injuries, trades, minutes
Data: get_season_projections, get_standings, get_ratings | season <yyyy>, model run <as_of>
```
For a race (the play-in, the lottery, a conference), use one row per team: record, expected wins, the chance being asked about, and games left, ordered by that chance.

## Worked example (example from the tool docs, Dec 3, 2026)
`get_season_projections(team: "BOS")`, as of 2026-12-03, 20,000 runs, season 2027:
- Boston is 13-8 with 61 games left; expected wins 54.
- Playoffs 97.9%: top 6 94.4%, play-in 5.5%. Most likely seeds: 1 (31.3%), 2 (21.7%), 3 (15.6%).
- Conference finals 39.4%, Finals 22.2%, title 10.9%: the model ranks Boston among the contenders, a rough figure.
- Lottery 2.2%; first pick and top 4 both "under 1%"; average pick 11.8 in the runs where it misses.
Wording: "Our simulation has Boston in the playoffs about 98% of the time, most often as the 1 or 2 seed, with about an 11% title chance as a rough ranking. Injuries and trades are not in it."

## Not enough data
- The tool says projections are not available yet (the daily run has not happened): say so; do not build odds from standings yourself unless the user asks for a simulation (then use model-building).
- The note says the odds have not been refreshed since an older `as_of`: lead with that date.
- Off-season or before opening night: say the current season has not started and give last season's final standings, not odds.
- Once the regular season ends, `games_left` is 0 and seeds are settled; the playoff round odds still apply.
- Fewer than 10 games played: say the odds rest mostly on preseason ratings.

## Rules
- Information only: no champion pick, no "lock", no futures advice, stakes or sportsbook links. If asked what to bet, say this skill shows our model's odds and offer them.
- Call it our model's simulation every time; never present it as the market's view or an official projection.
- Never state a seed, odds or a lottery position from memory; every number names its tool and the `as_of` date.
- Sequences (last 10, a run of results) are quoted in the order the tool returns them; lists in the answer must match the tool rows.
- Out of credits: if a call is refused for credits, pass on the API's message as it comes (it says when free credits refill and how to add more), and stop; don't retry or switch tools to get around it.
- No key, or the server is not connected: say so once and give the free key (no card): https://dunkapi.com/signup?utm_source=skills&utm_medium=nba-data&utm_campaign=nba-season-odds
