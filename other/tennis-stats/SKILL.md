---
name: tennis-stats
description: "ATP and WTA rankings, player match history by surface, results by date with scores and bookmaker odds, and upcoming matches from TennisExplorer: singles and doubles, ITF and Challenger included. Runs the Apify Actor carabain-digital/tennis-stats. Use for tasks like: ATP top 200 singles ranking; Yesterday's ATP and WTA results with odds; Sinner and Alcaraz: this season's matches by surface; Today's ATP matches with odds and head-to-head."
---

# Tennis Stats: Rankings, Matches & Odds

ATP and WTA rankings, player match history by surface, results by date with scores and bookmaker odds, and upcoming matches from TennisExplorer: singles and doubles, ITF and Challenger included.

Runs on Apify as the Actor [`carabain-digital/tennis-stats`](https://apify.com/carabain-digital/tennis-stats?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,555 tennis rows with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~tennis-stats/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~tennis-stats/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"mode": "rankings", "tour": "atp", "ranking_type": "singles", "limit": 200}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/tennis-stats").call(run_input={'mode': 'rankings', 'tour': 'atp', 'ranking_type': 'singles', 'limit': 200})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/tennis-stats`.

## Input

| Field | Type | Description |
|---|---|---|
| `mode` | string | `rankings`: the ATP or WTA ranking (singles, doubles or race). `player_matches`: every match of the players you list, with surface, score and odds, plus one profile row per player. `results`: finished matches of a date range. `upcoming`: today's and the next days' schedule with odds and head-to-head. Example: `results`. Values: `rankings`, `player_matches`, `results`, `upcoming`. Default: `"rankings"`. |
| `tour` | string | Men's (ATP, Challenger, ITF men) or women's (WTA, ITF women) tour. Rankings need `atp` or `wta`; results and upcoming also take `all`. Example: `wta`. Values: `atp`, `wta`, `all`. Default: `"atp"`. |
| `match_type` | string | Which matches to return in `results`, `upcoming` and `player_matches`. Example: `all`. Values: `singles`, `doubles`, `all`. Default: `"singles"`. |
| `ranking_type` | string | Only for `rankings`. `race` is the points race of the current season. Example: `singles`. Values: `singles`, `doubles`, `race`. Default: `"singles"`. |
| `country` | string | Only for `rankings`: keep one country, as the site spells it in its URL (lowercase, dashes). Examples: `usa`, `germany`, `czech-republic`. Leave empty for everybody. |
| `players` | array | Only for `player_matches`. Player names (`Jannik Sinner`), TennisExplorer slugs (`sinner-8b8e8`) or player page URLs, one per line. A name uses the site's first search hit. Example: `Iga Swiatek`. |
| `from_year` | integer | First season to return per player. Example: `2024`. Leave empty for the current season. |
| `to_year` | integer | Last season to return per player, at most 16 seasons after `from_year`. Example: `2026`. Leave empty to use `from_year` only. |
| `surface` | string | Only for `player_matches`: keep matches on this surface. Example: `clay`. Values: `any`, `clay`, `hard`, `indoors`, `grass`. Default: `"any"`. |
| `from_date` | string | Only for `results`: first day, YYYY-MM-DD. Example: `2026-11-20`. Leave empty for yesterday. |
| `to_date` | string | Only for `results`: last day, YYYY-MM-DD, at most 92 days after `from_date`. Example: `2026-11-27`. Leave empty to use `from_date` only. |
| `days_ahead` | integer | Only for `upcoming`: how many days of schedule from today, 1 = today only. Example: `3`. Default: `1`. |
| `limit` | integer | Stop after this many rows in total. Example: `200`. Leave empty for everything the settings above select. |

## Examples

**ATP top 200 singles ranking**: The current ATP singles ranking, top 200: rank, move since last week, player, country and points. Switch the tour to WTA, or the type to doubles or race, for the other lists. Export to JSON, CSV or Excel.

```json
{
  "mode": "rankings",
  "tour": "atp",
  "ranking_type": "singles",
  "limit": 200
}
```

**Yesterday's ATP and WTA results with odds**: All finished ATP and WTA singles matches of yesterday, Challengers and ITF included: players, score, sets, winner and bookmaker odds. Schedule it daily for a results feed.

```json
{
  "mode": "results",
  "tour": "all",
  "match_type": "singles"
}
```

**Sinner and Alcaraz: this season's matches by surface**: Every match of Jannik Sinner and Carlos Alcaraz this season with surface, round, score and odds, plus a profile row per player with career wins and losses per surface. Export to JSON, CSV or Excel.

```json
{
  "mode": "player_matches",
  "players": [
    "Jannik Sinner",
    "Carlos Alcaraz"
  ]
}
```

**Today's ATP matches with odds and head-to-head**: Today's and tomorrow's ATP singles schedule with start time, bookmaker odds and head-to-head wins per pairing, Challengers included. For pre-match models, alerts and betting research.

```json
{
  "mode": "upcoming",
  "tour": "atp",
  "days_ahead": 2
}
```

## Output

One dataset item per result. Main fields: `type`, `date`, `tournament`, `player_1`, `player_2`, `score`, `odds_1`, `odds_2`, `rank`, `player`, `points`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `tennisexplorer:<match id>` (player_matches adds `:<player slug>`), `tennisexplorer:ranking:<tour>:<type>:<player slug>` or `tennisexplorer:player:<slug>` |
| `type` | string | Row kind: `match`, `ranking` or `player` (the profile row of player_matches) |
| `status` | string | Match rows: `finished`, `walkover` (finished without a played set) or `scheduled` |
| `date` | string | Match day, YYYY-MM-DD |
| `time` | string | Start time HH:MM in the site's time zone (Berlin / Prague time); null in player_matches and when not set |
| `tournament` | string | Tournament name |
| `tournament_url` | string | TennisExplorer page of the tournament |
| `country` | string | Matches: ISO country code of the tournament (`gb`; `all` for international events). Rankings and players: the player's country name |
| `tour` | string | `atp` or `wta` (ATP, Challenger and ITF men are `atp`, ITF women `wta`); null for some doubles |
| `match_type` | string | `singles` or `doubles` |
| `surface` | string | `clay`, `hard`, `indoors` or `grass`. Only filled in player_matches (the date pages do not show it) |
| `round` | string | Round: `F`, `SF`, `QF`, `R16`, `3R`, `2R`, `1R`... Only in player_matches |
| `player_1` | string | First-listed player or doubles team. In player_matches and finished matches this is the winner |
| `player_1_id` | string | TennisExplorer slug of player 1 |
| `player_1_seed` | integer | Seed or entry number shown next to player 1 (date pages only) |
| `player_2` | string | Second-listed player or team |
| `player_2_id` | string | TennisExplorer slug of player 2 |
| `player_2_seed` | integer | Seed or entry number of player 2 (date pages only) |
| `winner` | string | Winner's name; null for scheduled matches |
| `sets_1` | integer | Sets won by player 1 (results pages) |
| `sets_2` | integer | Sets won by player 2 (results pages) |
| `score` | string | Set scores from the winner's side, tie-break points of the loser in brackets |
| `set_scores` | array | The set scores as a list |
| `odds_1` | number | Bookmaker average decimal odds on player 1 (closing for finished matches) |
| `odds_2` | number | Bookmaker average decimal odds on player 2 |
| `h2h_wins_1` | integer | Head-to-head wins of player 1 against player 2 (upcoming only) |
| `h2h_wins_2` | integer | Head-to-head wins of player 2 (upcoming only) |
| `player` | string | player_matches: the player whose page it is. Rankings: the ranked player. Player rows: the player |
| `player_id` | string | Slug of that player |
| `opponent` | string | player_matches: the opponent |
| `player_won` | boolean | player_matches: whether `player` won |
| `match_url` | string | TennisExplorer match detail page |
| `ranking_type` | string | Rankings: `singles`, `doubles` or `race` |
| `ranking_date` | string | Rankings: date of the ranking list, YYYY-MM-DD |
| `rank` | integer | Rankings: position (ties share a number) |
| `move` | integer | Rankings: places gained (+) or lost (-) since the previous list |
| `points` | integer | Rankings: ranking points |
| `player_url` | string | TennisExplorer player page |
| `height_cm` | integer | Player rows: height in cm |
| `weight_kg` | integer | Player rows: weight in kg |
| `age` | integer | Player rows: age in years |
| `birth_date` | string | Player rows: date of birth, YYYY-MM-DD |
| `sex` | string | Player rows: `man` or `woman` |
| `plays` | string | Player rows: playing hand |
| `rank_singles` | integer | Player rows: current singles ranking |
| `best_rank_singles` | integer | Player rows: best singles ranking |
| `rank_doubles` | integer | Player rows: current doubles ranking |
| `best_rank_doubles` | integer | Player rows: best doubles ranking |
| `career_singles` | object | Player rows: career singles wins and losses in total and per surface: `{summary, clay, hard, indoors, grass, unknown}`, each `{wins, losses}` or null |
| `singles_by_year` | array | Player rows: singles wins and losses per season, same shape as `career_singles` plus `year` |
| `scraped_at` | string | When the run collected the row, UTC ISO 8601 |

## Price

Pay per result: $0.90 per 1,000 tennis rows on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Tennis Stats: Rankings, Matches & Odds](https://apify.com/carabain-digital/tennis-stats?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Tennis Stats: Rankings, Matches & Odds on data.carabaindigital.com](https://data.carabaindigital.com/actors/tennis-stats/)
