---
name: hiringcafe-jobs
description: "Scrape jobs from HiringCafe, the AI job search engine over company career pages: title, company, location, remote, salary, seniority, skills, apply link. Optional full descriptions. Filter by keyword, location, remote, type and age. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/hiringcafe-jobs. Use for tasks like: Remote software engineer jobs (HiringCafe); Nursing jobs of the last 7 days (HiringCafe)."
---

# HiringCafe Jobs Scraper

Scrape jobs from HiringCafe, the AI job search engine over company career pages: title, company, location, remote, salary, seniority, skills, apply link. Optional full descriptions. Filter by keyword, location, remote, type and age. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/hiringcafe-jobs`](https://apify.com/carabain-digital/hiringcafe-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 6,172 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~hiringcafe-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~hiringcafe-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keyword": "software engineer", "location": "United States", "remote": "remote", "limit": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/hiringcafe-jobs").call(run_input={'keyword': 'software engineer', 'location': 'United States', 'remote': 'remote', 'limit': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/hiringcafe-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `keyword` | string | Job title or skill to search for. Example: `data engineer` or `registered nurse`. Give a keyword and/or a location; with neither, `software engineer` is searched. |
| `location` | string | City, state or country; several separated by commas. Example: `Austin` or `Germany, Netherlands`. Leave empty to search worldwide. HiringCafe also returns remote jobs open to that region. |
| `remote` | string | Only remote, hybrid or onsite jobs. Example: `remote`. Values: `any`, `remote`, `hybrid`, `onsite`. Default: `"any"`. |
| `employment_types` | array | Only these employment types. Example: `["Full Time", "Contract"]`. Leave empty for all. |
| `posted_since_days` | integer | Only jobs HiringCafe saw in the last N days. Example: `7`. Leave empty for all jobs. |
| `limit` | integer | Stop after this many jobs. Example: `100`. Newest jobs come first. Very large searches stop around 3,500 jobs: split them over several keywords or locations. Default: `100`. |
| `includeDetails` | boolean | Open every job's page to add the full description as plain text. Adds $2 per 1,000 enriched jobs and takes about 2 seconds per job. Default: `false`. |

## Examples

**Remote software engineer jobs (HiringCafe)**: The newest remote software engineer jobs in the United States on HiringCafe, with salary, seniority and skills.

```json
{
  "keyword": "software engineer",
  "location": "United States",
  "remote": "remote",
  "limit": 100
}
```

**Nursing jobs of the last 7 days (HiringCafe)**: Registered nurse jobs in the United States seen in the last 7 days on HiringCafe, with full descriptions.

```json
{
  "keyword": "registered nurse",
  "location": "United States",
  "posted_since_days": 7,
  "limit": 100,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `location`, `remote`, `salary_min`, `salary_max`, `seniority_level`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable job id, `<source>:<site id>` |
| `source` | string | Short site name |
| `url` | string | Job page on HiringCafe |
| `title` | string | Job title |
| `company` | string | Employer or recruiter name |
| `company_url` | string | Company website |
| `location` | string | Location text as shown on HiringCafe; jobs open in several places list them separated by 'or' |
| `city` | string | First workplace city |
| `postcode` | string | Postcode when the ad has one |
| `region` | string | State or region of the first workplace |
| `country` | string | ISO country code of the first workplace country |
| `lat` | number | Latitude of the first workplace |
| `lon` | number | Longitude of the first workplace |
| `remote` | string | remote, hybrid, onsite or field, as classified by HiringCafe |
| `posted_at` | string | Estimated publish date of the posting |
| `valid_through` | string | Not provided by HiringCafe |
| `employment_type` | array | schema.org employment types, e.g. ["FULL_TIME"] |
| `hours_per_week_min` | number | Not provided by HiringCafe |
| `hours_per_week_max` | number | Not provided by HiringCafe |
| `salary_min` | number | Minimum salary stated in the posting |
| `salary_max` | number | Maximum salary stated in the posting |
| `salary_currency` | string | Salary currency, ISO 4217 |
| `salary_period` | string | hour, day, week, biweek, month or year |
| `education_level` | string | Highest degree the posting requires: associate, bachelor, master or doctorate; null when none is required |
| `description` | string | Full job description as plain text (full-details add-on) |
| `apply_url` | string | The employer's own application page |
| `scraped_at` | string | When the job was scraped, ISO 8601 UTC |
| `ats` | string | Applicant tracking system hosting the posting (workday, greenhouse, ...) |
| `job_category` | string | HiringCafe's job category, e.g. Software Development |
| `seniority_level` | string | Entry Level, Mid Level, Senior Level, ... |
| `role_type` | string | Individual Contributor or People Manager |
| `requirements_summary` | string | One-paragraph summary of the requirements |
| `skills` | array | Technical tools and skills the posting names |
| `languages` | array | Languages the posting requires |
| `min_years_experience` | number | Minimum years of industry and role experience |
| `visa_sponsorship` | boolean | Whether the posting offers visa sponsorship |
| `security_clearance` | string | Security clearance required, or None |
| `company_industry` | string | Company sector and industry |
| `company_size` | number | Number of employees |
| `company_founded` | number | Year the company was founded |
| `company_tagline` | string | One-line company description |

## Price

Pay per result: $0.81 per 1,000 job postings on the Apify Free plan, less on paid plans, plus $0.025 per run start per GB of memory ($0.10 on the Free plan). No subscription; Apify bills the run to the user's account.
- Full details: $2.00 per 1,000. Opens each job's page: full description as plain text. Charged only for jobs that were enriched.

Store page, reviews and full documentation: [HiringCafe Jobs Scraper](https://apify.com/carabain-digital/hiringcafe-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [HiringCafe Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/hiringcafe-jobs/)
