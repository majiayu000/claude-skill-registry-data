---
name: zillow-listings
description: "Scrape Zillow search results: homes for sale, for rent and recently sold in any city, ZIP or Zillow search URL. Price, address, beds, baths, sqft, type, days on Zillow, Zestimate, broker, coordinates and photos. Up to thousands per area. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/zillow-listings. Use for tasks like: Homes for sale in Austin, TX; Recently sold homes in Brooklyn, NY; Rentals in two ZIP codes."
---

# Zillow Listings Scraper

Scrape Zillow search results: homes for sale, for rent and recently sold in any city, ZIP or Zillow search URL. Price, address, beds, baths, sqft, type, days on Zillow, Zestimate, broker, coordinates and photos. Up to thousands per area. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/zillow-listings`](https://apify.com/carabain-digital/zillow-listings?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 6,172 listings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~zillow-listings/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~zillow-listings/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"locations": ["Austin, TX"], "listing_type": "sale", "limit": 200}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/zillow-listings").call(run_input={'locations': ['Austin, TX'], 'listing_type': 'sale', 'limit': 200})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/zillow-listings`.

## Input

| Field | Type | Description |
|---|---|---|
| `locations` | array | Places to search, one per line or comma-separated: a city (`Austin, TX`), a ZIP code (`78701`), a neighbourhood or a county (`Travis County, TX`). Each place is looked up with Zillow's own autocomplete; a place it cannot find is skipped with a message in the log, and the run fails only when nothing was found. Leave empty when you give Search URLs. Example: `Austin, TX`, `78701`. |
| `start_urls` | array | Optional. Zillow search result URLs copied from the browser, for filters this form does not have (price, beds, home type, map area). The URL decides for sale, rent or sold; a URL with a map area and filters is read as it is. Example: `https://www.zillow.com/austin-tx/rentals/`. Format: `[{"url": "https://..."}]`. |
| `listing_type` | string | What to list for the locations above (Search URLs keep their own type). Rentals are mostly apartment buildings with a price per bedroom count; recently sold listings show the sale date and Zestimate, and the sold price only when Zillow shows it. Example: `sale`. Values: `sale`, `rent`, `sold`. Default: `"sale"`. |
| `limit` | integer | Stop after this many listings in total. Zillow shows at most about 820 per search; above that the Actor splits the map area into quarters until all of them fit, so a whole city can be pulled in one run. Above 12,800 listings give the run more memory (1 GB holds 89,600; 2 GB 100,000). Example: `500`. Default: `100`. |

## Examples

**Homes for sale in Austin, TX**: The Zillow listings for sale in Austin, Texas with price, address, beds, baths, square feet, home type, days on Zillow, Zestimate, broker, coordinates and photos. Change the city or ZIP code, or raise the limit to pull the whole market. Export to JSON, CSV or Excel.

```json
{
  "locations": [
    "Austin, TX"
  ],
  "listing_type": "sale",
  "limit": 200
}
```

**Recently sold homes in Brooklyn, NY**: Recently sold homes in Brooklyn, New York from Zillow, with sale date, sold price when shown, Zestimate, beds, baths, square feet and address. Good for comps and market research. Change the place or the limit. Export to JSON, CSV or Excel.

```json
{
  "locations": [
    "Brooklyn, NY"
  ],
  "listing_type": "sold",
  "limit": 200
}
```

**Rentals in two ZIP codes**: Zillow rental listings in the ZIP codes 78701 and 78702 (Austin): apartment buildings with rent per bedroom count and single-family rentals with price, beds, baths and photos. Change the ZIP codes. Export to JSON, CSV or Excel.

```json
{
  "locations": [
    "78701",
    "78702"
  ],
  "listing_type": "rent",
  "limit": 200
}
```

## Output

One dataset item per result. Main fields: `address`, `listing_type`, `price`, `beds`, `baths`, `area_sqft`, `home_type`, `days_on_zillow`, `zestimate`, `broker`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `zillow:<zpid>`; for rental buildings `zillow:<latitude>-<longitude>` |
| `zpid` | string | Zillow property ID (rental buildings: `<latitude>-<longitude>`) |
| `url` | string | Listing page on Zillow |
| `status` | string | Zillow status: `FOR_SALE`, `FOR_RENT`, `SOLD`, `PENDING`, `COMING_SOON` |
| `status_text` | string | Zillow's status label (`Active`, `Sold`, ...; for rental buildings the building name) |
| `listing_type` | string | `sale`, `rent` or `sold` (null for other statuses) |
| `address` | string | Full address |
| `street` | string | Street address |
| `city` | string | City |
| `state` | string | State code |
| `zipcode` | string | ZIP code |
| `latitude` | number | Latitude |
| `longitude` | number | Longitude |
| `price` | number | List price (sale), monthly rent (rent; for buildings the lowest unit rent) or sold price. Sold prices are hidden in Zillow's result list, so often null for sold listings |
| `price_text` | string | The price as Zillow shows it |
| `currency` | string | Currency code |
| `beds` | number | Bedrooms (null for studios in some listings and for rental buildings) |
| `baths` | number | Bathrooms |
| `area_sqft` | number | Living area in square feet |
| `lot_area_sqft` | number | Lot size in square feet |
| `home_type` | string | `SINGLE_FAMILY`, `CONDO`, `TOWNHOUSE`, `MULTI_FAMILY`, `APARTMENT`, `LOT`, `MANUFACTURED`, ... |
| `days_on_zillow` | integer | Days since the listing appeared on Zillow |
| `date_sold` | string | Sale date (sold listings), `YYYY-MM-DD` |
| `zestimate` | number | Zillow's own value estimate (when Zillow shows one) |
| `rent_zestimate` | number | Zillow's own monthly rent estimate (when shown) |
| `tax_assessed_value` | number | Tax assessed value (when known) |
| `broker` | string | Listing brokerage (shown on part of the listings) |
| `open_house` | string | Next open house, as Zillow shows it |
| `tags` | array | Listing flags such as `FSBA`, `openHouse`, `foreclosure` |
| `is_zillow_owned` | boolean | Owned by Zillow |
| `is_building` | boolean | Rental building (apartment complex with several units) instead of one home |
| `building_name` | string | Name of the rental building |
| `units` | array | Rental buildings: `{beds, price, price_text}` per bedroom count |
| `min_rent` | number | Rental buildings: lowest base rent |
| `max_rent` | number | Rental buildings: highest base rent |
| `available_units` | integer | Rental buildings: number of units available |
| `has_3d_tour` | boolean | Listing has a 3D tour |
| `has_video` | boolean | Listing has a video |
| `thumbnail` | string | Main photo |
| `photos` | array | Up to 10 photo URLs |
| `query` | string | The location or URL this row came from |
| `rank` | integer | Position within its search (1 = first) |
| `source` | string | Always `zillow` |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.81 per 1,000 listings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Zillow Listings Scraper](https://apify.com/carabain-digital/zillow-listings?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Zillow Listings Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/zillow-listings/)
