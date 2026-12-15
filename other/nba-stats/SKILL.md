---
name: nba-stats
description: "NBA schedule and scores, box scores with every player's line, player and team season stats and conference standings, straight from nba.com. Pick a season, dates and teams. JSON, CSV or Excel. Runs the Apify Actor carabain-digital/nba-stats. Use for tasks like: NBA box scores of the last 3 days, every player; NBA player stats per game, current season."
---

# NBA Stats: Scores, Box Scores, Players

NBA schedule and scores, box scores with every player's line, player and team season stats and conference standings, straight from nba.com. Pick a season, dates and teams. JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/nba-stats`](https://apify.com/carabain-digital/nba-stats?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 3,086 nba stats rows with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~nba-stats/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~nba-stats/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"dataType": "boxscores"}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/nba-stats").call(run_input={'dataType': 'boxscores'})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/nba-stats`.

## Input

| Field | Type | Description |
|---|---|---|
| `dataType` | string | `games`: one row per game with teams, score, status, arena and TV. `boxscores`: one row per player per game (minutes, points, rebounds, assists, shooting, plus/minus). `playerStats` / `teamStats`: season averages or totals. `standings`: conference and division table. Values: `games`, `boxscores`, `playerStats`, `teamStats`, `standings`. Default: `"games"`. |
| `season` | string | Season as `2025-26`. Leave empty for the current season. Example: `2023-24`. The current season includes upcoming games; past seasons list finished games only. |
| `seasonType` | string | Regular season (includes the NBA Cup final), playoffs, preseason or play-in games. Values: `Regular Season`, `Playoffs`, `Pre Season`, `PlayIn`. Default: `"Regular Season"`. |
| `from_date` | string | First game day, YYYY-MM-DD (US Eastern). Applies to `games` and `boxscores`. Example: `2026-11-20`. For box scores an empty range means the last 3 days: every game is one extra request, so ask for the range you need. |
| `to_date` | string | Last game day, YYYY-MM-DD. Example: `2026-11-30`. Leave empty for no end date. |
| `teams` | array | Only these teams, one per line: three-letter code, name or city. Examples: `LAL`, `Celtics`, `Golden State Warriors`. For games and box scores a game matches when either side is listed. Empty = all 30 teams. |
| `perMode` | string | How `playerStats` and `teamStats` numbers are expressed. Values: `PerGame`, `Totals`, `Per36`, `Per100Possessions`. Default: `"PerGame"`. |
| `limit` | integer | Stop after this many rows. Example: `500`. Leave empty for all rows. |

## Examples

**NBA box scores of the last 3 days, every player**: One row per player per game for the games of the last 3 days (set a date range for more): minutes, points, rebounds, assists, steals, blocks, shooting splits and plus/minus. Handy for fantasy, betting models and dashboards. Export to JSON, CSV or Excel.

```json
{
  "dataType": "boxscores"
}
```

**NBA player stats per game, current season**: Season averages of every NBA player: games, minutes, points, rebounds, assists, steals, blocks, shooting percentages, plus/minus and fantasy points. Switch to totals or per 36 minutes. Export to JSON, CSV or Excel.

```json
{
  "dataType": "playerStats",
  "perMode": "PerGame"
}
```

## Output

One dataset item per result. Main fields: `date`, `away_tricode`, `away_score`, `home_tricode`, `home_score`, `status`, `winner`, `arena`, `label`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID, `nba:<gameId>` for games, `nba:<gameId>:<playerId>` for box score lines, `nba:player\|team\|standings:<season>:...` for the rest |
| `game_id` | string | NBA game ID (10 digits, `002` = regular season, `004` = playoffs) |
| `season` | string | Season, e.g. `2026-27` |
| `date` | string | Game date (US Eastern) |
| `datetime_utc` | string | Tip-off time (UTC); null for games of past seasons |
| `status` | string | scheduled, live or final |
| `status_text` | string | Status as nba.com shows it (`Final`, `7:30 pm ET`, `Q3 4:12`) |
| `home_team` | string | Home team |
| `home_tricode` | string | Home team code (LAL) |
| `home_team_id` | number | Home team ID |
| `home_score` | number | Home score; null before tip-off |
| `home_wins` | number | Home team wins after this game |
| `home_losses` | number | Home team losses after this game |
| `away_team` | string | Away team |
| `away_tricode` | string | Away team code |
| `away_team_id` | number | Away team ID |
| `away_score` | number | Away score; null before tip-off |
| `away_wins` | number | Away team wins after this game |
| `away_losses` | number | Away team losses after this game |
| `winner` | string | Tricode of the winner; null until final |
| `arena` | string | Arena |
| `city` | string | Arena city |
| `state` | string | Arena state |
| `label` | string | Game label such as `Emirates NBA Cup` or `Finals` |
| `sub_label` | string | Sub label such as `East Group B` |
| `series_text` | string | Playoff series state, e.g. `BOS leads 2-1` |
| `national_tv` | array | National TV broadcasters |
| `points_leader` | string | Top scorer of the game |
| `points_leader_points` | number | Points of the top scorer |
| `scraped_at` | string | UTC time of the scrape |
| `team` | string | Team name |
| `team_tricode` | string | Team code |
| `opponent_tricode` | string | Opponent code |
| `home` | boolean | True when the team played at home |
| `team_score` | number | Team's final score |
| `opponent_score` | number | Opponent's final score |
| `result` | string | W or L; null until final |
| `player_id` | number | NBA player ID |
| `player` | string | Player name |
| `position` | string | Position (G, F, C, ...) |
| `jersey` | string | Jersey number |
| `starter` | boolean | Started the game |
| `played` | boolean | Got on the court |
| `not_playing_reason` | string | Why a player did not play, when given |
| `minutes` | number | Minutes played |
| `points` | number | Points |
| `rebounds` | number | Total rebounds |
| `rebounds_offensive` | number | Offensive rebounds |
| `rebounds_defensive` | number | Defensive rebounds |
| `assists` | number | Assists |
| `steals` | number | Steals |
| `blocks` | number | Blocks |
| `turnovers` | number | Turnovers |
| `fouls` | number | Personal fouls |
| `fg_made` | number | Field goals made |
| `fg_attempted` | number | Field goals attempted |
| `fg_pct` | number | Field goal percentage |
| `fg3_made` | number | Three-pointers made |
| `fg3_attempted` | number | Three-pointers attempted |
| `fg3_pct` | number | Three-point percentage |
| `ft_made` | number | Free throws made |
| `ft_attempted` | number | Free throws attempted |
| `ft_pct` | number | Free throw percentage |
| `plus_minus` | number | Plus/minus |
| `season_type` | string | Regular Season, Playoffs, Pre Season or PlayIn |
| `per_mode` | string | How the numbers are expressed: PerGame, Totals, Per36 or Per100Possessions |
| `team_id` | number | NBA team ID |
| `age` | number | Player age |
| `gp` | number | Games played |
| `w` | number | Wins |
| `l` | number | Losses |
| `w_pct` | number | Win percentage |
| `min` | number | Minutes |
| `fgm` | number | Field goals made |
| `fga` | number | Field goals attempted |
| `fg3m` | number | Three-pointers made |
| `fg3a` | number | Three-pointers attempted |
| `ftm` | number | Free throws made |
| `fta` | number | Free throws attempted |
| `oreb` | number | Offensive rebounds |
| `dreb` | number | Defensive rebounds |
| `reb` | number | Rebounds |
| `ast` | number | Assists |
| `tov` | number | Turnovers |
| `stl` | number | Steals |
| `blk` | number | Blocks |
| `blka` | number | Shots blocked against |
| `pf` | number | Personal fouls |
| `pfd` | number | Fouls drawn |
| `pts` | number | Points |
| `nba_fantasy_pts` | number | NBA fantasy points |
| `dd2` | number | Double-doubles |
| `td3` | number | Triple-doubles |
| `conference` | string | East or West |
| `conference_rank` | number | Seed in the conference |
| `division` | string | Division |
| `division_rank` | number | Rank in the division |
| `wins` | number | Wins |
| `losses` | number | Losses |
| `win_pct` | number | Win percentage |
| `league_rank` | number | Rank in the league |
| `conference_record` | string | Record against the conference |
| `division_record` | string | Record against the division |
| `home_record` | string | Home record |
| `road_record` | string | Road record |
| `last_10` | string | Record in the last 10 games |
| `streak` | string | Current streak (`W 3`) |
| `games_back` | number | Games behind the conference leader |
| `points_pg` | number | Points scored per game |
| `opp_points_pg` | number | Points allowed per game |
| `point_diff_pg` | number | Point differential per game |
| `clinch` | string | Clinch indicator (x, y, z, e), empty when none |

## Price

Pay per result: $1.62 per 1,000 nba stats rows on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [NBA Stats: Scores, Box Scores, Players](https://apify.com/carabain-digital/nba-stats?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [NBA Stats: Scores, Box Scores, Players on data.carabaindigital.com](https://data.carabaindigital.com/actors/nba-stats/)
