---
name: onecasino-odds
description: "Live and pre-match betting odds from One Casino Netherlands (onecasino.com): 1X2, over/under, handicaps, both teams to score and player markets, for football, tennis, basketball and 17 more sports. One row per market with decimal odds. Runs the Apify Actor carabain-digital/onecasino-odds. Use for tasks like: One Casino Eredivisie odds: every market of every match; One Casino football and tennis odds, next 48 hours."
---

# One Casino Odds Scraper

Live and pre-match betting odds from One Casino Netherlands (onecasino.com): 1X2, over/under, handicaps, both teams to score and player markets, for football, tennis, basketball and 17 more sports. One row per market with decimal odds.

Runs on Apify as the Actor [`carabain-digital/onecasino-odds`](https://apify.com/carabain-digital/onecasino-odds?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,000 markets with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~onecasino-odds/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~onecasino-odds/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"sports": ["football"], "leagues": ["Eredivisie"], "markets": "all", "include_live": false}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/onecasino-odds").call(run_input={'sports': ['football'], 'leagues': ['Eredivisie'], 'markets': 'all', 'include_live': False})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/onecasino-odds`.

## Input

| Field | Type | Description |
|---|---|---|
| `sports` | array | Sports to collect, one or more. Example: `football` and `tennis`. A sport the bookmaker has no matches for right now returns nothing. Default: `["football"]`. |
| `leagues` | array | Only events whose league or country contains one of these texts (case and accents ignored), as the bookmaker names them in Dutch. Examples: `Eredivisie`, `Premier League`, `Champions League`, `Nederland`, `NBA`. Leave empty for every league. |
| `markets` | string | `main` returns the 1X2 or match winner and the main total of every match (usually 2 per event). `all` fetches every market and line of every event (200-300 for a top football match), so it returns far more rows: combine it with a league filter. Values: `main`, `all`. Default: `"main"`. |
| `include_live` | boolean | Also return matches that have started (in-play odds, `is_live: true`). Switch off for pre-match odds only. Default: `true`. |
| `hours_ahead` | integer | Skip matches that start later than this many hours from now. Example: `48` for this weekend's matches. Leave empty for everything the bookmaker lists. |
| `limit` | integer | Stop after this many markets (dataset rows) in total. Example: `500`. Leave empty for all. |

## Examples

**One Casino Eredivisie odds: every market of every match**: Every betting market One Casino offers on the coming Eredivisie matches: 1X2, double chance, over/under goals, handicaps, Asian lines, both teams to score, correct score, corners, cards and player markets, with decimal odds. Export to JSON, CSV or Excel.

```json
{
  "sports": [
    "football"
  ],
  "leagues": [
    "Eredivisie"
  ],
  "markets": "all",
  "include_live": false
}
```

**One Casino football and tennis odds, next 48 hours**: Main odds (1X2 or match winner and the main total) for every football and tennis match One Casino lists in the next 48 hours, live matches included. A fast snapshot for odds comparison, value betting models or alerts. Export to JSON, CSV or Excel.

```json
{
  "sports": [
    "football",
    "tennis"
  ],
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
| `platform` | string | Sportsbook platform that serves the odds (`onecasino`, its own sportsbook) |
| `sport` | string | Sport, canonical key (`football`, `tennis`, `ice_hockey`, ...) |
| `country` | string | Country or region as the bookmaker names it (Dutch) |
| `league` | string | League or competition as the bookmaker names it |
| `event_id` | string | The bookmaker's event id |
| `event_name` | string | Event name |
| `home_team` | string | Home team or first player |
| `away_team` | string | Away team or second player |
| `start_time` | string | Kick-off, UTC ISO 8601 |
| `is_live` | boolean | True when the match has started (in-play odds) |
| `event_url` | string | Event page on the bookmaker's site |
| `market_id` | string | The bookmaker's market id (each handicap or total line is its own market) |
| `market` | string | Market name as the bookmaker shows it (Dutch) |
| `market_type` | string | Normalised market type: `match_result` (1X2), `moneyline` (2-way winner), `double_chance`, `draw_no_bet`, `over_under`, `handicap`, `asian_handicap`, `both_teams_to_score`, `correct_score` or `other`. Half-time and period markets are `other` |
| `line` | number | Line of the market: the total for over/under, the home side's handicap, or the number another market is about; null for 1X2 |
| `outcomes` | array | Every open outcome: `name` (as shown), `side` (`home`, `draw`, `away`, `over`, `under`, `yes`, `no`, `home_or_draw`, `home_or_away`, `draw_or_away`, or null), `odds` (decimal) and `line` |
| `scraped_at` | string | When the run collected the odds, UTC ISO 8601 |

## Price

Pay per result: $1.00 per 1,000 markets on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [One Casino Odds Scraper](https://apify.com/carabain-digital/onecasino-odds?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [One Casino Odds Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/onecasino-odds/)
