---
name: draftkings-odds
description: "Live and pre-match betting odds from DraftKings Sportsbook (US): moneyline, spread, total, player props and every other market for NFL, NBA, MLB, NHL, soccer, tennis and 15+ sports. One row per market line, decimal and American odds. Runs the Apify Actor carabain-digital/draftkings-odds. Use for tasks like: DraftKings NFL odds: moneyline, spread, total; DraftKings NBA odds: every market and player prop; DraftKings soccer odds, next 48 hours."
---

# DraftKings Odds Scraper

Live and pre-match betting odds from DraftKings Sportsbook (US): moneyline, spread, total, player props and every other market for NFL, NBA, MLB, NHL, soccer, tennis and 15+ sports. One row per market line, decimal and American odds.

Runs on Apify as the Actor [`carabain-digital/draftkings-odds`](https://apify.com/carabain-digital/draftkings-odds?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 1,858 market lines with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~draftkings-odds/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~draftkings-odds/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"sports": ["american_football"], "leagues": ["NFL"], "markets": "main", "include_live": true}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/draftkings-odds").call(run_input={'sports': ['american_football'], 'leagues': ['NFL'], 'markets': 'main', 'include_live': True})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/draftkings-odds`.

## Input

| Field | Type | Description |
|---|---|---|
| `sports` | array | Sports to collect, one or more. Example: `basketball` and `american_football`. A sport DraftKings has no events for right now returns nothing. Default: `["basketball"]`. |
| `leagues` | array | Only events whose league or region contains one of these texts (case and accents ignored). Examples: `NBA`, `NFL`, `Premier League`, `UFC`, `England`. Leave empty for every league. |
| `markets` | string | `main` returns the main line of the game markets (a handful of requests per league). `all` walks every market category of the league, so it returns far more rows (thousands per league: every alternate line and player prop). Combine it with a league filter. Values: `main`, `all`. Default: `"main"`. |
| `include_live` | boolean | Also return events that have started (in-play odds, `is_live: true`). Switch off for pre-game odds only. Default: `true`. |
| `hours_ahead` | integer | Skip events that start later than this many hours from now. Example: `48`. Leave empty for everything DraftKings lists. |
| `limit` | integer | Stop after this many markets (dataset rows) in total. Example: `500`. Leave empty for all. |

## Examples

**DraftKings NFL odds: moneyline, spread, total**: The main lines DraftKings Sportsbook offers on every NFL game this week: moneyline, point spread and game total, with decimal and American odds. Export to JSON, CSV or Excel.

```json
{
  "sports": [
    "american_football"
  ],
  "leagues": [
    "NFL"
  ],
  "markets": "main",
  "include_live": true
}
```

**DraftKings NBA odds: every market and player prop**: Every market DraftKings Sportsbook offers on the NBA games of the next two days: moneyline, spreads and totals with alternate lines, halves, quarters and player props (points, rebounds, assists, threes), with decimal and American odds.

```json
{
  "sports": [
    "basketball"
  ],
  "leagues": [
    "NBA"
  ],
  "markets": "all",
  "hours_ahead": 48,
  "include_live": false
}
```

**DraftKings soccer odds, next 48 hours**: Main odds (1X2, total goals, both teams to score, double chance) for every soccer match DraftKings lists in the next 48 hours, live matches included. A fast snapshot for odds comparison, value betting models or alerts.

```json
{
  "sports": [
    "football"
  ],
  "markets": "main",
  "hours_ahead": 48
}
```

## Output

One dataset item per result. Main fields: `event_name`, `league`, `start_time`, `is_live`, `market`, `market_type`, `line`, `outcomes`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID, `<source>:<event id>:<market id>` |
| `bookmaker` | string | Bookmaker brand |
| `source` | string | Short bookmaker key, the id prefix |
| `platform` | string | Sportsbook platform that serves the odds (`draftkings`) |
| `sport` | string | Sport, canonical key (`football`, `tennis`, `ice_hockey`, ...) |
| `country` | string | Region of the league as DraftKings names it |
| `league` | string | League or competition as the bookmaker names it |
| `event_id` | string | DraftKings event id (a UUID for outrights such as futures and top goalscorer) |
| `event_name` | string | Event name |
| `home_team` | string | Home team or first player |
| `away_team` | string | Away team or second player |
| `start_time` | string | Kick-off, UTC ISO 8601 |
| `is_live` | boolean | True when the match has started (in-play odds) |
| `event_url` | string | Event page on the bookmaker's site |
| `market_id` | string | DraftKings market id; markets with several lines (totals, spreads) get `:<line>` appended, one row per line |
| `market` | string | Market name as DraftKings shows it (English) |
| `market_type` | string | Normalised market type: `match_result` (1X2), `moneyline` (2-way winner), `double_chance`, `draw_no_bet`, `over_under`, `handicap`, `asian_handicap`, `both_teams_to_score`, `correct_score` or `other`. Half-time and period markets are `other` |
| `line` | number | Line of the row: the total for over/under, the home side's spread; null for moneyline and props |
| `outcomes` | array | Every open outcome: `name` (as shown), `side` (`home`, `draw`, `away`, `over`, `under`, `yes`, `no`, `home_or_draw`, `home_or_away`, `draw_or_away`, or null), `odds` (decimal), `american` (American odds) and `line` |
| `scraped_at` | string | When the run collected the odds, UTC ISO 8601 |

## Price

Pay per result: $2.69 per 1,000 market lines on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [DraftKings Odds Scraper](https://apify.com/carabain-digital/draftkings-odds?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [DraftKings Odds Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/draftkings-odds/)
