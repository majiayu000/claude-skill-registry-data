---
name: bing-search
description: "Scrape Bing web search results for any keyword, in any country and language: position, title, real target URL, displayed URL, snippet and date, page after page, plus related searches. Paste queries or bing.com/search URLs. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/bing-search. Use for tasks like: Top 30 Bing results for a keyword; Bing rankings in the Netherlands."
---

# Bing Search Scraper

Scrape Bing web search results for any keyword, in any country and language: position, title, real target URL, displayed URL, snippet and date, page after page, plus related searches. Paste queries or bing.com/search URLs. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/bing-search`](https://apify.com/carabain-digital/bing-search?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 1,234 search results with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~bing-search/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~bing-search/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"queries": ["best crm software"], "maxPagesPerQuery": 3, "countryCode": "US", "languageCode": "en"}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/bing-search").call(run_input={'queries': ['best crm software'], 'maxPagesPerQuery': 3, 'countryCode': 'US', 'languageCode': 'en'})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/bing-search`.

## Input

| Field | Type | Description |
|---|---|---|
| `queries` | array | One per line: keywords or Bing operators, e.g. `best crm software`, `site:github.com rust`, `"exact phrase" filetype:pdf`. You can also paste a full `https://www.bing.com/search?q=...` URL: its filters are kept and it starts at page 1. Up to 1,000 per run. |
| `maxPagesPerQuery` | integer | How many results pages to read per query, about 10 organic results each. Example: `3` for the top 30. Bing stops after a few dozen pages for most queries; the Actor stops at the last page. Default: `1`. |
| `countryCode` | string | Two-letter country code of the Bing market, e.g. `US`, `GB`, `NL`, `DE`. Sets the regional ranking whatever the proxy's location. Default: `"US"`. |
| `languageCode` | string | Language code of the results page, e.g. `en`, `nl`, `de`, `fr`, `es`. Default: `"en"`. |
| `safeSearch` | string | Bing's adult-content filter. Moderate is Bing's default. Values: `off`, `moderate`, `strict`. Default: `"moderate"`. |

## Examples

**Top 30 Bing results for a keyword**: The first three pages of Bing's organic results for a keyword, with position, title, real URL, snippet and date. Change the queries and the country for any market. Export to JSON, CSV or Excel.

```json
{
  "queries": [
    "best crm software"
  ],
  "maxPagesPerQuery": 3,
  "countryCode": "US",
  "languageCode": "en"
}
```

**Bing rankings in the Netherlands**: Dutch Bing results for several keywords with position, domain and snippet, for rank tracking or competitor research. Swap the keywords and market. Export to JSON, CSV or Excel.

```json
{
  "queries": [
    "beste crm software",
    "zakelijke energie vergelijken"
  ],
  "maxPagesPerQuery": 2,
  "countryCode": "NL",
  "languageCode": "nl"
}
```

## Output

One dataset item per result. Main fields: `position`, `query`, `title`, `domain`, `description`, `date`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `bing:` + a hash of the query and the result URL |
| `query` | string | The search query this result belongs to |
| `page` | integer | Results page it was found on (1 = the first 10 or so results) |
| `position` | integer | Rank of the result within the query, counted over all pages, starting at 1 |
| `title` | string | Result title |
| `url` | string | The real target URL, decoded from Bing's redirect link |
| `displayed_url` | string | The URL line as Bing shows it (breadcrumb style) |
| `domain` | string | Host of the result without `www.` |
| `description` | string | The snippet under the title |
| `date` | string | Date text Bing shows next to the snippet, as shown (null when none) |
| `published_at` | string | That date as YYYY-MM-DD; relative dates (`3 days ago`) are counted from the scrape time |
| `related_searches` | array | Bing's `Related searches` for the query, on the first result of each page that shows them (null otherwise) |
| `country` | string | Country code the search ran for |
| `language` | string | Language code the search ran in |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $4.05 per 1,000 search results on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Bing Search Scraper](https://apify.com/carabain-digital/bing-search?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Bing Search Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/bing-search/)
