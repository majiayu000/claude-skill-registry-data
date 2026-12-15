---
name: airbnb-listings
description: "Scrape Airbnb search results: name, room type, nightly and total price for your dates, rating, reviews, coordinates, beds, Superhost and Guest favorite badges and photos for any place. Hundreds of listings per search. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/airbnb-listings. Use for tasks like: Airbnb listings in Amsterdam (30 days ahead); Airbnb in Paris under 150 per night, 3 nights."
---

# Airbnb Listings Scraper

Scrape Airbnb search results: name, room type, nightly and total price for your dates, rating, reviews, coordinates, beds, Superhost and Guest favorite badges and photos for any place. Hundreds of listings per search. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/airbnb-listings`](https://apify.com/carabain-digital/airbnb-listings?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 3,086 listings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~airbnb-listings/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~airbnb-listings/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"locations": ["Amsterdam"], "limit": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/airbnb-listings").call(run_input={'locations': ['Amsterdam'], 'limit': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/airbnb-listings`.

## Input

| Field | Type | Description |
|---|---|---|
| `locations` | array | Places to search, one per line: a city, a neighbourhood or `City, Country`. Each line is one search (a new line, not a comma, between places). Airbnb resolves the text itself (accents are fine: `Zürich`); a place it cannot find is skipped with a message in the log, and the run fails only when no place gave results. Example: `Amsterdam`, `Paris, France`. Leave empty when you give Search URLs. |
| `start_urls` | array | Optional. Airbnb search result URLs copied from the site, for filters this form does not have (room type, amenities, map area). Any Airbnb domain; the page is read in English. A URL without dates gets the dates below (or one night 30 days ahead). Example: `https://www.airbnb.com/s/Utrecht--Netherlands/homes?room_types%5B%5D=Entire%20home%2Fapt`. Format: `[{"url": "https://..."}]`. |
| `check_in` | string | Date as `YYYY-MM-DD`; prices are for these dates. Leave check-in and check-out empty for one night 30 days from today (Airbnb otherwise prices random dates). Example: `2027-03-15`. |
| `check_out` | string | Date as `YYYY-MM-DD`, after the check-in, at most 90 nights. Empty = one night. Example: `2027-03-18`. |
| `adults` | integer | Adults staying; listings that cannot sleep them are left out. Example: `2`. Default: `2`. |
| `min_price` | integer | Only listings from this nightly price, in the chosen currency. Example: `50`. |
| `max_price` | integer | Only listings up to this nightly price, in the chosen currency. Example: `200`. |
| `currency` | string | 3-letter currency code for the prices. Example: `EUR`, `USD`, `GBP`. Default: `"EUR"`. |
| `limit` | integer | Stop after this many listings in total. One Airbnb search shows about 240; above that the Actor splits the search by price band (Airbnb returns at most about 240 per price range). Example: `500`. Default: `100`. |

## Examples

**Airbnb listings in Amsterdam (30 days ahead)**: Airbnb homes, rooms and hotels in Amsterdam for one night, 30 days from today, 2 adults, with nightly and total price, rating, reviews, location, beds, badges and photos. Change the place, dates and currency. Export to JSON, CSV or Excel.

```json
{
  "locations": [
    "Amsterdam"
  ],
  "limit": 100
}
```

**Airbnb in Paris under 150 per night, 3 nights**: Airbnb listings in Paris for 3 nights in spring 2027, 2 adults, at most 150 EUR per night, with total price, rating and location. Change the dates, price range and place. Export to JSON, CSV or Excel.

```json
{
  "locations": [
    "Paris, France"
  ],
  "check_in": "2027-04-09",
  "check_out": "2027-04-12",
  "max_price": 150,
  "limit": 200
}
```

## Output

One dataset item per result. Main fields: `name`, `room_type`, `city`, `rating`, `reviews_count`, `price_per_night`, `total_price`, `currency`, `beds`, `superhost`, `guest_favorite`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `airbnb:<Airbnb room id>` |
| `url` | string | Listing page on Airbnb |
| `name` | string | Listing name as the host wrote it, or the hotel name |
| `title` | string | Airbnb's headline: `Room in Amsterdam` for homes, the hotel name for hotels |
| `room_type` | string | Type of stay: Room, Apartment, Home, Rental unit, Guesthouse, Hotel, Tiny home, ... |
| `is_hotel` | boolean | True for hotels listed on Airbnb, false for homes and rooms |
| `city` | string | City or area Airbnb shows for the listing |
| `latitude` | number | Latitude (Airbnb blurs homes by a few hundred meters) |
| `longitude` | number | Longitude |
| `rating` | number | Guest rating out of 5; null for listings with no reviews yet |
| `reviews_count` | integer | Number of reviews (0 for new listings) |
| `price_per_night` | number | Nightly rate for the dates before taxes and fees when Airbnb shows the breakdown, else total / nights |
| `total_price` | number | Total for the whole stay as Airbnb displays it (taxes and fees included in most countries) |
| `price_before_discount` | number | Total before a host discount, when Airbnb shows one (`originally`) |
| `currency` | string | Currency of the prices as Airbnb showed them (the requested one; Airbnb falls back to its default for a code it does not support) |
| `nights` | integer | Nights priced |
| `check_in` | string | Check-in date priced (YYYY-MM-DD) |
| `check_out` | string | Check-out date priced (YYYY-MM-DD) |
| `adults` | integer | Adults searched |
| `bedrooms` | integer | Bedrooms (0 for a studio); null when Airbnb does not show it |
| `beds` | integer | Number of beds (first number of the bed line) |
| `bathrooms` | number | Bathrooms (1.5 = one and a half) |
| `details` | array | The detail line as shown: `1 bedroom`, `1 queen bed`, `1 bath` |
| `superhost` | boolean | Host has Airbnb's Superhost badge |
| `guest_favorite` | boolean | Listing has the Guest favorite badge |
| `badges` | array | All badges shown: Superhost, Guest favorite, Featured hotel |
| `host_type` | string | `Individual host` or `Business host`; null for hotels |
| `thumbnail` | string | Main photo URL |
| `images` | array | Photo URLs shown in the search (up to about 6) |
| `query` | string | The place or search URL this listing was found for |
| `rank` | integer | Position within its search (place or search URL; 1 = first) |
| `source` | string | Always `airbnb` |
| `scraped_at` | string | UTC time of the scrape |

## Price

Pay per result: $1.62 per 1,000 listings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Airbnb Listings Scraper](https://apify.com/carabain-digital/airbnb-listings?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Airbnb Listings Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/airbnb-listings/)
