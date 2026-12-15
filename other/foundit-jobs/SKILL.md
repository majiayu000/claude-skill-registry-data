---
name: foundit-jobs
description: "Scrape job postings from foundit (ex-Monster India, also Singapore, Malaysia, Indonesia, Hong Kong, Philippines, Gulf): title, company, location, salary, experience, skills, posting date. Optional full description. Filter by keyword, city and age. No proxy needed. Export to JSON, CSV or Excel. Runs the Apify Actor carabain-digital/foundit-jobs. Use for tasks like: Python developer jobs in Bengaluru (foundit); Accountant jobs of the last 7 days (foundit)."
---

# foundit Jobs Scraper

Scrape job postings from foundit (ex-Monster India, also Singapore, Malaysia, Indonesia, Hong Kong, Philippines, Gulf): title, company, location, salary, experience, skills, posting date. Optional full description. Filter by keyword, city and age. No proxy needed. Export to JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/foundit-jobs`](https://apify.com/carabain-digital/foundit-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 2,793 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~foundit-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~foundit-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keyword": "python developer", "location": "Bengaluru", "limit": 50}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/foundit-jobs").call(run_input={'keyword': 'python developer', 'location': 'Bengaluru', 'limit': 50})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/foundit-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `keyword` | string | Job title, skill or company to search for. Example: `python developer` or `accountant`. Leave empty to list the newest jobs. |
| `location` | string | City, or several separated by commas. Example: `Pune` or `Mumbai, Delhi NCR, Hyderabad`. Leave empty for all of the country. |
| `country` | string | Which foundit site to search. Example: `IN`. The location text must fit that country. Values: `IN`, `SG`, `MY`, `ID`, `HK`, `PH`, `GULF`. Default: `"IN"`. |
| `posted_since_days` | integer | Only jobs posted in the last N days. Example: `7`. foundit filters 1, 3, 7, 15 and 30 days; other values are applied on the posting date. Leave empty for all ads. |
| `limit` | integer | Stop after this many jobs. Example: `500`. foundit serves at most about 9,500 jobs per search: split bigger needs over several keywords or cities. Default: `100`. |
| `includeDetails` | boolean | Open every job's detail to add the full description (plain text), state and coordinates. Adds $1 per 1,000 enriched jobs. Default: `false`. |

## Examples

**Python developer jobs in Bengaluru (foundit)**: The newest Python developer jobs in Bengaluru on foundit.in, with company, experience, skills and posting date.

```json
{
  "keyword": "python developer",
  "location": "Bengaluru",
  "limit": 50
}
```

**Accountant jobs of the last 7 days (foundit)**: Accountant jobs in Mumbai and Delhi NCR posted in the last 7 days on foundit.in, with full description.

```json
{
  "keyword": "accountant",
  "location": "Mumbai, Delhi NCR",
  "posted_since_days": 7,
  "limit": 100,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `city`, `experience_min_years`, `salary_max`, `skills`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable job id, `<source>:<site id>` |
| `source` | string | Short site name |
| `url` | string | Public job page |
| `title` | string | Job title |
| `company` | string | Employer or recruiter name |
| `company_url` | string | Company page on foundit (null when the employer is hidden) |
| `location` | string | Location text as shown on foundit; ads for several cities list them all, comma separated |
| `city` | string | First location of the ad |
| `postcode` | string | Not provided by foundit |
| `region` | string | State or region of the first location (full-details add-on) |
| `country` | string | ISO country code of the foundit site searched (null on the Gulf site, which covers several countries) |
| `lat` | number | Latitude of the first location (full-details add-on) |
| `lon` | number | Longitude of the first location (full-details add-on) |
| `remote` | string | remote when foundit tags the ad Work From Home; null otherwise |
| `posted_at` | string | Date foundit published the ad |
| `valid_through` | string | Date the ad closes |
| `employment_type` | array | schema.org employment types, e.g. ["FULL_TIME"] |
| `hours_per_week_min` | number | Not provided by foundit |
| `hours_per_week_max` | number | Not provided by foundit |
| `salary_min` | number | Minimum salary per year when the employer shows one (most ads hide it) |
| `salary_max` | number | Maximum salary per year when the employer shows one (most ads hide it) |
| `salary_currency` | string | Salary currency, ISO 4217 (INR on foundit.in) |
| `salary_period` | string | year |
| `education_level` | string | Not provided by foundit |
| `description` | string | Full job description as plain text (full-details add-on) |
| `apply_url` | string | External apply link for aggregated ads; null for ads applied to on foundit (use the job url) |
| `experience_min_years` | number | Minimum years of experience asked |
| `experience_max_years` | number | Maximum years of experience asked |
| `skills` | array | Skills listed on the ad |
| `industries` | array | Industries of the ad |
| `functions` | array | Job functions of the ad |
| `job_types` | array | foundit job tags, e.g. Permanent Job, Contract Job, Work From Home, Jobs for Women |
| `scraped_at` | string | When the job was scraped, ISO 8601 UTC |

## Price

Pay per result: $1.79 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. Opens each job's detail: full description (plain text), state, coordinates and exact employment type.

Store page, reviews and full documentation: [foundit Jobs Scraper](https://apify.com/carabain-digital/foundit-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [foundit Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/foundit-jobs/)
