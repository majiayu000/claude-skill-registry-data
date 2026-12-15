---
name: google-flights
description: "Scrape Google Flights search results: price, airlines, flight numbers, departure and arrival times, duration, stops, layovers and CO2 per itinerary. One-way and round trip, cabin, passengers, currency. No login. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/google-flights. Use for tasks like: Flights Amsterdam to London (30 days ahead); Flights New York to Paris in USD; Business class flights Frankfurt to Singapore."
---

# Google Flights Scraper

Scrape Google Flights search results: price, airlines, flight numbers, departure and arrival times, duration, stops, layovers and CO2 per itinerary. One-way and round trip, cabin, passengers, currency. No login. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/google-flights`](https://apify.com/carabain-digital/google-flights?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 50,000 flights with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~google-flights/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~google-flights/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"from": "AMS", "to": "LHR, LGW", "maxItems": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/google-flights").call(run_input={'from': 'AMS', 'to': 'LHR, LGW', 'maxItems': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/google-flights`.

## Input

| Field | Type | Description |
|---|---|---|
| `from` | string | Departure airport as a 3-letter IATA code. Several, comma-separated, are all searched: `AMS, EIN, BRU`. City codes cover every airport of a city (`LON`, `NYC`, `PAR`). Example: `AMS`. |
| `to` | string | Arrival airport as a 3-letter IATA code, or several comma-separated: every From and To combination is searched. Example: `LHR, LGW`. |
| `departureDate` | string | Date as `YYYY-MM-DD`, or several comma-separated for a price calendar: `2027-03-15, 2027-03-16`. Leave empty for 30 days from today. Google sells flights up to about 11 months ahead. |
| `returnDate` | string | `YYYY-MM-DD` for a round trip, empty for one way. The rows are the outbound options with the round-trip price. Example: `2027-03-22`. |
| `adults` | integer | Adult passengers. `price` is the total for all passengers. Example: `2`. Default: `1`. |
| `children` | integer | Child passengers. Example: `1`. Default: `0`. |
| `infants` | integer | Infants under 2 on an adult's lap (not more than adults). Example: `1`. Default: `0`. |
| `cabinClass` | string | Cabin to price. Example: `business`. Values: `economy`, `premium-economy`, `business`, `first`. Default: `"economy"`. |
| `stops` | string | Filter on the number of stops. Example: `nonstop`. Values: `any`, `nonstop`, `max-1-stop`, `max-2-stops`. Default: `"any"`. |
| `currency` | string | 3-letter currency code for the prices. Example: `USD`, `GBP`, `EUR`. Default: `"EUR"`. |
| `language` | string | Language of airline and airport names (Google `hl` code). Example: `en`, `de`, `nl`, `fr`. Default: `"en"`. |
| `maxItems` | integer | Stops after this many flights over all searches. One search returns about 10-35 flights. Example: `500`. Default: `100`. |

## Examples

**Flights Amsterdam to London (30 days ahead)**: Nonstop and connecting flight options from Amsterdam (AMS) to London Heathrow and Gatwick, 30 days from today, with price, airline, times, duration and CO2. Change the airports and date. Export to JSON, CSV or Excel.

```json
{
  "from": "AMS",
  "to": "LHR, LGW",
  "maxItems": 100
}
```

**Flights New York to Paris in USD**: Flight options from New York (all airports) to Paris (all airports), 30 days from today, in USD with price, airline, stops, layovers and CO2. Add a return date for round trips.

```json
{
  "from": "NYC",
  "to": "PAR",
  "currency": "USD",
  "maxItems": 100
}
```

**Business class flights Frankfurt to Singapore**: Business class options from Frankfurt (FRA) to Singapore (SIN), nonstop or one stop, with price, airline, duration and CO2. Add several departure dates for a price calendar.

```json
{
  "from": "FRA",
  "to": "SIN",
  "cabinClass": "business",
  "stops": "max-1-stop",
  "maxItems": 100
}
```

## Output

One dataset item per result. Main fields: `from`, `to`, `departure_time`, `arrival_time`, `airlines`, `flight_numbers`, `price`, `currency`, `duration`, `stops`, `is_cheapest`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `google-flights:<from>-<to>-<departure date>-<flight numbers>[:<return date>]` |
| `from` | string | Origin airport (IATA code) of this search |
| `to` | string | Destination airport (IATA code) of this search |
| `departure_date` | string | Departure date searched (YYYY-MM-DD) |
| `return_date` | string | Return date searched; null for one-way |
| `trip_type` | string | `round-trip` rows are outbound options priced as the round-trip total |
| `price` | number | Price in `currency` for all passengers (round trip: total for both ways); null when Google shows none |
| `currency` | string | Currency Google priced `price` in: the input currency, or Google's fallback when it does not support that code |
| `airlines` | array | Airlines on the itinerary, as Google names them |
| `airline_codes` | array | IATA airline codes of the flights |
| `flight_numbers` | array | Flight number of every leg |
| `operated_by` | array | Operating carrier when it differs from the marketing airline |
| `departure_airport` | string | Departure airport code |
| `departure_airport_name` | string | Departure airport name |
| `departure_time` | string | Local departure time, `YYYY-MM-DDTHH:MM` |
| `arrival_airport` | string | Arrival airport code |
| `arrival_airport_name` | string | Arrival airport name |
| `arrival_time` | string | Local arrival time, `YYYY-MM-DDTHH:MM` |
| `duration_minutes` | integer | Total travel time in minutes, layovers included |
| `duration` | string | Total travel time as text |
| `stops` | integer | Number of stops (0 = nonstop) |
| `layovers` | array | One entry per stop: airport, airport_name, city, minutes |
| `overnight_layover` | boolean | True when a layover lasts 12 hours or more |
| `co2_kg` | integer | CO2 emissions of the itinerary in kg, when Google shows them |
| `co2_typical_kg` | integer | Typical emissions for this route in kg |
| `co2_vs_typical_pct` | integer | Emissions versus typical, in percent (negative = lower) |
| `is_best` | boolean | In Google's "Best flights" group (the top of the list) |
| `is_cheapest` | boolean | Has the lowest price of its search |
| `cabin_class` | string | Cabin searched |
| `adults` | integer | Adults searched |
| `children` | integer | Children searched |
| `infants` | integer | Infants searched |
| `legs` | array | One entry per flight leg: flight_number, airline, operated_by, aircraft, departure/arrival airport, name and local time, duration_minutes, legroom, co2_kg |
| `url` | string | The Google Flights search page for this route and dates (opens in a browser) |
| `search` | object | The search parameters of this row, as sent: from, to, departureDate, returnDate, adults, children, infants, cabinClass, stops, currency, language |
| `source` | string | Always `google-flights` |
| `scraped_at` | string | UTC time of the scrape |

## Price

Pay per result: $0.10 per 1,000 flights on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Google Flights Scraper](https://apify.com/carabain-digital/google-flights?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Google Flights Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/google-flights/)
