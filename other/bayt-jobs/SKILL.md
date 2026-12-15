---
name: bayt-jobs
description: "Scrape job postings from Bayt.com, the Gulf and Middle East job board: title, company, city, posting date, salary, career level, summary. Optional full details: description and employment type. Filter by country (UAE, Saudi, Qatar, Egypt...), keyword, city, age. Export to JSON, CSV or Excel. Runs the Apify Actor carabain-digital/bayt-jobs. Use for tasks like: Accountant jobs in Dubai (Bayt); Engineer jobs in Saudi Arabia, last 7 days (Bayt)."
---

# Bayt Jobs Scraper

Scrape job postings from Bayt.com, the Gulf and Middle East job board: title, company, city, posting date, salary, career level, summary. Optional full details: description and employment type. Filter by country (UAE, Saudi, Qatar, Egypt...), keyword, city, age. Export to JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/bayt-jobs`](https://apify.com/carabain-digital/bayt-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 7,936 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~bayt-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~bayt-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"country": "uae", "keyword": "accountant", "location": "Dubai", "limit": 50}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/bayt-jobs").call(run_input={'country': 'uae', 'keyword': 'accountant', 'location': 'Dubai', 'limit': 50})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/bayt-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `country` | string | Bayt country site to search. Example: `uae` or `saudi-arabia`. Values: `uae`, `saudi-arabia`, `qatar`, `egypt`, `kuwait`, `bahrain`, `oman`, `jordan`, `lebanon`, `iraq`, `morocco`, `tunisia`, `pakistan`, `india`, `turkey`, `international`. Default: `"uae"`. |
| `keyword` | string | Job title or skill. Example: `accountant` or `software engineer`. Leave empty for all newest jobs. |
| `location` | string | City in the chosen country; several allowed, comma separated. Example: `Dubai` or `Riyadh, Jeddah`. Leave empty for the whole country. |
| `posted_since_days` | integer | Only jobs posted in the last N days. Example: `7`. Bayt filters 1, 7 and 30 days; other values are applied on the posting date. Leave empty for all ads. |
| `limit` | integer | Stop after this many jobs. Example: `100`. About 30 jobs per page; there is no fixed maximum. Default: `100`. |
| `includeDetails` | boolean | Open every job's page to add the full description (plain text), employment type, valid-through date and region. Adds $1 per 1,000 enriched jobs. Slower: one extra request per job. Default: `false`. |

## Examples

**Accountant jobs in Dubai (Bayt)**: The newest accountant jobs in Dubai on Bayt.com, with company, salary when shown, career level and posting date.

```json
{
  "country": "uae",
  "keyword": "accountant",
  "location": "Dubai",
  "limit": 50
}
```

**Engineer jobs in Saudi Arabia, last 7 days (Bayt)**: Engineer jobs in Riyadh and Jeddah posted in the last 7 days on Bayt.com, with full description and employment type.

```json
{
  "country": "saudi-arabia",
  "keyword": "engineer",
  "location": "Riyadh, Jeddah",
  "posted_since_days": 7,
  "limit": 100,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `city`, `salary_min`, `salary_max`, `career_level`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable job id, `<source>:<site id>` |
| `source` | string | Short site name |
| `url` | string | Public job page |
| `title` | string | Job title |
| `company` | string | Employer or recruiter name |
| `company_url` | string | Company page on Bayt |
| `location` | string | City and country as shown on Bayt, e.g. `Dubai, UAE` |
| `city` | string | City of the job |
| `postcode` | string | Postcode (full-details add-on, when the ad has one) |
| `region` | string | Region or emirate/province (full-details add-on) |
| `country` | string | ISO country code of the search country; null for the `international` search |
| `lat` | number | Not provided by Bayt |
| `lon` | number | Not provided by Bayt |
| `remote` | string | `remote` when Bayt flags the job as remote; null otherwise |
| `posted_at` | string | Date and time Bayt published the ad |
| `valid_through` | string | Date the ad stops being published (full-details add-on) |
| `employment_type` | array | schema.org employment types, e.g. ["FULL_TIME"] (full-details add-on); empty without it |
| `hours_per_week_min` | number | Minimum hours per week |
| `hours_per_week_max` | number | Maximum hours per week |
| `salary_min` | number | Lower end of the salary the employer shows (about a quarter of the jobs show one) |
| `salary_max` | number | Upper end of the salary; equal to the minimum for a single figure |
| `salary_currency` | string | Salary currency, ISO 4217 |
| `salary_period` | string | Always `month`: Bayt quotes monthly pay |
| `education_level` | string | Not provided by Bayt |
| `description` | string | Full job description as plain text (full-details add-on) |
| `apply_url` | string | Not provided by Bayt (use the job url) |
| `scraped_at` | string | When the job was scraped, ISO 8601 UTC |
| `summary` | string | Bayt's short summary of the ad, from the search list |
| `career_level` | string | Career level shown by Bayt, e.g. `Entry level`, `Mid career`, `Management` |

## Price

Pay per result: $0.63 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. Opens each job's page: full description (plain text), employment type, valid-through date and region.

Store page, reviews and full documentation: [Bayt Jobs Scraper](https://apify.com/carabain-digital/bayt-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Bayt Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/bayt-jobs/)
