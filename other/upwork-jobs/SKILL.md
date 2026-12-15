---
name: upwork-jobs
description: "Scrape Upwork job search without login or cookies: title, description, budget or hourly rate, experience level, duration, skills and publish date for any query and filters, up to 1,600 jobs per search. Optional details: client country, spend, rating, proposals. Search or job URLs. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/upwork-jobs. Use for tasks like: Newest Python developer jobs on Upwork; High-paying hourly expert jobs from the last week; Jobs from an Upwork search URL."
---

# Upwork Jobs Scraper

Scrape Upwork job search without login or cookies: title, description, budget or hourly rate, experience level, duration, skills and publish date for any query and filters, up to 1,600 jobs per search. Optional details: client country, spend, rating, proposals. Search or job URLs. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/upwork-jobs`](https://apify.com/carabain-digital/upwork-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 27,777 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~upwork-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~upwork-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"queries": ["python developer", "django"], "sortBy": "recent", "maxItems": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/upwork-jobs").call(run_input={'queries': ['python developer', 'django'], 'sortBy': 'recent', 'maxItems': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/upwork-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `queries` | array | One search per line, as you would type it into Upwork's job search. Examples: `python developer`, `react native`, `"data engineer" airflow`. |
| `startUrls` | array | Search pages copied from Upwork (`https://www.upwork.com/nx/search/jobs/?q=python&t=0&hourly_rate=30-60`) with their filters, or single jobs (`https://www.upwork.com/jobs/~022129806332378968663`). One per line. Job URLs always return full details. |
| `sortBy` | string | `Most recent` lists the newest jobs first and pages through every result (up to about 1,600 per search). Upwork shows logged-out visitors only the first 50 results of `Best match`. Values: `recent`, `relevance`. Default: `"recent"`. |
| `jobType` | string | Keep only hourly or only fixed-price jobs. Values: `any`, `hourly`, `fixed`. Default: `"any"`. |
| `experienceLevel` | array | Keep only these levels. Leave empty for all. |
| `hourlyRateMin` | integer | Only hourly jobs whose budget range reaches at least this rate in USD (the range may start lower). Example: `30`. Selects hourly jobs by itself. |
| `hourlyRateMax` | integer | Only hourly jobs with a budget up to this rate in USD. Example: `60`. |
| `fixedBudgetMin` | integer | Only fixed-price jobs with at least this budget in USD. Example: `1000`. Selects fixed-price jobs by itself. |
| `fixedBudgetMax` | integer | Only fixed-price jobs with at most this budget in USD. Example: `5000`. |
| `clientHires` | string | Keep only jobs of clients with this many hires so far. Values: `any`, `none`, `1-9`, `10+`. Default: `"any"`. |
| `workload` | string | Keep only part-time or full-time hourly jobs. Values: `any`, `part_time`, `full_time`. Default: `"any"`. |
| `duration` | array | Keep only jobs with these project lengths. Leave empty for all. |
| `clientCountries` | array | Only jobs from clients in these countries, by English name. Example: `United States`, `Germany`. One per line. |
| `postedWithinDays` | number | Stops each search at the first job older than this many days (use with `Most recent`). Example: `1` for the last 24 hours, `0.25` for 6 hours. |
| `maxItems` | integer | Stops each search (each query, each URL) after this many jobs. Upwork shows at most about 1,600 `Most recent` jobs per search. Example: `500`. Default: `25`. |
| `includeDetails` | boolean | Also opens every job's page for the full description, category, proposals, interviews, hires and the client's country, city, payment status, total spent, rating and member-since date. Charged per job with details, on top of the job price. Default: `false`. |

## Examples

**Newest Python developer jobs on Upwork**: The latest 100 "python developer" and "django" jobs on Upwork, newest first, with budget or hourly rate, level, duration and skills. Change the queries or add filters. Export to JSON, CSV or Excel.

```json
{
  "queries": [
    "python developer",
    "django"
  ],
  "sortBy": "recent",
  "maxItems": 100
}
```

**High-paying hourly expert jobs from the last week**: Expert-level hourly jobs whose budget reaches $50 an hour or more, posted in the last 7 days, with the full description, client country, spend and rating. Change the query, rate or level.

```json
{
  "queries": [
    "machine learning"
  ],
  "jobType": "hourly",
  "experienceLevel": [
    "expert"
  ],
  "hourlyRateMin": 50,
  "postedWithinDays": 7,
  "sortBy": "recent",
  "maxItems": 50,
  "includeDetails": true
}
```

**Jobs from an Upwork search URL**: Paste any Upwork job search URL with its filters (query, hourly or fixed, level, budget, client country) and get its first 200 jobs. Add job URLs to get single jobs with full details.

```json
{
  "startUrls": [
    "https://www.upwork.com/nx/search/jobs/?q=shopify&t=1&amount=500-&sort=recency"
  ],
  "maxItems": 200
}
```

## Output

One dataset item per result. Main fields: `title`, `jobType`, `hourlyMin`, `hourlyMax`, `fixedBudget`, `experienceLevel`, `duration`, `publishedAt`, `clientCountry`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `upwork:<job id>` |
| `source` | string | Always `upwork` |
| `jobId` | string | Upwork's job id (uid) |
| `url` | string | Job page on Upwork |
| `title` | string | Job title |
| `description` | string | Job description as text. Search rows: the description as the search shows it; with the details add-on: the full text |
| `jobType` | string | `hourly` or `fixed` |
| `fixedBudget` | number | Budget of a fixed-price job in USD (null for hourly jobs) |
| `hourlyMin` | number | Lowest hourly rate the client set, USD (null when the client left it open) |
| `hourlyMax` | number | Highest hourly rate the client set, USD |
| `weeklyBudget` | number | Weekly retainer budget in USD, when the job has one |
| `currency` | string | Budget currency |
| `experienceLevel` | string | `entry`, `intermediate` or `expert` |
| `duration` | string | Expected project length as Upwork words it |
| `workload` | string | `full_time` (more than 30 hrs/week) or `part_time` (less than 30), when the job says |
| `skills` | array | Skills the client asked for |
| `publishedAt` | string | When the job was published, UTC ISO 8601 with milliseconds |
| `createdAt` | string | When the client created the job, UTC ISO 8601 |
| `proposalsTier` | string | Proposals bucket when Upwork shows it (logged out it is empty; see `proposalsCount` with the details add-on) |
| `clientCountry` | string | Client country. Details add-on (the search hides client data from logged-out visitors) |
| `clientCity` | string | Client city. Details add-on |
| `clientPaymentVerified` | boolean | Whether the client's payment method is verified. Details add-on |
| `clientTotalSpent` | number | Total the client spent on Upwork, USD. Details add-on, when the client has spent anything |
| `clientRating` | number | Client feedback score, 0-5. Details add-on, when the client has reviews |
| `clientReviews` | integer | Number of reviews freelancers gave the client. Details add-on |
| `clientHires` | integer | Number of contracts the client has had. Details add-on |
| `clientJobsWithHires` | integer | Number of the client's jobs that led to a hire. Details add-on |
| `clientHoursBilled` | number | Hours billed on the client's hourly contracts. Details add-on |
| `clientMemberSince` | string | Date the client joined Upwork. Details add-on |
| `category` | string | Job category. Details add-on |
| `categoryGroup` | string | Category group. Details add-on |
| `proposalsCount` | integer | Number of proposals submitted so far. Details add-on |
| `interviewing` | integer | Freelancers the client invited to interview. Details add-on |
| `invitesSent` | integer | Invitations the client sent. Details add-on |
| `hired` | integer | Freelancers already hired for this job. Details add-on |
| `clientLastActive` | string | When the client was last active on this job, UTC ISO 8601. Details add-on |
| `searchQuery` | string | The query that found the job (null for job URLs) |
| `searchUrl` | string | Upwork search page that listed the job |
| `position` | integer | Rank of the job in its search (1 = first) |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.18 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. One job enriched from its page: full description, category, proposals, interviews, hires and the client's country, spend, rating and member-since date. A job with details costs $1.18 per 1,000 in total.

Store page, reviews and full documentation: [Upwork Jobs Scraper](https://apify.com/carabain-digital/upwork-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Upwork Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/upwork-jobs/)
