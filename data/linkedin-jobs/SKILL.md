---
name: linkedin-jobs
description: "Scrape LinkedIn job search without login or cookies: title, company, location, posting date and link for any keywords, place and filters, up to 1,000 jobs per search. Optional full details: description, seniority, employment type, industries, applicants. Search or job URLs. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/linkedin-jobs. Use for tasks like: Data engineer jobs in Berlin, posted this week; Remote software engineer jobs with full descriptions; Jobs from a LinkedIn search URL."
---

# LinkedIn Jobs Scraper

Scrape LinkedIn job search without login or cookies: title, company, location, posting date and link for any keywords, place and filters, up to 1,000 jobs per search. Optional full details: description, seniority, employment type, industries, applicants. Search or job URLs. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/linkedin-jobs`](https://apify.com/carabain-digital/linkedin-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 14,285 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~linkedin-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~linkedin-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keywords": ["data engineer", "analytics engineer"], "location": "Berlin, Germany", "datePosted": "week", "sortBy": "recent", "maxItems": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/linkedin-jobs").call(run_input={'keywords': ['data engineer', 'analytics engineer'], 'location': 'Berlin, Germany', 'datePosted': 'week', 'sortBy': 'recent', 'maxItems': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/linkedin-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `keywords` | array | One search per line: job title or skills. Examples: `data engineer`, `registered nurse`, `"product manager" fintech`. Leave empty to search a location only. |
| `location` | string | City, region or country, as you would type it on LinkedIn. Examples: `Berlin, Germany`, `United States`, `Greater London`, `Remote`. Used for every keyword. Leave empty for worldwide. |
| `startUrls` | array | Search pages copied from LinkedIn (`https://www.linkedin.com/jobs/search/?keywords=data%20engineer&location=Berlin&f_TPR=r86400`) with their filters, or single jobs (`https://www.linkedin.com/jobs/view/4497740809`). One per line. Job URLs always return full details. |
| `datePosted` | string | Only jobs posted in this period. Ignored for LinkedIn search URLs, which carry their own filters. Values: `any`, `day`, `week`, `month`. Default: `"any"`. |
| `jobType` | array | Keep only these job types. Leave empty for all. |
| `experienceLevel` | array | Keep only these seniority levels. Leave empty for all. |
| `workplaceType` | array | Keep only on-site, remote or hybrid jobs. Leave empty for all. |
| `sortBy` | string | Order of the results. `Most recent` lists the newest postings first, useful for daily monitoring. Values: `relevance`, `recent`. Default: `"relevance"`. |
| `maxItems` | integer | Stops each search (each keyword, each URL) after this many jobs. LinkedIn shows at most 1,000 jobs per search. Example: `200`. Default: `25`. |
| `includeDetails` | boolean | Also opens every job's page for the full description (text and HTML), seniority level, employment type, industries and number of applicants. Charged per job with details, on top of the job price. Default: `false`. |

## Examples

**Data engineer jobs in Berlin, posted this week**: The latest 100 "data engineer" and "analytics engineer" jobs in Berlin from the past week, newest first, with company, location and posting date. Change the keywords, place or filters. Export to JSON, CSV or Excel.

```json
{
  "keywords": [
    "data engineer",
    "analytics engineer"
  ],
  "location": "Berlin, Germany",
  "datePosted": "week",
  "sortBy": "recent",
  "maxItems": 100
}
```

**Remote software engineer jobs with full descriptions**: Remote full-time software engineer jobs in the United States from the past 24 hours, with the full description, seniority level, industries and applicant count. Export to JSON, CSV or Excel.

```json
{
  "keywords": [
    "software engineer"
  ],
  "location": "United States",
  "datePosted": "day",
  "jobType": [
    "fulltime"
  ],
  "workplaceType": [
    "remote"
  ],
  "sortBy": "recent",
  "maxItems": 50,
  "includeDetails": true
}
```

**Jobs from a LinkedIn search URL**: Paste any LinkedIn job search URL with its filters (keywords, place, date, job type, experience, workplace) and get its first 200 jobs. Add job URLs to get single jobs with details. Export to JSON, CSV or Excel.

```json
{
  "startUrls": [
    "https://www.linkedin.com/jobs/search/?keywords=product%20manager&location=London%2C%20England%2C%20United%20Kingdom&f_TPR=r604800&f_E=4"
  ],
  "maxItems": 200
}
```

## Output

One dataset item per result. Main fields: `title`, `company`, `location`, `postedAt`, `salary`, `seniorityLevel`, `employmentType`, `applicantsCount`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `linkedin:<job id>` |
| `source` | string | Always `linkedin` |
| `jobId` | string | LinkedIn's job id (the number at the end of the job URL) |
| `url` | string | Job page on LinkedIn |
| `title` | string | Job title |
| `company` | string | Company name |
| `companyUrl` | string | Company page on LinkedIn |
| `companyLogo` | string | Company logo image URL |
| `location` | string | Job location as LinkedIn shows it |
| `postedAt` | string | Posting date, `YYYY-MM-DD` (UTC) |
| `salary` | string | Salary range when LinkedIn shows one to logged-out visitors (rare), as text |
| `benefits` | array | Badges on the search card, e.g. `Be an early applicant`, `Actively Hiring`, `Easy Apply` |
| `description` | string | With `includeDetails`: the job description as plain text, bullets as `- ` |
| `descriptionHtml` | string | With `includeDetails`: the description as LinkedIn's HTML |
| `seniorityLevel` | string | With `includeDetails`: seniority level (`Entry level`, `Mid-Senior level`, `Director`, `Not Applicable`, ...) |
| `employmentType` | string | With `includeDetails`: `Full-time`, `Part-time`, `Contract`, ... |
| `industries` | string | With `includeDetails`: the company's industries as LinkedIn lists them |
| `applicantsCount` | integer | With `includeDetails`: number of applicants; LinkedIn shows `Over 200` as 200 and `Be among the first 25` as 25 |
| `applicantsText` | string | With `includeDetails`: the applicants line as shown |
| `searchKeywords` | string | The keywords of the search that found the job (null for job URLs) |
| `searchLocation` | string | The location of the search that found the job |
| `searchUrl` | string | The LinkedIn search URL that was scraped |
| `position` | integer | Rank of the job in its search (1 = first) |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.35 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $0.50 per 1,000. One job enriched from its page: description (text and HTML), seniority level, employment type, industries and number of applicants. A job with details costs $0.85 per 1,000 in total.

Store page, reviews and full documentation: [LinkedIn Jobs Scraper](https://apify.com/carabain-digital/linkedin-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [LinkedIn Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/linkedin-jobs/)
