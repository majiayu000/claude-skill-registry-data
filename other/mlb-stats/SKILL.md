---
name: mlb-stats
description: "MLB scores and schedules, box scores per player, standings, rosters and player season, year-by-year and career stats, straight from the official MLB Stats API. Filter by team and dates, any season back to 1901. Export to JSON, CSV or Excel. Runs the Apify Actor carabain-digital/mlb-stats. Use for tasks like: New York Yankees 2025 game log with scores and pitchers; MLB standings 2025: all 30 teams; MLB box scores for one week, every player."
---

# MLB Stats: Games, Box Scores & Players

MLB scores and schedules, box scores per player, standings, rosters and player season, year-by-year and career stats, straight from the official MLB Stats API. Filter by team and dates, any season back to 1901. Export to JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/mlb-stats`](https://apify.com/carabain-digital/mlb-stats?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 3,086 mlb data rows with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~mlb-stats/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~mlb-stats/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"data": "games", "season": 2025, "teams": ["Yankees"]}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/mlb-stats").call(run_input={'data': 'games', 'season': 2025, 'teams': ['Yankees']})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/mlb-stats`.

## Input

| Field | Type | Description |
|---|---|---|
| `data` | string | `games`: schedule and scores with pitchers of record. `boxscores`: batting and pitching line of every player in every final game. `standings`: one row per team. `rosters`: players per team with bio. `player-stats`: season, year-by-year or career stats per player. Values: `games`, `boxscores`, `standings`, `rosters`, `player-stats`. Default: `"games"`. |
| `season` | integer | Season year. Example: `2025`. Used for games and box scores (when no dates are given), standings, rosters and the season stats. Leave empty for the current season. |
| `from_date` | string | First game day, YYYY-MM-DD. Example: `2025-09-01`. With no dates, the whole season is returned (spring training to World Series, depending on Game types). Give only this and you get that week. |
| `to_date` | string | Last game day, YYYY-MM-DD. Example: `2025-09-07`. |
| `game_type` | string | Which games to include. Regular season is the default. Values: `regular`, `postseason`, `spring`, `all`. Default: `"regular"`. |
| `teams` | array | Limit to these clubs, one per line: name, nickname, abbreviation or MLB id. Examples: `Yankees`, `NYY`, `New York Yankees`, `147`, `LAD`. Comma separated also works (`NYY, BOS`). Empty = all 30 clubs. In `rosters` and `player-stats` the teams' rosters are used; with `player-stats` and no teams or players give at least one of them. |
| `players` | array | Player names or MLB ids, one per line. Examples: `Aaron Judge`, `Shohei Ohtani`, `592450`. Add to or instead of Teams. |
| `stat_scope` | string | `season`: the Season above. `yearByYear`: one row per season and team. `career`: one row of career totals. Values: `season`, `yearByYear`, `career`. Default: `"season"`. |
| `stat_group` | string | Hitting and pitching are separate rows (field `group`); players with no pitching have no pitching row. Values: `both`, `hitting`, `pitching`. Default: `"both"`. |
| `roster_type` | string | Which roster to list. Values: `active`, `40Man`, `fullSeason`. Default: `"active"`. |
| `limit` | integer | Stop after this many rows. Example: `500`. Leave empty for everything that matches. |

## Examples

**New York Yankees 2025 game log with scores and pitchers**: All 162 regular season games of the 2025 Yankees: date, opponent, score, hits, errors, venue, starting pitchers and the winning, losing and saving pitchers. Change the team or season in the input. Export to JSON, CSV or Excel.

```json
{
  "data": "games",
  "season": 2025,
  "teams": [
    "Yankees"
  ]
}
```

**MLB standings 2025: all 30 teams**: Final 2025 standings for all 30 clubs: wins, losses, winning percentage, games back, ranks, runs scored and allowed, run differential, streak, home and away records and last ten.

```json
{
  "data": "standings",
  "season": 2025,
  "teams": []
}
```

**MLB box scores for one week, every player**: The batting and pitching line of every player in every MLB game from 2025-09-01 to 2025-09-07, about 2,800 player lines: at bats, hits, home runs, RBI, innings pitched, strikeouts, pitches. Change the dates in the input.

```json
{
  "data": "boxscores",
  "from_date": "2025-09-01",
  "to_date": "2025-09-07",
  "teams": []
}
```

## Output

One dataset item per result. Main fields: `type`, `date`, `team`, `player_name`, `away_team`, `away_score`, `home_team`, `home_score`, `status`, `wins`, `losses`, `position`.

| Field | Type | Description |
|---|---|---|
| `type` | string | Row kind: `game`, `boxscore`, `standing`, `roster` or `player-stat` |
| `id` | string | Stable ID, `mlb:<kind>:<ids>` (for example `mlb:game:776498`) |
| `game_pk` | integer | MLB game id (gamePk) |
| `date` | string | Game date (US ballpark local date) or `YYYY-MM-DD` |
| `start_time` | string | Scheduled first pitch, UTC ISO 8601 |
| `season` | integer | Season year |
| `game_type` | string | `R` regular season, `S` spring training, `F` wild card, `D` division series, `L` league championship, `W` World Series |
| `series` | string | Series description, for example `Regular Season` or `World Series` |
| `game_number` | integer | 1 or 2 on a doubleheader day |
| `double_header` | string | `N` no, `Y` doubleheader, `S` split doubleheader |
| `status` | string | Game state `Preview`, `Live` or `Final`; for roster rows the player status, for example `Active` |
| `detailed_status` | string | For example `Final`, `Postponed`, `In Progress` |
| `away_team` | string | Away team |
| `away_team_id` | integer | Away team id |
| `away_abbr` | string | Away team abbreviation |
| `away_score` | integer | Away team runs |
| `away_hits` | integer | Away team hits |
| `away_errors` | integer | Away team errors |
| `away_record` | string | Away team record W-L after the game |
| `away_probable_pitcher` | string | Away probable or starting pitcher |
| `home_team` | string | Home team |
| `home_team_id` | integer | Home team id |
| `home_abbr` | string | Home team abbreviation |
| `home_score` | integer | Home team runs |
| `home_hits` | integer | Home team hits |
| `home_errors` | integer | Home team errors |
| `home_record` | string | Home team record W-L after the game |
| `home_probable_pitcher` | string | Home probable or starting pitcher |
| `winner` | string | Name of the winning team, null when not final or postponed |
| `innings` | integer | Innings played (final games only) |
| `venue` | string | Ballpark |
| `day_night` | string | `day` or `night` |
| `winning_pitcher` | string | Winning pitcher |
| `losing_pitcher` | string | Losing pitcher |
| `save_pitcher` | string | Pitcher credited with the save, if any |
| `scraped_at` | string | When the run collected the row, UTC ISO 8601 |
| `team` | string | Team name |
| `team_id` | integer | MLB team id |
| `team_abbr` | string | Team abbreviation, for example NYY |
| `opponent` | string | Opposing team |
| `home_away` | string | `home` or `away` |
| `player_id` | integer | MLB player id |
| `player_name` | string | Player full name |
| `position` | string | Position abbreviation, for example SS, P, RF |
| `jersey_number` | string | Jersey number |
| `batting_order` | string | Place in the batting order, 1-9, null when he did not bat from a lineup spot |
| `starter` | boolean | True for a starting position player or starting pitcher |
| `batting_ab` | string | Box score batting: ab, null when he did not bat |
| `batting_runs` | string | Box score batting: runs, null when he did not bat |
| `batting_hits` | string | Box score batting: hits, null when he did not bat |
| `batting_doubles` | string | Box score batting: doubles, null when he did not bat |
| `batting_triples` | string | Box score batting: triples, null when he did not bat |
| `batting_hr` | string | Box score batting: hr, null when he did not bat |
| `batting_rbi` | string | Box score batting: rbi, null when he did not bat |
| `batting_bb` | string | Box score batting: bb, null when he did not bat |
| `batting_so` | string | Box score batting: so, null when he did not bat |
| `batting_sb` | string | Box score batting: sb, null when he did not bat |
| `batting_cs` | string | Box score batting: cs, null when he did not bat |
| `batting_hbp` | string | Box score batting: hbp, null when he did not bat |
| `batting_lob` | string | Box score batting: lob, null when he did not bat |
| `batting_pa` | string | Box score batting: pa, null when he did not bat |
| `batting_tb` | string | Box score batting: tb, null when he did not bat |
| `pitching_ip` | string | Box score innings pitched in baseball notation (`1.2` is 1 and 2/3), null when he did not pitch |
| `pitching_hits` | integer | Box score pitching: hits, null when he did not pitch |
| `pitching_runs` | integer | Box score pitching: runs, null when he did not pitch |
| `pitching_er` | integer | Box score pitching: er, null when he did not pitch |
| `pitching_bb` | integer | Box score pitching: bb, null when he did not pitch |
| `pitching_so` | integer | Box score pitching: so, null when he did not pitch |
| `pitching_hr` | integer | Box score pitching: hr, null when he did not pitch |
| `pitching_pitches` | integer | Box score pitching: pitches, null when he did not pitch |
| `pitching_strikes` | integer | Box score pitching: strikes, null when he did not pitch |
| `pitching_batters_faced` | integer | Box score pitching: batters_faced, null when he did not pitch |
| `pitching_decision` | string | Pitcher's note, for example `(W, 12-5)`, `(S, 6)`, `(H, 3)` |
| `abbr` | string | Team abbreviation, for example NYY |
| `league` | string | League |
| `division` | string | Division |
| `wins` | integer | Wins |
| `losses` | integer | Losses |
| `pct` | number | Winning percentage |
| `games_played` | integer | Games played |
| `games_back` | integer | Games behind the division leader (0 for the leader) |
| `wild_card_games_back` | integer | Games behind the last wild card spot, null when not applicable |
| `division_rank` | integer | Rank in the division |
| `league_rank` | integer | Rank in the league |
| `sport_rank` | integer | Rank in MLB |
| `wild_card_rank` | string | Wild card rank, null outside the race |
| `runs_scored` | integer | Runs scored |
| `runs_allowed` | integer | Runs allowed |
| `run_differential` | integer | Runs scored minus runs allowed |
| `streak` | string | Current streak, for example W4 or L2 |
| `last_ten` | string | Record over the last ten games W-L |
| `clinch_indicator` | string | z division and best record, y division, w wild card, x playoffs, e eliminated |
| `division_leader` | boolean | True when leading the division |
| `elimination_number` | string | Elimination number, null when none |
| `magic_number` | string | Magic number, null when none |
| `roster_type` | string | `active`, `40Man` or `fullSeason` |
| `position_name` | string | Position name |
| `birth_date` | string | Date of birth |
| `birth_city` | string | Birth city |
| `birth_country` | string | Birth country |
| `height` | string | Height, for example 6' 7" |
| `weight` | integer | Weight in pounds |
| `bats` | string | Bats: L, R or S (switch) |
| `throws` | string | Throws: L or R |
| `mlb_debut` | string | MLB debut date |
| `group` | string | `hitting` or `pitching` |
| `scope` | string | `season`, `yearByYear` or `career` |
| `age` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `ground_outs` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `air_outs` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `runs` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `doubles` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `triples` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `home_runs` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `strike_outs` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `base_on_balls` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `intentional_walks` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `hits` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `hit_by_pitch` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `avg` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `at_bats` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `obp` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `slg` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `ops` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `caught_stealing` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `stolen_bases` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `stolen_base_percentage` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `caught_stealing_percentage` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `ground_into_double_play` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `number_of_pitches` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `plate_appearances` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `total_bases` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `rbi` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `left_on_base` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `sac_bunts` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `sac_flies` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `babip` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `ground_outs_to_airouts` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `catchers_interference` | integer | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |
| `at_bats_per_home_run` | number | Season stat from the MLB Stats API (`player-stat` rows only; the field name is the API's name in snake_case) |

## Price

Pay per result: $1.62 per 1,000 mlb data rows on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [MLB Stats: Games, Box Scores & Players](https://apify.com/carabain-digital/mlb-stats?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [MLB Stats: Games, Box Scores & Players on data.carabaindigital.com](https://data.carabaindigital.com/actors/mlb-stats/)
