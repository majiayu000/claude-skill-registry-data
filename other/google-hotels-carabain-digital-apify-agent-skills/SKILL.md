---
name: google-hotels
description: "Scrape Google Hotels search results: hotel name, nightly and total price, stars, rating, reviews, coordinates, website, photos and Google link for any place and dates. Many hotels per place. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/google-hotels. Use for tasks like: Hotels in Amsterdam (30 days ahead); Hotels in Paris and New York in USD; Up to 200 hotels in Barcelona."
---

# Google Hotels Scraper

Scrape Google Hotels search results: hotel name, nightly and total price, stars, rating, reviews, coordinates, website, photos and Google link for any place and dates. Many hotels per place. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/google-hotels`](https://apify.com/carabain-digital/google-hotels?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,555 hotels with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~google-hotels/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~google-hotels/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"locations": ["Amsterdam"], "maxResults": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/google-hotels").call(run_input={'locations': ['Amsterdam'], 'maxResults': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/google-hotels`.

## Input

| Field | Type | Description |
|---|---|---|
| `locations` | array | Places to search, one per line: a city, an area, a neighbourhood or a free text like `hotels near Eiffel Tower`. Each line is one search (use a new line, not a comma, between places). Example: `Amsterdam`, `Paris 11th arrondissement`. |
| `checkIn` | string | Date as `YYYY-MM-DD`. Leave empty for 30 days from today. Google prices up to about 11 months ahead. Example: `2027-03-15`. |
| `checkOut` | string | Date as `YYYY-MM-DD`, after the check-in, at most 30 nights. Leave empty for one night. Example: `2027-03-18`. |
| `adults` | integer | Adults in the room. Example: `2`. Default: `2`. |
| `currency` | string | 3-letter currency code for the prices. Example: `USD`, `GBP`, `EUR`. Default: `"EUR"`. |
| `language` | string | Language of Google's texts (hotel class, descriptions, deals), as a Google `hl` code. Example: `en`, `de`, `nl`, `fr`. Default: `"en"`. |
| `country` | string | 2-letter country code of the Google site (`gl`), which can change the hotels and offers shown. Example: `us`, `nl`, `de`. Default: `"us"`. |
| `maxResults` | integer | Stops after this many hotels per location. About 15 new hotels per page of Google results; a big city has several hundred. Example: `200`. Default: `50`. |

## Examples

**Hotels in Amsterdam (30 days ahead)**: Hotels in Amsterdam for one night, 30 days from today, 2 adults, with nightly and total price, stars, rating, reviews, location and Google link. Change the place, dates and currency. Export to JSON, CSV or Excel.

```json
{
  "locations": [
    "Amsterdam"
  ],
  "maxResults": 100
}
```

**Hotels in Paris and New York in USD**: Hotels in Paris and New York City for one night 30 days from today, in USD, with nightly and total price, stars and rating. Set check-in and check-out for your own stay. Compare prices per city.

```json
{
  "locations": [
    "Paris",
    "New York City"
  ],
  "currency": "USD",
  "maxResults": 100
}
```

**Up to 200 hotels in Barcelona**: Up to 200 hotels in Barcelona for one night 30 days from today, in Euro, with nightly and total price, stars, rating and reviews. Add check-in and check-out dates to monitor the price of your own stay.

```json
{
  "locations": [
    "Barcelona"
  ],
  "maxResults": 200
}
```

## Output

One dataset item per result. Main fields: `name`, `stars`, `rating`, `reviews_count`, `price_per_night`, `total_price`, `currency`, `check_in`, `check_out`, `price_deal`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `google-hotels:<Google CID of the hotel>` |
| `name` | string | Hotel name |
| `rank` | integer | Position in Google's list for this location (1 = first, Google's default relevance order) |
| `query` | string | The location or search text this hotel was found for |
| `stars` | number | Official hotel class (1-5); null for hostels, apartments and unrated places |
| `hotel_class` | string | Hotel class as Google writes it |
| `rating` | number | Guest rating out of 5 (Google reviews) |
| `reviews_count` | integer | Number of Google reviews |
| `latitude` | number | Latitude |
| `longitude` | number | Longitude |
| `country` | string | Country code of the hotel |
| `description` | string | Google's one-line description of the hotel |
| `check_in_time` | string | Check-in time of the hotel |
| `check_out_time` | string | Check-out time of the hotel |
| `website` | string | The hotel's own website, when Google shows it |
| `price_per_night` | number | Nightly price in `currency` as Google displays it for the search; before taxes in some countries (compare `total_price`); null when no rate is available for these dates |
| `price_text` | string | The nightly price as shown on the page |
| `total_price` | number | Total for the whole stay in `currency`, taxes and fees included (nightly price x nights when Google gives no breakdown) |
| `price_before_taxes` | number | Total before taxes and fees, when Google gives the breakdown |
| `taxes_and_fees` | number | Taxes and fees of the total, when Google gives the breakdown |
| `currency` | string | Currency Google priced in: the input currency, or Google's fallback when it does not support that code |
| `nights` | integer | Nights between check-in and check-out |
| `check_in` | string | Check-in date searched (YYYY-MM-DD) |
| `check_out` | string | Check-out date searched (YYYY-MM-DD) |
| `adults` | integer | Adults searched |
| `price_deal` | string | Google's price remark, e.g. `34% less than usual`, when shown |
| `thumbnail` | string | Main photo URL |
| `images` | array | Up to 5 photo URLs |
| `entity_id` | string | Google's token of the hotel page (the part after `/travel/hotels/entity/`) |
| `google_hotel_id` | string | Google's feature id of the hotel (`0x...:0x...`), null for some vacation rentals |
| `url` | string | The hotel's Google Hotels page for these dates |
| `source` | string | Always `google-hotels` |
| `scraped_at` | string | UTC time of the scrape |

## Price

Pay per result: $0.90 per 1,000 hotels on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Google Hotels Scraper](https://apify.com/carabain-digital/google-hotels?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Google Hotels Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/google-hotels/)
