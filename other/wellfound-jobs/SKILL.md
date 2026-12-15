---
name: wellfound-jobs
description: "Scrape Wellfound (AngelList) startup jobs without login: title, company with size and stage, location, remote flag, salary and equity range, job type and posted date by role and city, remote, or URL. Optional full description. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/wellfound-jobs. Use for tasks like: Software engineer jobs at San Francisco startups; Remote design and product jobs with full descriptions; Jobs from Wellfound search or company URLs."
---

# Wellfound Jobs Scraper

Scrape Wellfound (AngelList) startup jobs without login: title, company with size and stage, location, remote flag, salary and equity range, job type and posted date by role and city, remote, or URL. Optional full description. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/wellfound-jobs`](https://apify.com/carabain-digital/wellfound-jobs?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 7,042 job postings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~wellfound-jobs/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~wellfound-jobs/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"roles": ["software-engineer"], "locations": ["san-francisco"], "maxItems": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/wellfound-jobs").call(run_input={'roles': ['software-engineer'], 'locations': ['san-francisco'], 'maxItems': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/wellfound-jobs`.

## Input

| Field | Type | Description |
|---|---|---|
| `roles` | array | Job roles as on Wellfound's role pages, one per line. Examples: `software-engineer`, `product-manager`, `data scientist`, `designer`. Spaces become dashes. See wellfound.com/role/<role> for the names. |
| `locations` | array | Cities as on Wellfound's location pages, one per line or comma separated. Examples: `san-francisco`, `new-york, london`, `berlin`. With roles, every role is searched in every location; without roles, all roles in the location are listed. Ignored with Remote only. |
| `remoteOnly` | boolean | Search the remote jobs of each role (wellfound.com/role/r/<role>) instead of a location. Needs at least one role. Default: `false`. |
| `startUrls` | array | Pages copied from Wellfound: searches (`https://wellfound.com/role/l/software-engineer/san-francisco`, `/role/r/designer`, `/location/london`), a company's openings (`https://wellfound.com/company/agave-api/jobs`, all its jobs) or single jobs (`https://wellfound.com/jobs/3272257-software-engineer`, always with full details). One per line. |
| `maxItems` | integer | Stops each search (each role and location, each URL) after this many jobs. Wellfound lists up to 3 jobs per company, about 45 per page of 20 companies. Example: `500`. Default: `25`. |
| `includeDetails` | boolean | Also opens every job's page for the full description, benefits, address with coordinates, company industry and website. Charged per job with details, on top of the job price. Single job URLs always include them. Default: `false`. |

## Examples

**Software engineer jobs at San Francisco startups**: The first 100 software engineer jobs at startups in San Francisco on Wellfound, with company size and stage badges, salary and equity ranges and posted date. Change the role or the city.

```json
{
  "roles": [
    "software-engineer"
  ],
  "locations": [
    "san-francisco"
  ],
  "maxItems": 100
}
```

**Remote design and product jobs with full descriptions**: Remote product designer and product manager jobs at startups on Wellfound, 50 per role, with the full description, benefits, salary and equity. Change the roles or switch the details off.

```json
{
  "roles": [
    "product-designer",
    "product-manager"
  ],
  "remoteOnly": true,
  "maxItems": 50,
  "includeDetails": true
}
```

**Jobs from Wellfound search or company URLs**: Paste Wellfound role or location pages (wellfound.com/role/l/data-scientist/london), a company's /jobs page for all its openings, or single job links, and get up to 200 jobs per URL.

```json
{
  "startUrls": [
    "https://wellfound.com/role/l/data-scientist/london",
    "https://wellfound.com/company/agave-api/jobs"
  ],
  "maxItems": 200
}
```

## Output

One dataset item per result. Main fields: `title`, `companyName`, `locations`, `remote`, `compensation`, `jobType`, `postedAt`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `wellfound:<job id>` |
| `source` | string | Always `wellfound` |
| `jobId` | string | Wellfound job id |
| `url` | string | Job page |
| `title` | string | Job title |
| `roleTitle` | string | Wellfound's role category of the job |
| `roleCategory` | string | Role family (only for company URLs) |
| `jobType` | string | `full_time`, `part_time`, `contract` or `internship` |
| `locations` | array | Office locations |
| `remote` | boolean | Remote job |
| `remoteKind` | string | `onsite`, `remote` or `onsite_or_remote` when Wellfound says |
| `acceptedRemoteLocations` | array | Countries or regions a remote hire may live in |
| `compensation` | string | Salary and equity as Wellfound shows it |
| `salaryMin` | integer | Lowest yearly salary |
| `salaryMax` | integer | Highest yearly salary |
| `salaryCurrency` | string | Salary currency (ISO code) |
| `salaryPeriod` | string | Salary period: `year` |
| `equityMin` | number | Lowest equity offer in percent |
| `equityMax` | number | Highest equity offer in percent |
| `experienceMinYears` | number | Minimum years of experience |
| `experienceMaxYears` | integer | Maximum years of experience |
| `postedAt` | string | When the job went live (UTC ISO) |
| `atsSource` | string | Applicant tracking system the job comes from, when it is synced |
| `companyId` | string | Wellfound company id |
| `companyName` | string | Company name |
| `companySlug` | string | Company slug |
| `companyUrl` | string | Company profile on Wellfound |
| `companyWebsite` | string | Company website (company URLs and details add-on) |
| `companySize` | string | Employees range |
| `companyHighConcept` | string | One-line pitch |
| `companyLogo` | string | Logo image URL |
| `companyBadges` | array | Wellfound badges: stage, investors, growth, responsiveness |
| `companyIndustry` | string | Industry (details add-on) |
| `description` | string | Full job description as text (details add-on) |
| `benefits` | string | Benefits text (details add-on) |
| `address` | string | City, region, country of the job (details add-on) |
| `latitude` | number | Latitude (details add-on) |
| `longitude` | number | Longitude (details add-on) |
| `directApply` | boolean | Apply on Wellfound (details add-on) |
| `searchUrl` | string | The search page the job came from |
| `position` | integer | Position within that search |
| `scraped_at` | string | Scrape time (UTC ISO) |

## Price

Pay per result: $0.71 per 1,000 job postings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. One job enriched from its page: full description, benefits, address with coordinates, company industry and website. A job with details costs $1.71 per 1,000 in total.

Store page, reviews and full documentation: [Wellfound Jobs Scraper](https://apify.com/carabain-digital/wellfound-jobs?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Wellfound Jobs Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/wellfound-jobs/)
