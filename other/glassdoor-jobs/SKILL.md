---
name: glassdoor-jobs
description: "Scrape Glassdoor job listings by keyword and location or from a search URL: title, company and rating, salary (stated or estimated), posted date, skills, optional full description. Cloudflare passed with a browser, proxy included. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/glassdoor-jobs. Use for tasks like: New data analyst jobs in New York (Glassdoor); Remote Python jobs with descriptions (Glassdoor)."
---

# Glassdoor Jobs Scraper

Scrape Glassdoor job listings by keyword and location or from a search URL: title, company and rating, salary (stated or estimated), posted date, skills, optional full description. Cloudflare passed with a browser, proxy included. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/glassdoor-jobs`](https://apify.com/carabain-digital/glassdoor-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 50,000 job listings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~glassdoor-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~glassdoor-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keyword": "data analyst", "location": "New York, NY", "posted_since_days": 7, "limit": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/glassdoor-jobs").call(run_input={'keyword': 'data analyst', 'location': 'New York, NY', 'posted_since_days': 7, 'limit': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/glassdoor-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `keyword` | string | Job title or skill to search for. Example: `python developer` or `registered nurse`. Give a keyword and/or a location, or search URLs below. |
| `location` | string | City, state or country; several separated by commas. Example: `Austin, TX` or `London, Chicago, Remote`. `Remote` finds remote jobs. Leave empty for the whole United States. |
| `start_urls` | array | Glassdoor jobs search pages copied from your browser; they are searched in addition to the keyword and location above. Example: `https://www.glassdoor.com/Job/austin-tx-python-developer-jobs-SRCH_IL.0,9_IC1139761_KO10,26.htm`. A `fromAge` or `jobType` in the URL is kept. Format: `[{"url": "https://..."}]`. |
| `posted_since_days` | integer | Only jobs posted in the last N days; the way to get the newest jobs, since Glassdoor's own sort changes nothing. Glassdoor offers 1, 3, 7, 14 and 30; other values round up. Example: `7`. Leave empty for all. |
| `job_type` | string | Only this job type. Example: `fulltime`. Values: `any`, `fulltime`, `parttime`, `contract`, `temporary`, `internship`, `apprenticeship`, `entrylevel`. Default: `"any"`. |
| `remote_only` | boolean | Only jobs that can be done remotely. Default: `false`. |
| `min_rating` | integer | Only employers rated at least this many stars on Glassdoor (1 to 4). Example: `4`. Leave empty for all. |
| `radius_km` | integer | Search this far around the city. Glassdoor offers 5, 10, 15, 25, 50 and 100 miles; the value rounds up to the next one. Example: `50`. Leave empty for the default of 25 miles. |
| `limit` | integer | Stop after this many jobs in total, over all searches. Example: `100`. A search holds about 1,000 jobs at most: split bigger needs over keywords or locations. Default: `100`. |
| `includeDetails` | boolean | Add the full description (plain text and HTML), the apply link and company size, headquarters and website to every job. Adds $1 per 1,000 enriched jobs. Glassdoor allows about 10 jobs per IP, so the Actor switches IP every 10 jobs (about 3 seconds per job). Default: `false`. |

## Examples

**New data analyst jobs in New York (Glassdoor)**: Data analyst jobs in New York posted in the last 7 days on Glassdoor, with salary (stated or estimated), company rating and skills.

```json
{
  "keyword": "data analyst",
  "location": "New York, NY",
  "posted_since_days": 7,
  "limit": 100
}
```

**Remote Python jobs with descriptions (Glassdoor)**: Full-time remote Python developer jobs at companies rated 4 stars or more on Glassdoor, with the full description, salary and company details.

```json
{
  "keyword": "python developer",
  "location": "Remote",
  "job_type": "fulltime",
  "min_rating": 4,
  "limit": 30,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `company_rating`, `location`, `salary_min`, `salary_max`, `salary_period`, `salary_source`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Glassdoor job listing ID prefixed with glassdoor:, stable across runs |
| `title` | string | Job title |
| `company` | string | Employer name |
| `company_id` | integer | Glassdoor employer ID |
| `company_rating` | number | Employer's overall Glassdoor rating (1-5) |
| `company_logo` | string | Employer logo URL |
| `location` | string | Job location as shown on Glassdoor, e.g. Austin, TX or Remote |
| `location_id` | integer | Glassdoor location ID |
| `posted_at` | string | Date posted (YYYY-MM-DD): the scrape date minus the listing's age in days |
| `age_days` | integer | Age of the listing in days |
| `salary_min` | number | Low end of the pay range (employer-stated, or Glassdoor's 10th percentile estimate) |
| `salary_median` | number | Mid point of the pay range |
| `salary_max` | number | High end of the pay range (employer-stated, or Glassdoor's 90th percentile estimate) |
| `salary_currency` | string | Currency code, e.g. USD |
| `salary_period` | string | year, hour, month, week or day |
| `salary_source` | string | employer = stated in the posting; estimated = Glassdoor's estimate |
| `job_type` | string | Full-time, Part-time, Contract, Temporary or Internship, when Glassdoor knows it |
| `work_model` | string | remote, hybrid or onsite, when Glassdoor knows it |
| `experience_level` | string | Entry level, Mid level, Senior level, when Glassdoor knows it |
| `skills` | array | Skills Glassdoor extracted from the posting |
| `easy_apply` | boolean | Apply on Glassdoor without leaving the site |
| `sponsored` | boolean | Paid (promoted) listing |
| `snippet` | string | First lines of the description |
| `url` | string | Glassdoor job page |
| `description` | string | Full job description as plain text (add-on Full details) |
| `description_html` | string | Full job description as HTML (add-on Full details) |
| `apply_url` | string | Glassdoor apply redirect link (add-on Full details) |
| `company_size` | string | Employer size, e.g. 1 to 50 Employees (add-on Full details) |
| `company_headquarters` | string | Employer headquarters (add-on Full details) |
| `company_website` | string | Employer website (add-on Full details) |
| `company_revenue` | string | Employer revenue band (add-on Full details) |
| `company_founded` | integer | Year the employer was founded (add-on Full details) |
| `company_type` | string | Employer type, e.g. Company - Private (add-on Full details) |
| `source_url` | string | The search this job came from |
| `scraped_at` | string | When it was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.10 per 1,000 job listings on the Apify Free plan, less on paid plans, plus $0.025 per run start per GB of memory ($0.10 on the Free plan). No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. Opens each job's detail data: full description as plain text and HTML, apply link, company size, headquarters and website. Charged only for jobs that were enriched.

Store page, reviews and full documentation: [Glassdoor Jobs Scraper](https://apify.com/carabain-digital/glassdoor-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Glassdoor Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/glassdoor-jobs/)
