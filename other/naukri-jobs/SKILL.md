---
name: naukri-jobs
description: "Scrape job postings from Naukri.com (India): title, company, location, posting date, salary range, experience, skills, ratings. Optional full details: description, education, employment type. Filter by keyword, city, experience, salary, work mode, age. Indian proxy built in. JSON, CSV or Excel. Runs the Apify Actor carabain-digital/naukri-jobs. Use for tasks like: Python developer jobs in Bengaluru (Naukri); Remote jobs of the last 7 days (Naukri)."
---

# Naukri Jobs Scraper

Scrape job postings from Naukri.com (India): title, company, location, posting date, salary range, experience, skills, ratings. Optional full details: description, education, employment type. Filter by keyword, city, experience, salary, work mode, age. Indian proxy built in. JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/naukri-jobs`](https://apify.com/carabain-digital/naukri-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 14,285 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~naukri-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~naukri-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keyword": "python developer", "location": "Bengaluru", "limit": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/naukri-jobs").call(run_input={'keyword': 'python developer', 'location': 'Bengaluru', 'limit': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/naukri-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `keyword` | string | Job title or skill to search for. Example: `python developer` or `data analyst`. Give a keyword and/or a location. |
| `location` | string | One or more Indian cities, comma separated. Example: `Bengaluru` or `Pune, Mumbai, Hyderabad`. Use the city name as Naukri writes it; a place Naukri does not know is ignored. Give a keyword and/or a location. |
| `experience_years` | integer | Only jobs that accept this many years of experience, like Naukri's experience slider. Example: `3`. Use `0` for freshers. |
| `work_mode` | string | Only jobs with this work mode. Example: `remote`. Values: `any`, `office`, `remote`, `hybrid`. Default: `"any"`. |
| `min_salary_lakhs` | integer | Only jobs in Naukri's salary bands that start at or above this: 0, 3, 6, 10, 15, 25, 50, 75 or 100 lakh a year. Example: `10` gives the 10-15 lakh band and up. Most ads hide the salary, so this narrows a lot. |
| `posted_since_days` | integer | Only jobs posted in the last N days. Example: `7`. Naukri filters 1, 3, 7, 15 and 30 days (other values use the next one up and are cut on the posting date). Leave empty for all ads. |
| `limit` | integer | Stop after this many jobs, newest first. Example: `500`. Naukri serves at most about 15,000 jobs per search: split bigger needs over several keywords or cities. Default: `100`. |
| `includeDetails` | boolean | Open every job's detail data to add the full description, education, employment type, all key skills, applicants and the exact work mode. Adds $1 per 1,000 enriched jobs. Slower: about 4 jobs per second. Default: `false`. |

## Examples

**Python developer jobs in Bengaluru (Naukri)**: The newest Python developer jobs in Bengaluru on Naukri.com, with company, experience, skills, rating and salary range when shown.

```json
{
  "keyword": "python developer",
  "location": "Bengaluru",
  "limit": 100
}
```

**Remote jobs of the last 7 days (Naukri)**: Remote jobs in India posted in the last 7 days on Naukri.com, with full description, education and employment type.

```json
{
  "keyword": "software engineer",
  "work_mode": "remote",
  "posted_since_days": 7,
  "limit": 100,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `posted_at`, `title`, `company`, `city`, `experience_min_years`, `salary_min`, `salary_max`, `remote`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable job id, `<source>:<site id>` |
| `source` | string | Short site name |
| `url` | string | Public job page |
| `title` | string | Job title |
| `company` | string | Employer or recruiter name |
| `company_url` | string | Company page on Naukri |
| `location` | string | Location label as shown on Naukri: one or more cities, or `Remote`; hybrid ads read `Hybrid - Pune, Mumbai` |
| `city` | string | First city of the ad (empty for pure remote ads without detail) |
| `postcode` | string | Not provided by Naukri |
| `region` | string | Not provided by Naukri |
| `country` | string | IN |
| `lat` | number | Not provided by Naukri |
| `lon` | number | Not provided by Naukri |
| `remote` | string | onsite, hybrid or remote. List data only tells hybrid and remote ads apart; the full-details add-on adds onsite for the rest |
| `posted_at` | string | When the job was posted on Naukri (UTC) |
| `valid_through` | string | Not provided by Naukri |
| `employment_type` | array | schema.org employment types, e.g. ["FULL_TIME"] (full-details add-on); empty without it |
| `hours_per_week_min` | number | Not provided by Naukri |
| `hours_per_week_max` | number | Not provided by Naukri |
| `salary_min` | number | Lowest salary the employer shows, INR per year (most Naukri ads hide the salary: null) |
| `salary_max` | number | Highest salary the employer shows, INR per year |
| `salary_currency` | string | INR |
| `salary_period` | string | year |
| `education_level` | string | Required degrees as listed on the ad, `;` separated (full-details add-on) |
| `description` | string | Job description as plain text. A short excerpt in the search list; the full text with the full-details add-on |
| `apply_url` | string | Not provided by Naukri (use the job url) |
| `scraped_at` | string | When the job was scraped, ISO 8601 UTC |
| `experience_min_years` | integer | Minimum years of experience asked |
| `experience_max_years` | integer | Maximum years of experience asked |
| `skills` | array | Key skills of the ad |
| `vacancies` | integer | Number of open positions |
| `company_rating` | number | Company rating (1-5) from AmbitionBox employee reviews |
| `company_reviews` | integer | Number of AmbitionBox reviews behind the rating |
| `applicants` | integer | Applicants so far (full-details add-on) |

## Price

Pay per result: $0.35 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. Fetches each job's detail data: full description, education, employment type, all key skills, applicants and exact work mode.

Store page, reviews and full documentation: [Naukri Jobs Scraper](https://apify.com/carabain-digital/naukri-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Naukri Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/naukri-jobs/)
