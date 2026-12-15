---
name: pinnacle-odds
description: "Live and pre-match odds from Pinnacle, the sharp bookmaker: moneyline, Asian handicap, totals, team totals, periods and props for football, tennis, basketball, hockey, esports and 20+ sports. One row per market, decimal odds. Runs the Apify Actor carabain-digital/pinnacle-odds. Use for tasks like: Pinnacle Eredivisie odds: every market of every match; Pinnacle football and tennis odds, next 48 hours."
---

# Pinnacle Odds Scraper

Live and pre-match odds from Pinnacle, the sharp bookmaker: moneyline, Asian handicap, totals, team totals, periods and props for football, tennis, basketball, hockey, esports and 20+ sports. One row per market, decimal odds.

Runs on Apify as the Actor [`carabain-digital/pinnacle-odds`](https://apify.com/carabain-digital/pinnacle-odds?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 1,858 markets with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~pinnacle-odds/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~pinnacle-odds/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"sports": ["football"], "leagues": ["Eredivisie"], "markets": "all", "include_live": false}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/pinnacle-odds").call(run_input={'sports': ['football'], 'leagues': ['Eredivisie'], 'markets': 'all', 'include_live': False})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/pinnacle-odds`.

## Input

| Field | Type | Description |
|---|---|---|
| `sports` | array | Sports to collect, one or more. Example: `football` and `tennis`. A sport the bookmaker has no matches for right now returns nothing. Default: `["football"]`. |
| `leagues` | array | Only events whose league or country contains one of these texts (case and accents ignored), as Pinnacle names them in English. Examples: `Eredivisie`, `Premier League`, `Champions League`, `NBA`, `ATP`. Leave empty for every league. |
| `markets` | string | `main` returns the full-game money line and the main handicap and total of every event. `all` adds every alternate handicap and total line, period markets, team totals and props (often 100-400 rows per football match): combine it with a league filter. Values: `main`, `all`. Default: `"main"`. |
| `include_live` | boolean | Also return matches that have started (in-play odds, `is_live: true`). Switch off for pre-match odds only. Default: `true`. |
| `hours_ahead` | integer | Skip matches that start later than this many hours from now. Example: `48` for this weekend's matches. Leave empty for everything the bookmaker lists. |
| `limit` | integer | Stop after this many markets (dataset rows) in total. Example: `500`. Leave empty for all. |

## Examples

**Pinnacle Eredivisie odds: every market of every match**: Every market Pinnacle offers on the Eredivisie: money line, Asian handicap with all alternate lines, totals, team totals, first-half markets and props, with decimal odds. The sharp reference price for models and value betting. Export to JSON, CSV or Excel.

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

**Pinnacle football and tennis odds, next 48 hours**: Pinnacle's main lines (money line, main Asian handicap and main total) for every football and tennis match in the next 48 hours, live matches included. A fast snapshot of the sharpest market for odds comparison, closing-line models or alerts. Export to JSON, CSV or Excel.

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
| `platform` | string | Sportsbook platform that serves the odds (`pinnacle`) |
| `sport` | string | Sport, canonical key (`football`, `tennis`, `ice_hockey`, ...) |
| `country` | string | Country or group of the league as Pinnacle names it (English) |
| `league` | string | League or competition as the bookmaker names it |
| `event_id` | string | Pinnacle's matchup id of the event |
| `event_name` | string | Event name |
| `home_team` | string | Home team or first player |
| `away_team` | string | Away team or second player |
| `start_time` | string | Kick-off, UTC ISO 8601 |
| `is_live` | boolean | True when the match has started (in-play odds) |
| `event_url` | string | Event page on the bookmaker's site |
| `market_id` | string | Pinnacle's market key (`s;0;m` moneyline, `s;0;s;-1.5` spread, `s;0;ou;2.5` total); props: `<prop id>:<key>` |
| `market` | string | Market name: `Money Line`, `Asian Handicap` / `Handicap`, `Total`, `<team> Team Total`, the prop name, with `(period N)` for halves, quarters, sets |
| `market_type` | string | Normalised market type: `match_result` (1X2), `moneyline` (2-way winner), `over_under`, `handicap`, `asian_handicap` or `other` (period markets, team totals, props). Pinnacle has no double chance or both-teams-to-score market |
| `line` | number | Line of the market: the total for over/under, the home side's handicap; null for 1X2 |
| `outcomes` | array | Every open outcome: `name` (as shown), `side` (`home`, `draw`, `away`, `over`, `under`, `yes`, `no`, `home_or_draw`, `home_or_away`, `draw_or_away`, or null), `odds` (decimal) and `line` |
| `scraped_at` | string | When the run collected the odds, UTC ISO 8601 |

## Price

Pay per result: $2.69 per 1,000 markets on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Pinnacle Odds Scraper](https://apify.com/carabain-digital/pinnacle-odds?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Pinnacle Odds Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/pinnacle-odds/)
