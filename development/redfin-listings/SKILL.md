---
name: redfin-listings
description: "Scrape Redfin search results: homes for sale, for rent and recently sold in any city, ZIP, neighborhood or Redfin search URL. Price, address, beds, baths, sqft, type, days on market, MLS ID, agent, coordinates, photos. Whole cities past Redfin's cap. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/redfin-listings. Use for tasks like: Homes for sale in Austin, TX; Recently sold homes in Brooklyn, NY."
---

# Redfin Listings Scraper

Scrape Redfin search results: homes for sale, for rent and recently sold in any city, ZIP, neighborhood or Redfin search URL. Price, address, beds, baths, sqft, type, days on market, MLS ID, agent, coordinates, photos. Whole cities past Redfin's cap. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/redfin-listings`](https://apify.com/carabain-digital/redfin-listings?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 11,111 listings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~redfin-listings/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~redfin-listings/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"location": "Austin, TX", "listing_type": "sale", "min_beds": 3, "limit": 200}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/redfin-listings").call(run_input={'location': 'Austin, TX', 'listing_type': 'sale', 'min_beds': 3, 'limit': 200})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/redfin-listings`.

## Input

| Field | Type | Description |
|---|---|---|
| `location` | string | Places to search, comma-separated: a city (`Austin, TX`), a ZIP code (`78701`), a neighborhood (`Hyde Park Austin`) or a county (`Travis County, TX`). Each place is looked up with Redfin's own autocomplete; a place it cannot find is skipped with a message in the log, and the run fails only when nothing was found. A whole state is not searchable. Leave empty when you give Search URLs. Example: `Austin, TX, 78701`. |
| `start_urls` | array | Optional. Redfin search URLs copied from the browser (city, neighborhood, county or ZIP pages, with their filters: price, beds, baths, property type, sold period, rentals). The URL decides for sale, rent or sold and the filters. Example: `https://www.redfin.com/city/30818/TX/Austin/filter/min-price=300k,max-price=500k,min-beds=3`. Format: `[{"url": "https://..."}]`. |
| `listing_type` | string | What to list for the locations above (Search URLs keep their own type). Rentals come as buildings and houses with a rent range; recently sold rows have the sale date and, outside non-disclosure states, the sale price. Example: `sale`. Values: `sale`, `rent`, `sold`. Default: `"sale"`. |
| `min_price` | integer | Lowest list or sale price, or monthly rent for rentals. Applies to Locations, not to Search URLs. Example: `300000`. |
| `max_price` | integer | Highest list or sale price, or monthly rent for rentals. Applies to Locations, not to Search URLs. Example: `600000`. |
| `min_beds` | integer | Fewest bedrooms. Applies to Locations, not to Search URLs. Example: `3`. |
| `min_baths` | integer | Fewest bathrooms. Applies to Locations, not to Search URLs. Example: `2`. |
| `property_type` | string | Home type for sale and sold listings of the Locations (not rentals, not Search URLs). Example: `house`. Values: `any`, `house`, `condo`, `townhouse`, `multi-family`, `land`. Default: `"any"`. |
| `sold_within_days` | integer | For recently sold: how far back to look, up to 5 years. Example: `30`. Default: `90`. |
| `limit` | integer | Stop after this many listings in total. Redfin answers at most 10,000 homes per search; above 2,500 the Actor splits the search by price band, so a whole city can be pulled in one run. At the default 256 MB a run delivers at most 7,680 listings: give it more memory for more (1 GB holds 53,760; 2 GB 100,000). Example: `500`. Default: `100`. |

## Examples

**Homes for sale in Austin, TX**: The Redfin listings for sale in Austin, Texas with price, address, beds, baths, square feet, home type, days on market, MLS ID, agent, coordinates and photo. Change the city or ZIP code, add price and bedroom filters, or raise the limit to pull the whole market. Export to JSON, CSV or Excel.

```json
{
  "location": "Austin, TX",
  "listing_type": "sale",
  "min_beds": 3,
  "limit": 200
}
```

**Recently sold homes in Brooklyn, NY**: Recently sold homes in Brooklyn, New York from Redfin, with sale date, sale price, beds, baths, square feet and address. Good for comps and market research. Change the place, the period or the limit. Export to JSON, CSV or Excel.

```json
{
  "location": "Brooklyn, NY",
  "listing_type": "sold",
  "sold_within_days": 30,
  "limit": 200
}
```

## Output

One dataset item per result. Main fields: `address`, `listing_type`, `status`, `price`, `beds`, `baths`, `area_sqft`, `home_type`, `days_on_market`, `date_sold`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `redfin:<propertyId>` |
| `property_id` | string | Redfin property ID (rentals: the building or house) |
| `listing_id` | string | Redfin listing ID (sale and sold) |
| `mls_id` | string | MLS number of the listing (sale and sold) |
| `url` | string | Listing page on Redfin |
| `listing_type` | string | `sale`, `rent` or `sold` |
| `status` | string | Redfin's status: `Active`, `Coming Soon`, `Active Under Contract`, `Price Change`, `Closed`, `Sold`; rentals: `Active` |
| `address` | string | Full address |
| `street` | string | Street address |
| `unit` | string | Unit number (when the home is a unit) |
| `city` | string | City |
| `state` | string | State code |
| `zipcode` | string | ZIP code |
| `neighborhood` | string | Neighborhood or subdivision as Redfin shows it (sale and sold) |
| `latitude` | number | Latitude |
| `longitude` | number | Longitude |
| `price` | number | List price (sale), sale price (sold; see `price_hidden`) or the lowest monthly rent (rent) |
| `price_hidden` | boolean | Sold rows: true when the state does not disclose sale prices (Texas, ...) and `price` is then the last list price, not a sale price |
| `currency` | string | Currency code, always `USD` |
| `beds` | number | Bedrooms (rentals: the fewest across the building's units) |
| `baths` | number | Bathrooms (rentals: the fewest across units) |
| `area_sqft` | number | Living area in square feet (rentals: the smallest unit) |
| `lot_area_sqft` | number | Lot size in square feet (sale and sold) |
| `price_per_sqft` | number | Price per square foot as Redfin shows it (sale and sold) |
| `hoa_monthly` | number | HOA fee per month (sale and sold, when listed) |
| `year_built` | integer | Year built (sale and sold) |
| `stories` | number | Number of stories (sale and sold) |
| `home_type` | string | `house`, `condo`, `townhouse`, `multi-family`, `land`, `other`, `mobile`, `co-op`; rentals: `apartment` for buildings, else null |
| `days_on_market` | integer | Days on market (sale; sold rows mostly null) |
| `date_sold` | string | Sale date for sold rows, `YYYY-MM-DD` |
| `description` | string | Listing description (Redfin's search result shows the first ~500 characters for sales) |
| `tags` | array | Short listing highlights from the agent (sale and sold) |
| `agent` | string | Listing agent's name (sale and sold, when shown) |
| `is_new_construction` | boolean | New construction |
| `is_hot` | boolean | Redfin's Hot Home flag |
| `is_redfin_listing` | boolean | Listed by a Redfin agent |
| `has_3d_tour` | boolean | Has a 3D tour |
| `has_video` | boolean | Has a video tour |
| `thumbnail` | string | Main photo (sale and sold) |
| `photo_count` | integer | Number of photos Redfin has (sale and sold) |
| `building_name` | string | Rentals: the building's name |
| `min_rent` | number | Rentals: lowest monthly rent across the available units |
| `max_rent` | number | Rentals: highest monthly rent |
| `beds_max` | number | Rentals: most bedrooms across units |
| `baths_max` | number | Rentals: most bathrooms across units |
| `area_sqft_max` | number | Rentals: largest unit in square feet |
| `available_units` | integer | Rentals: units available now |
| `date_available` | string | Rentals: move-in date, when given |
| `last_updated` | string | Rentals: when the listing was last updated, UTC ISO 8601 |
| `query` | string | The location or URL this row came from |
| `rank` | integer | Position within its search (1 = first) |
| `source` | string | Always `redfin` |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.45 per 1,000 listings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Redfin Listings Scraper](https://apify.com/carabain-digital/redfin-listings?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Redfin Listings Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/redfin-listings/)
