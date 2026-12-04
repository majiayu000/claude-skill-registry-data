---
name: ncaam-bracket-research
description: "Use when the user asks about the college basketball tournament or a conference tournament field as information, men's or women's: 'will Indiana make the tournament', 'is Gonzaga a lock', 'bubble teams right now', 'projected 1 seeds', 'what seed line is Duke on', 'tell me about the 12 seed in my bracket', 'how good is Houston really', 'compare two first round teams'. Before selection day it reads our projected field: each team's chance of a bid (automatic or at large) and of each seed line. Once the bracket is out it profiles teams from our Elo, net rating, pace, four factors and results. It does not pick winners, fill brackets or advise pools. Load this skill first, before calling any data tool, for short fragments and follow-ups too; it says which tools to call. Not for a single game preview (see ncaam-game-preview), player props (see ncaam-player-props-research), line movement (see nba-line-movement) or the NBA (see nba-season-odds)."
metadata:
  version: 2.4.0
  author: SportsDataHQ
---

# College basketball bracket research

Two jobs, by the calendar. Before selection day: who is likely to make the tournament field and on what seed line, from our projected field. After the bracket is out: profiles of the teams in it, how strong each is, how it plays and how it got there. The tools hold our projected field, ratings, team stats, standings and game results for Division I men's (`ncaam`) and women's (`ncaaw`) basketball. Pass `league` on every call.

This skill gives information about teams. It does not choose winners, fill in a bracket, rank "upset picks" or give pool strategy. If asked for those, say the tools show the evidence and offer the profile instead.

## Before you start
- For anything across games, seasons or teams, apply the data checks in data-pipeline first (ids from lookups, the season convention, one league, enough data).
- Tools come from the DunkAPI MCP server. Call them; never fill in a number from memory.
- `season` is the year the season ends (2026 = 2025-26). The tournament is in the spring of that year; a question in November about "this March" means `season` is next calendar year and no games exist yet.
- **Official seeds and bracket positions are not in the data.** Before selection day, `get_projected_field` gives our model's chance of each seed line; that is a projection, not the committee's seeding, and the committee picks the field. After the bracket is out there is no seed, region or bracket tool: if the user gives seeds or a bracket, use them as given and label them "your bracket"; never state a seed from memory.
- **Which path.** Call `get_projected_field` first for any "will they make it", bubble or seed-line question. Its `note` says when the field is set (the last projection before selection day); from then on, use the team-profile path below for bracket questions.
- Postseason games carry `season_type: "postseason"` on `list_games`, which includes conference tournaments and the NCAA tournament; a game's `neutral_site` flag and `venue` help tell which. A round label is not provided, so describe games by date and opponent.

## Before selection day: the projected field (about 7 credits plus 5 per team profiled)
The projection runs daily from December 1 to selection day.
1. **The field.** `get_projected_field(league)` (5 cr): every team with at least a 0.5% chance, best first; pass `team` for one team, or `min_chance` (0-1) to narrow it (0.5 for the likely field, 0.05 for the bubble and up). Per team: `in_field`, `auto_bid` (winning its conference's automatic bid, conference tournament simulated), `at_large`, `seed_lines` (chance of each line 1-16, lines under 1% left out), `expected_seed`, `rating_rank`, `wins`, `losses`, `games_left`. Quote `as_of`, `simulations` and `field_size` from the top of the response.
2. **Why the model rates them.** `get_ratings(season, league)` (2 cr) for Elo and rank; `get_team_stats(team, season, league)` (5 cr) for a team the user wants profiled.

How to read it:
- **Display limits.** Chances are shown between 1% and 99%: `0.01` means "1% or less", `0.99` means "99% or more", and `0` means under 0.5%. Write "under 1%" and "over 99%"; never call a team a lock or out unless the tool shows 0.99 or 0, and even then say "the model almost always has them in".
- **Two routes in.** `in_field` = `auto_bid` + `at_large`. A small-conference team often has nearly all of its chance in `auto_bid`: it gets in by winning its conference tournament or not at all. Say which route carries the chance.
- **The bubble.** Teams with `in_field` between about 30% and 70% are the bubble; list them with record, `rating_rank` and `games_left`.
- **Seed lines** are a distribution. Give the two or three likeliest lines with chances, and `expected_seed` (the average line when in the field; null under 1% in the field). "Projected 1 seeds" means the teams with the highest chance on line 1, not a list of four.
- **Calibration.** In a backtest of past seasons the most confident projections ran a little high. Injuries are not modelled, and it is not the committee's view.
- **Early season.** In December most games are still to play; show `games_left` and say the projection leans on ratings.
- **Coverage.** Division I teams with 12 or more games this season. A team with fewer is not projected yet; say so.

## After the bracket is out: team profiles (about 10 credits plus 5 per team profiled)
1. **Strength across the field.** `get_ratings(season, league, limit)` (2 cr): our Elo, best first, with rank across every team the data holds. The list is the whole division, not the tournament field (the field is not in the data), so call it "the highest rated teams", never "the highest rated teams in the field". Each rating is as of that team's last game, so a deep run is already in it: for a team's strength going into the tournament, say the rating includes the tournament games and use `get_team_stats(before: <date>)` for point-in-time efficiency. 1500 is average; a 100-point gap is about a 64% favourite on a neutral floor.
2. **Each team named.** `get_team_stats(team, season, league)` (5 cr): games, record, pace, offensive, defensive and net rating per 100 possessions, the four factors, three-point rate and attempts per game.
3. **Standings and conference.** `get_standings(season, league)` (2 cr): record, conference record, home and away splits, average margin, last 10. Conference names can be null for some teams; say so.
4. **How the season went.** `list_games(team, season, league)` (2 cr): results with scores, to show close wins, losses and the postseason path. Note the number of games and who the neutral-site games were against.
5. **One team's style (optional).** `get_plays(team, season, shots_only: true, league)` (10 cr) only when the user asks where the team scores from; the `expected_points` field is NBA and WNBA only, so college shot locations show volume and make rate, not expected value.

## How to compare two teams
- Compare **net rating** and **Elo** together. If they disagree, say which one a team leads and why that might be (opponent strength, blowout margins).
- **Pace** tells which team controls possessions. A slow team against a fast team is a style gap, not a verdict.
- **Four factors:** where one side leads by a wide margin (eFG%, turnover %, offensive rebound %, free throw rate).
- **Three-point reliance:** high three-point rate with a low make rate is volatile. State both numbers and the attempts per game; a single-game outcome from such a team has a wide spread.
- **Single elimination is high variance.** A 100-point Elo gap is a 64% favourite on a neutral floor; a 200-point gap is about 76%. Quote the figure, and that the underdog wins the rest of the time.

## Output template
Before selection day:
```
Projected field (<men's / women's>) | as of <as_of>, <simulations> runs, field of <field_size>
<TEAM> (<W-L>, <games_left> left) | <conference> | rating rank <r>
In the field: <x%> (automatic bid <x%>, at large <x%>) | likeliest lines: <line: x%>, <line: x%> | expected seed <x>
Bubble / race: <one row per team: record, in_field, auto_bid, expected seed>
Not the committee's view; injuries not modelled
Data: get_projected_field, get_ratings | league <ncaam/ncaaw>, season <yyyy>
```
After the bracket is out:
```
<TEAM> (<record>) | <conference> | rank <r> of <n> | Elo <n> | <men's / women's>
Efficiency: ORtg <x> / DRtg <x> / Net <x> over <g> games | pace <x> | eFG% <x> / opp eFG% <x>
Four factors: TOV% <x>, OREB% <x>, FT rate <x> | three-point rate <x>, make <x%>
Season path: <close results, postseason games played with dates and opponents>
Compared with <TEAM B>: <the 2-3 gaps that are large, with numbers>
Neutral-floor Elo gap: <n> points (about <x%> for the higher rated, not a prediction)
Data: get_ratings, get_team_stats, get_standings, list_games | league <ncaam/ncaaw>, season <yyyy>
```

## Worked example (example from the tool docs, Dec 3, 2026)
`get_projected_field(league: "ncaam", team: "DUKE")`, as of 2026-12-03, 5,000 runs, field of 76, season 2027:
- Duke is 7-1 with 22 games left, rating rank 4.
- In the field 97%: automatic bid 23.1%, at large 73.9%. Most of the chance comes at large, not from winning the conference tournament.
- Likeliest lines: 2 (28.7%), 1 (26.2%), 3 (19.1%); expected seed 2.41.
Wording: "Our projection has Duke in the field about 97% of the time, most often on the 1 or 2 line, with 22 games still to play. It is our model, not the committee's view."

## Not enough data
- `get_projected_field` says the projection is not available: before December 1 or after the bracket is out, there is none. Before December, give the highest-rated teams from `get_ratings` and say the projection starts in December. After the bracket is out, use the team-profile path with the user's bracket.
- The note says the numbers have not been refreshed since an older `as_of`: lead with that date.
- A team not in the response: it is under the `min_chance` cut, or has under 12 games; say which, and offer `get_projected_field(team)`.
- Fewer than 10 games played: say both the projection and the ratings are early.

## When the field isn't set

If no tournament games exist yet for that season and the projected field is not running (before December), don't stop to ask. Give the highest-rated teams from `get_ratings` for the most recent complete season (or the current one with its games played shown) and say the field and seeds aren't in the data yet. Answer first; offer a profile of any team in one closing line.

## Rules
- Pass `league` on every call; a women's question answered with men's data is the commonest error.
- No seeds, no regions, no round labels from memory. Projected seed lines come only from `get_projected_field` and are labelled as our projection.
- No winner picks, no "sleeper" or "upset special" lists, no pool or bracket-filling advice, no odds-based recommendation. Market prices, if shown, come from `get_game_probabilities` and are labelled as the market's. The projected field has no market input.
- Show games played beside every rate; under 10 games, say the ratings are early.
- Every number names its tool (the Data line, plus inline where it could be doubted).
- Sequences (last 5, recent form, a run of results, a series of line changes) are quoted in the order the tool returns them, with dates and times; never retell them from memory. Lists in the answer must match the tool rows.
- Out of credits: if a call is refused for credits, pass on the API's message as it comes (it says when free credits refill and how to add more), and stop; don't retry or switch tools to get around it.
- No key, or the server is not connected: say so once and give the free key (no card): https://dunkapi.com/signup?utm_source=skills&utm_medium=nba-data&utm_campaign=ncaam-bracket-research
