---
name: quora-questions
description: "Scrape Quora questions and their answers from question URLs, no login or cookies: answer text, author and credential, upvotes, views, dates, topics, follower count and related questions. Optionally follow related questions. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/quora-questions. Use for tasks like: Quora answers for a question; Explore a topic through related Quora questions."
---

# Quora Scraper

Scrape Quora questions and their answers from question URLs, no login or cookies: answer text, author and credential, upvotes, views, dates, topics, follower count and related questions. Optionally follow related questions. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/quora-questions`](https://apify.com/carabain-digital/quora-questions?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,617 question or answers with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~quora-questions/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~quora-questions/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"questionUrls": ["https://www.quora.com/What-is-the-best-way-to-learn-Python"], "maxAnswersPerQuestion": 50, "maxItems": 60, "includeQuestions": true}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/quora-questions").call(run_input={'questionUrls': ['https://www.quora.com/What-is-the-best-way-to-learn-Python'], 'maxAnswersPerQuestion': 50, 'maxItems': 60, 'includeQuestions': True})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/quora-questions`.

## Input

| Field | Type | Description |
|---|---|---|
| `questionUrls` | array | One Quora question URL per line, e.g. `https://www.quora.com/What-is-the-best-way-to-learn-Python`. Answer URLs (`.../answer/Author-Name`), share links (`qr.ae/...`), mobile links, `/unanswered/` links and language subdomains (`es.quora.com`) work too. Search, topic, profile and Space pages need a Quora login and are not supported. Up to 500 per run. |
| `maxAnswersPerQuestion` | integer | How many answers to collect for each question, best first (Quora's default order). Example: `50`. Use `0` for the question rows only. Default: `20`. |
| `maxItems` | integer | Stop after this many rows in all (questions and answers together). Example: `500`. Default: `100`. |
| `includeQuestions` | boolean | Add one `question` row per question (answer count, followers, topics, related questions) before its answers. Switch off for answer rows only; each answer row still carries the question title and URL. Default: `true`. |
| `relatedDepth` | integer | `0` = only the URLs you give. `1` = also scrape the questions Quora lists as related to each (up to ~125 per question), `2` = and the ones related to those. Stops at Maximum rows. Use it to explore a topic from a seed question. Default: `0`. |

## Examples

**Quora answers for a question**: The best answers to a Quora question, with full text, author, credential, upvotes, views and date. Paste any question URL, set how many answers you want. Export to JSON, CSV or Excel.

```json
{
  "questionUrls": [
    "https://www.quora.com/What-is-the-best-way-to-learn-Python"
  ],
  "maxAnswersPerQuestion": 50,
  "maxItems": 60,
  "includeQuestions": true
}
```

**Explore a topic through related Quora questions**: Start from a seed question and follow Quora's related questions one level deep: question titles, answer counts, followers and the top answers. For market and content research. Export to JSON, CSV or Excel.

```json
{
  "questionUrls": [
    "https://www.quora.com/Why-is-Python-so-popular"
  ],
  "maxAnswersPerQuestion": 5,
  "maxItems": 120,
  "relatedDepth": 1
}
```

## Output

One dataset item per result. Main fields: `type`, `question_title`, `position`, `author`, `upvotes`, `views`, `created_at`, `text`, `url`.

| Field | Type | Description |
|---|---|---|
| `type` | string | `question` (one per question) or `answer` (one per answer) |
| `id` | string | Stable ID: `quora:q:` + question id, or `quora:a:` + answer id |
| `url` | string | Link to the question or the answer |
| `question_id` | integer | Quora's numeric question id |
| `question_title` | string | The question as asked |
| `question_url` | string | The question's URL |
| `position` | integer | Answer rank in Quora's default order (best first), starting at 1; null on question rows |
| `text` | string | The answer as plain text: one line per paragraph, lists marked `- ` and `1. `; null on question rows |
| `author` | string | Author's name (`Anonymous` for anonymous answers; AI answers: `Assistant`) |
| `author_url` | string | Author's profile URL |
| `author_credential` | string | The credential line under the author's name |
| `author_answer_count` | integer | How many answers the author has written in total |
| `author_total_views` | integer | Total views of the author's content |
| `upvotes` | integer | Upvotes of the answer |
| `views` | integer | Views of the answer |
| `shares` | integer | Shares of the answer |
| `comments` | integer | Comments on the answer |
| `created_at` | string | When the answer was written, UTC ISO 8601 |
| `updated_at` | string | When the answer was last edited (null when never) |
| `is_ai_answer` | boolean | True for Quora's own AI-generated answer |
| `answer_count` | integer | Question rows: number of answers Quora lists for the question |
| `follower_count` | integer | Question rows: how many people follow the question |
| `topics` | array | Question rows: the question's topics |
| `related_questions` | array | Question rows: related questions Quora links (`title`, `url`), up to ~125 |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.89 per 1,000 question or answers on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Quora Scraper](https://apify.com/carabain-digital/quora-questions?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Quora Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/quora-questions/)
