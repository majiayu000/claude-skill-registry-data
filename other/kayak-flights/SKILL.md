---
name: kayak-flights
description: "Scrape Kayak flight search results (kayak.com and country sites): price, booking provider, airlines, flight numbers, times, duration, stops, layovers and baggage per itinerary. One-way and round trip, cabin, passengers. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/kayak-flights. Use for tasks like: Kayak flights New York to Los Angeles; Kayak flights London to New York in GBP; Kayak business class Amsterdam to Singapore."
---

# Kayak Flights Scraper

Scrape Kayak flight search results (kayak.com and country sites): price, booking provider, airlines, flight numbers, times, duration, stops, layovers and baggage per itinerary. One-way and round trip, cabin, passengers. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/kayak-flights`](https://apify.com/carabain-digital/kayak-flights?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 3,703 flights with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~kayak-flights/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~kayak-flights/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"from": "NYC", "to": "LAX", "sort": "cheapest", "maxItems": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/kayak-flights").call(run_input={'from': 'NYC', 'to': 'LAX', 'sort': 'cheapest', 'maxItems': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/kayak-flights`.

## Input

| Field | Type | Description |
|---|---|---|
| `from` | string | Departure airport as a 3-letter IATA code. Several, comma-separated, are all searched: `JFK, EWR`. City codes cover every airport of a city (`NYC`, `LON`, `PAR`). Example: `NYC`. |
| `to` | string | Arrival airport as a 3-letter IATA code, or several comma-separated: every From and To combination is searched. Example: `LAX, SFO`. |
| `departureDate` | string | Date as `YYYY-MM-DD`, or several comma-separated for a price calendar: `2027-03-15, 2027-03-16`. Leave empty for 30 days from today. Kayak sells flights up to one year ahead. |
| `returnDate` | string | `YYYY-MM-DD` for a round trip, empty for one way. Rows hold the outbound and return leg with the round-trip price. Example: `2027-03-22`. |
| `adults` | integer | Adult passengers. `price` is the total for all passengers. Example: `2`. Default: `1`. |
| `children` | integer | Child passengers, priced as 11 year olds. Example: `1`. Default: `0`. |
| `cabinClass` | string | Cabin to price. Example: `business`. Values: `economy`, `premium-economy`, `business`, `first`. Default: `"economy"`. |
| `stops` | string | Filter on the number of stops. Example: `nonstop`. Values: `any`, `nonstop`, `max-1-stop`. Default: `"any"`. |
| `sort` | string | Order of the rows, as on Kayak. Example: `cheapest`. Values: `best`, `cheapest`, `fastest`. Default: `"best"`. |
| `domain` | string | The Kayak country site. It sets the currency and the language of names: kayak.com gives USD, kayak.nl EUR, kayak.co.uk GBP, kayak.com.au AUD. Example: `kayak.co.uk`. Values: `kayak.com`, `kayak.co.uk`, `kayak.de`, `kayak.nl`, `kayak.fr`, `kayak.es`, `kayak.it`, `kayak.com.au`, `ca.kayak.com`, `kayak.ch`, `kayak.at`, `be.kayak.com`, `kayak.ie`, `kayak.se`, `kayak.dk`, `kayak.pl`, `kayak.com.br`, `kayak.co.in`, `kayak.sg`, `kayak.ae`, `nz.kayak.com`, `kayak.com.mx`, `kayak.pt`, `kayak.no`. Default: `"kayak.com"`. |
| `start_urls` | array | Kayak search result pages to read, for example `https://www.kayak.com/flights/NYC-LAX/2027-01-20/2027-01-27/business/2adults?sort=price_a`. Cabin, passengers, stops (`fs=stops=0`) and sort are read from the URL. Clear From and To when you only want these URLs. Format: `[{"url": "https://..."}]`. |
| `maxResultsPerSearch` | integer | Itineraries read per search, 50 per page of results; each extra page adds a few seconds. Example: `200`. Default: `50`. |
| `maxItems` | integer | Stops after this many flights over all searches. Example: `500`. Default: `100`. |

## Examples

**Kayak flights New York to Los Angeles**: Flight options from New York (all airports) to Los Angeles, 30 days from today, with price, booking provider, airline, times, stops and layovers. Change the airports and date. Export to JSON, CSV or Excel.

```json
{
  "from": "NYC",
  "to": "LAX",
  "sort": "cheapest",
  "maxItems": 100
}
```

**Kayak flights London to New York in GBP**: Flights from London (all airports) to New York on kayak.co.uk, in GBP, one stop or fewer, 30 days from today. Price, provider, airlines, stops and layovers. Add a return date for a round trip.

```json
{
  "from": "LON",
  "to": "NYC",
  "domain": "kayak.co.uk",
  "stops": "max-1-stop",
  "sort": "cheapest",
  "maxItems": 100
}
```

**Kayak business class Amsterdam to Singapore**: Business class options from Amsterdam (AMS) to Singapore (SIN) on kayak.nl in EUR, one stop or fewer. Add several departure dates for a price calendar.

```json
{
  "from": "AMS",
  "to": "SIN",
  "domain": "kayak.nl",
  "cabinClass": "business",
  "stops": "max-1-stop",
  "sort": "cheapest",
  "maxItems": 100
}
```

## Output

One dataset item per result. Main fields: `from`, `to`, `departure_time`, `arrival_time`, `airlines`, `flight_numbers`, `price`, `currency`, `provider`, `duration`, `stops`, `is_cheapest`, `booking_url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `kayak:<from>-<to>-<departure date>-<flight numbers>[:<return date>][:<cabin>]` (cabin when not economy) |
| `from` | string | Origin airport or city code of this search |
| `to` | string | Destination airport or city code of this search |
| `departure_date` | string | Departure date searched (YYYY-MM-DD) |
| `return_date` | string | Return date searched; null for one-way |
| `trip_type` | string | `round-trip` rows have an outbound and a return leg and the round-trip price |
| `price` | number | Cheapest total price in `currency` for all passengers (round trip: both ways) |
| `price_per_person` | number | The same price per passenger as Kayak shows it |
| `currency` | string | Currency of the Kayak domain used (USD on kayak.com, EUR on kayak.nl, GBP on kayak.co.uk) |
| `provider` | string | Cheapest booking provider (airline or travel agency) |
| `booking_url` | string | Kayak redirect link to book at that provider (open it in a browser) |
| `offers` | array | Up to 5 cheapest providers of this itinerary: provider, price (total), booking_url |
| `airlines` | array | Airlines on the itinerary, outbound and return |
| `airline_codes` | array | IATA airline codes |
| `flight_numbers` | array | Flight number of every segment, outbound then return |
| `departure_airport` | string | Outbound departure airport code |
| `departure_airport_name` | string | Outbound departure airport name |
| `departure_time` | string | Local outbound departure time, `YYYY-MM-DDTHH:MM` |
| `arrival_airport` | string | Outbound arrival airport code |
| `arrival_airport_name` | string | Outbound arrival airport name |
| `arrival_time` | string | Local outbound arrival time, `YYYY-MM-DDTHH:MM` |
| `duration_minutes` | integer | Outbound travel time in minutes, layovers included |
| `duration` | string | Outbound travel time as text |
| `stops` | integer | Stops of the outbound flight (0 = nonstop) |
| `return_stops` | integer | Stops of the return flight; null for one-way |
| `layovers` | array | One entry per stop, outbound and return: airport, airport_name, city, minutes, direction |
| `is_best` | boolean | Kayak marks it as the best option of the search |
| `is_cheapest` | boolean | Kayak marks it as the cheapest option of the search |
| `is_cheapest_direct` | boolean | Kayak marks it as the cheapest nonstop |
| `carry_on_bag` | string | Carry-on bag with the cheapest fare: `included`, `fee (price)` or `unavailable` |
| `checked_bag` | string | Checked bag with the cheapest fare |
| `cabin_class` | string | Cabin searched |
| `adults` | integer | Adults searched |
| `children` | integer | Children searched (age 11) |
| `legs` | array | One entry per direction (outbound, return): airports, local times, duration, stops, layovers and `segments` (flight_number, airline, aircraft, airports and names, local times, duration_minutes) |
| `share_url` | string | Kayak link to this itinerary |
| `url` | string | The Kayak search page for this route and dates (opens in a browser) |
| `search` | object | The search parameters of this row: from, to, departureDate, returnDate, adults, children, cabinClass, stops, sort, domain |
| `source` | string | Always `kayak-flights` |
| `scraped_at` | string | UTC time of the scrape |

## Price

Pay per result: $1.35 per 1,000 flights on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Kayak Flights Scraper](https://apify.com/carabain-digital/kayak-flights?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Kayak Flights Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/kayak-flights/)
