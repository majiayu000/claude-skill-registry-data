---
name: seek-jobs
description: "Scrape job postings from SEEK Australia and New Zealand: title, company, suburb, state, salary, work type, remote/hybrid, category and posting date. Optional full description. Filter by keyword, location, work type, salary and age. No proxy needed. JSON, CSV or Excel. Runs the Apify Actor carabain-digital/seek-jobs. Use for tasks like: Software engineer jobs in Sydney (SEEK); Nurse jobs in New Zealand, last 7 days (SEEK)."
---

# SEEK Jobs Scraper

Scrape job postings from SEEK Australia and New Zealand: title, company, suburb, state, salary, work type, remote/hybrid, category and posting date. Optional full description. Filter by keyword, location, work type, salary and age. No proxy needed. JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/seek-jobs`](https://apify.com/carabain-digital/seek-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 6,172 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~seek-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~seek-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keyword": "software engineer", "location": "Sydney", "limit": 50}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/seek-jobs").call(run_input={'keyword': 'software engineer', 'location': 'Sydney', 'limit': 50})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/seek-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `keyword` | string | Job title, skill or company to search for. Example: `software engineer` or `registered nurse`. Leave empty to list the newest jobs of a location. |
| `location` | string | Suburb, city or state. Several places, comma separated, are searched one after the other. Example: `Sydney` or `Perth WA, Brisbane QLD`. Empty searches the whole country. |
| `country` | string | Which SEEK site to search. Values: `AU`, `NZ`. Default: `"AU"`. |
| `radius_km` | integer | Search radius around the location, in km. Example: `25`. Needs a location; SEEK's default is 50 km. |
| `posted_since_days` | integer | Only jobs listed in the last N days. Example: `7`. Leave empty for all ads. |
| `employment_type` | string | Only jobs of this work type. Values: `any`, `full_time`, `part_time`, `contract`, `casual`. Default: `"any"`. |
| `work_arrangement` | string | Only on-site, hybrid or remote jobs. Values: `any`, `onsite`, `hybrid`, `remote`. Default: `"any"`. |
| `salary_min` | integer | Only jobs paying at least this per year, in AUD or NZD. Example: `100000`. SEEK converts hourly and daily rates. |
| `salary_max` | integer | Only jobs paying at most this per year. Example: `150000`. |
| `limit` | integer | Stop after this many jobs. Example: `100`. SEEK shows at most about 550 jobs per search and place, so a single place gives at most 550: use several places, keywords or a short date window for more. Default: `100`. |
| `includeDetails` | boolean | Fetch every job's full description (plain text) and expiry date. Adds $1 per 1,000 enriched jobs. Default: `false`. |

## Examples

**Software engineer jobs in Sydney (SEEK)**: The newest software engineer jobs in Sydney on SEEK.com.au, with company, suburb, salary, work type, remote/hybrid flag and posting date.

```json
{
  "keyword": "software engineer",
  "location": "Sydney",
  "limit": 50
}
```

**Nurse jobs in New Zealand, last 7 days (SEEK)**: Nursing jobs on SEEK.co.nz listed in the last 7 days, with full description and expiry date.

```json
{
  "country": "NZ",
  "keyword": "nurse",
  "posted_since_days": 7,
  "limit": 100,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `city`, `region`, `salary_text`, `remote`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable job id, `<source>:<site id>` |
| `source` | string | Short site name (`seek`) |
| `url` | string | Public job page on SEEK |
| `title` | string | Job title |
| `company` | string | Employer or recruiter name (the advertiser for private ads) |
| `company_url` | string | Company profile page on SEEK (only for employers that have one) |
| `location` | string | Location label as shown on SEEK, e.g. `Surry Hills, Sydney NSW` |
| `city` | string | Suburb or city (first part of the location label) |
| `postcode` | string | Not provided by SEEK |
| `region` | string | State (AU: NSW, VIC, QLD, ...) or region (NZ), when the label has one |
| `country` | string | ISO country code of the SEEK site (AU or NZ) |
| `lat` | number | Not provided by SEEK |
| `lon` | number | Not provided by SEEK |
| `remote` | string | onsite, hybrid or remote, from the ad's work arrangement |
| `posted_at` | string | When the ad was listed, ISO 8601 UTC |
| `valid_through` | string | Date the ad expires (full-details add-on); null without it |
| `employment_type` | array | schema.org employment types: FULL_TIME, PART_TIME, CONTRACTOR (contract/temp), PER_DIEM (casual) |
| `hours_per_week_min` | number | Not provided by SEEK |
| `hours_per_week_max` | number | Not provided by SEEK |
| `salary_min` | number | Lower end of the pay range, only when the employer wrote amounts with a $ sign (see salary_text for the raw text) |
| `salary_max` | number | Upper end of the pay range (same as salary_min for a single figure) |
| `salary_currency` | string | AUD or NZD |
| `salary_period` | string | hour, day, week, month or year (no period word and 1,000 or more is read as year) |
| `education_level` | string | Not provided by SEEK |
| `description` | string | Full job description as plain text (full-details add-on) |
| `apply_url` | string | Not provided by SEEK (use the job url) |
| `scraped_at` | string | When the job was scraped, ISO 8601 UTC |
| `salary_text` | string | The salary text exactly as the employer wrote it, e.g. `$120,000 - $140,000 + super` or `Competitive`; null when empty |
| `category` | string | SEEK classification, e.g. Information & Communication Technology |
| `subcategory` | string | SEEK sub-classification, e.g. Engineering - Software |
| `summary` | string | The short teaser SEEK shows in search results |
| `bullet_points` | array | The up to three highlight bullets of the ad |

## Price

Pay per result: $0.81 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. Fetches each job's full description (plain text) and the date the ad expires.

Store page, reviews and full documentation: [SEEK Jobs Scraper](https://apify.com/carabain-digital/seek-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [SEEK Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/seek-jobs/)
