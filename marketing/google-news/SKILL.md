---
name: google-news
description: "Scrape Google News by keyword, Google operator (when:7d, site:) or topic, section and publication URL, in any language and country. Title, publisher, date and the real article URL, not Google's redirect link, on by default. Hundreds of articles per query. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/google-news. Use for tasks like: AI news from the last 7 days; Brand mentions on BBC and Reuters; Dutch football news (nl-NL)."
---

# Google News Scraper

Scrape Google News by keyword, Google operator (when:7d, site:) or topic, section and publication URL, in any language and country. Title, publisher, date and the real article URL, not Google's redirect link, on by default. Hundreds of articles per query. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/google-news`](https://apify.com/carabain-digital/google-news?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 2,777 articles with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~google-news/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~google-news/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"queries": ["artificial intelligence when:7d"], "limit": 200}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/google-news").call(run_input={'queries': ['artificial intelligence when:7d'], 'limit': 200})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/google-news`.

## Input

| Field | Type | Description |
|---|---|---|
| `queries` | array | What to search Google News for, one per line. Plain keywords or Google operators: `site:bbc.com climate`, `"interest rates" when:7d`, `tesla OR rivian`, `intitle:merger`. `when:1h`, `when:7d`, `when:1y` limit the age. Example: `openai when:7d`. Leave empty when you give URLs. |
| `start_urls` | array | Optional. Pages copied from news.google.com: a topic or section (`https://news.google.com/topics/CAAqJggK...`), a publication (`/publications/...`), a search (`https://news.google.com/search?q=climate`) or the home page. A topic gives its latest ~40-70 articles. Format: `[{"url": "https://..."}]`. |
| `limit` | integer | Stop after this many articles for each query or URL. One Google News feed holds about 100, so for more the Actor walks the query day by day (`after:`/`before:`), up to 30 days back unless you set a window. Example: `500`. Default: `100`. |
| `when` | string | Only articles this recent, added to every query (the same as `when:7d` in the query). Example: `7d`. Values: `any`, `1h`, `6h`, `1d`, `7d`, `30d`, `1y`. Default: `"any"`. |
| `after` | string | First day, `YYYY-MM-DD`. With `before` it sets the date range; with more than ~100 articles the Actor walks it day by day. Example: `2026-11-01`. |
| `before` | string | The day after the last day wanted, `YYYY-MM-DD` (that day is not included). Example: `2026-12-01`. |
| `language` | string | Google News edition language (`hl`): `en-US`, `en-GB`, `de`, `nl`, `fr`, `es`, `pt-BR`, `ja`, ... Example: `nl`. Default: `"en-US"`. |
| `country` | string | Google News edition country (`gl`), two letters: `US`, `GB`, `DE`, `NL`, `BR`, `JP`, ... Changes which articles rank first. Example: `NL`. Default: `"US"`. |
| `resolveUrls` | boolean | Google News links are encoded redirects. On (default): `url` is the publisher's real article address, at no extra charge. Off: faster, `url` stays empty and you only have `google_news_url`. Default: `true`. |

## Examples

**AI news from the last 7 days**: The latest Google News articles about artificial intelligence from the past week, with headline, publisher, publish date and the real article URL. Change the query and the age for any topic. Export to JSON, CSV or Excel.

```json
{
  "queries": [
    "artificial intelligence when:7d"
  ],
  "limit": 200
}
```

**Brand mentions on BBC and Reuters**: Articles that mention a brand on bbc.com or reuters.com in the last 30 days, using the site: operator, with publisher, date and the real article URL. Replace the brand and sites to monitor your own coverage. Export to JSON, CSV or Excel.

```json
{
  "queries": [
    "tesla site:bbc.com",
    "tesla site:reuters.com"
  ],
  "when": "30d",
  "limit": 100
}
```

**Dutch football news (nl-NL)**: Dutch-language Google News results for voetbal from the Dutch edition, with headline, publisher, date and the real article URL. Change language and country for any market. Export to JSON, CSV or Excel.

```json
{
  "queries": [
    "voetbal"
  ],
  "language": "nl",
  "country": "NL",
  "limit": 100
}
```

## Output

One dataset item per result. Main fields: `published_at`, `source_name`, `title`, `url`, `query`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `googlenews:` + a hash of Google's article id. The same article found by two queries has the same id in both rows |
| `title` | string | Headline, without the ` - Publisher` Google appends |
| `source_name` | string | Publisher name |
| `source_url` | string | Publisher's website (home page) |
| `published_at` | string | When Google News lists the article as published, UTC ISO 8601 |
| `url` | string | The article's real URL on the publisher's site (null when resolving is off or failed) |
| `google_news_url` | string | Google News' own encoded link to the article |
| `related` | array | The same story from other publishers, as grouped by Google News: `{title, source_name, google_news_url}` (their real URLs are not resolved) |
| `query` | string | The search query or Google News URL this article came from |
| `position` | integer | Rank within that query's results, 1 = first |
| `language` | string | Interface language of the edition (hl) |
| `country` | string | Country edition (gl) |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $1.80 per 1,000 articles on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Google News Scraper](https://apify.com/carabain-digital/google-news?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Google News Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/google-news/)
