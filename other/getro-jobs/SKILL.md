---
name: getro-jobs
description: "Scrape jobs from Getro-powered VC portfolio job boards (Accel, General Catalyst, Insight Partners, Khosla, 8VC and any other jobs.<fund>.com board): title, company, location, salary, remote, seniority, skills, funding stage. Optional full description. Export to JSON, CSV or Excel. Runs the Apify Actor carabain-digital/getro-jobs. Use for tasks like: Remote software engineer jobs at VC portfolio companies; Startup jobs in Germany of the last 7 days (VC boards)."
---

# Getro Jobs Scraper

Scrape jobs from Getro-powered VC portfolio job boards (Accel, General Catalyst, Insight Partners, Khosla, 8VC and any other jobs.<fund>.com board): title, company, location, salary, remote, seniority, skills, funding stage. Optional full description. Export to JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/getro-jobs`](https://apify.com/carabain-digital/getro-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 10,000 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~getro-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~getro-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"start_urls": [{"url": "https://jobs.accel.com"}, {"url": "https://jobs.generalcatalyst.com"}], "keyword": "software engineer", "remote_only": true, "limit": 50}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/getro-jobs").call(run_input={'start_urls': [{'url': 'https://jobs.accel.com'}, {'url': 'https://jobs.generalcatalyst.com'}], 'keyword': 'software engineer', 'remote_only': True, 'limit': 50})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/getro-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `start_urls` | array | Getro-powered job boards, one URL each. Example: `https://jobs.accel.com`. Any `jobs.<fund>.com` that runs on Getro works (the page address after /jobs is ignored). Leave empty for seven well-known VC boards: Accel, General Catalyst, Insight Partners, Khosla Ventures, 8VC, Sapphire Ventures, DCVC. Boards share many jobs; each job is returned once. Format: `[{"url": "https://..."}]`. |
| `keyword` | string | Job title, skill or company to search for. Example: `machine learning engineer`. Empty = all jobs. |
| `location` | string | Getro matches exact place names: a country (`Germany`), or a city and country (`Berlin, Germany`, `San Francisco, CA, USA`), or `Remote`. Several places: separate with `;` (`Germany; France`) - or with commas when each part is a country. |
| `remote_only` | boolean | Only jobs marked remote by the employer. Default: `false`. |
| `seniority` | array | Only these seniority levels. Leave empty for all. |
| `job_functions` | array | Only these job functions, as Getro names them. Example: `Software Engineering`, `Sales & Business Development`, `Data Science`, `Product`, `Marketing & Communications`, `Operations`, `Design`, `People & HR`. Leave empty for all. |
| `posted_since_days` | integer | Only jobs added in the last N days. Example: `7`. Leave empty for all jobs. |
| `limit` | integer | Stop after this many jobs from each board, newest first. Example: `100`. With the default boards a run can return up to 7 times this many (jobs on several boards are returned once). Default: `100`. |
| `includeDetails` | boolean | Open every job's page to add the full description (plain text), employment type and expiry date. Adds $1 per 1,000 enriched jobs. Default: `false`. |

## Examples

**Remote software engineer jobs at VC portfolio companies**: The newest remote engineering jobs from the Accel and General Catalyst portfolio job boards, with company, salary, seniority and skills.

```json
{
  "start_urls": [
    {
      "url": "https://jobs.accel.com"
    },
    {
      "url": "https://jobs.generalcatalyst.com"
    }
  ],
  "keyword": "software engineer",
  "remote_only": true,
  "limit": 50
}
```

**Startup jobs in Germany of the last 7 days (VC boards)**: Jobs posted in the last 7 days at venture-backed companies in Germany, from seven VC job boards, with full description and employment type.

```json
{
  "location": "Germany",
  "posted_since_days": 7,
  "limit": 100,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `location`, `remote`, `seniority`, `salary_min`, `salary_max`, `board`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable job id, `<source>:<site id>` |
| `source` | string | Short site name |
| `url` | string | Job page on the board |
| `title` | string | Job title |
| `company` | string | Portfolio company hiring |
| `company_url` | string | Company page on the board |
| `location` | string | All locations of the job, comma separated |
| `city` | string | First location's city |
| `postcode` | string | Postcode when the ad has one |
| `region` | string | Region or state when the site gives it |
| `country` | string | Not provided by Getro (null); see location |
| `lat` | number | Latitude of the first location |
| `lon` | number | Longitude of the first location |
| `remote` | string | remote or onsite (Getro has no hybrid) |
| `posted_at` | string | When the job was added to the board |
| `valid_through` | string | Expiry date when the employer set one (full-details add-on) |
| `employment_type` | array | Employment types, e.g. ["FULL_TIME"], ["TEMPORARY"] (full-details add-on); empty without it |
| `hours_per_week_min` | number | Not provided by Getro |
| `hours_per_week_max` | number | Not provided by Getro |
| `salary_min` | number | Employer-stated minimum pay, in units of salary_currency per salary_period |
| `salary_max` | number | Employer-stated maximum pay |
| `salary_currency` | string | Salary currency, ISO 4217 |
| `salary_period` | string | hour, day, week, month or year |
| `education_level` | string | Not provided by Getro |
| `description` | string | Full job description as plain text (full-details add-on) |
| `apply_url` | string | Employer's own apply page |
| `scraped_at` | string | When the job was scraped, ISO 8601 UTC |
| `seniority` | string | entry_level, associate, mid_senior, senior, director, internship; null when unknown |
| `skills` | array | Skill tags of the job |
| `board` | string | Name of the job board the job came from, e.g. Accel |
| `company_stage` | string | Funding stage of the company, e.g. series_c |
| `company_headcount` | number | Company head count as listed on Getro |
| `company_logo` | string | Company logo URL |
| `company_industries` | array | Industry tags of the company |
| `company_id` | number | Getro company id |
| `has_description` | boolean | Whether the job has a description to fetch with the full-details add-on |

## Price

Pay per result: $0.50 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. Opens each job's page: full description (plain text), employment type and expiry date.

Store page, reviews and full documentation: [Getro Jobs Scraper](https://apify.com/carabain-digital/getro-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Getro Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/getro-jobs/)
