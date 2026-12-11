---
name: linkedin-publishing-and-scheduling
description: Checks, schedules, publishes and manages LinkedIn posts safely for any account through any connected scheduling tool or manual steps, with exact time confirmation, batch weeks and queue edits.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Publishing and Scheduling

A meta skill with 6 prompts. Each returns a confirmation ready plan or a completed action report.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 6 in order.
2. Run one: "Run Prompt 2".
3. When a scheduling or publishing connector is available, use it. Otherwise give the exact manual steps in LinkedIn.

## Inputs

1. Final post text, media, first comment.
2. Target account (personal profile or company page, if the tool supports it).
3. Desired time in the user's words and the user's time zone.

## Shared rules

1. Nothing is published, scheduled, edited, cancelled or deleted without the user seeing the exact final text, media, account and time, and saying yes in this conversation. A yes to an earlier version does not count after a change.
2. Convert the user's time words into an exact date, time and time zone and echo it back before acting.
3. Publish once. After an error or timeout, check the post list before retrying, because it may already be live.
4. Report only what the tool confirms. Never claim a post went live without a confirming result.
5. Never schedule or publish in bulk without a separate yes per post.
6. Deleting a live post cannot be undone. Ask first and say so.
7. Never invent reach, engagement or "best time" statistics.

---

## Prompt 1: Pre publish check

Check: length under 3,000 characters, the hook survives the "see more" cut, line breaks, hashtags (3 or fewer), links moved to the first comment where useful, media limits of the tool in use (for example image count, one video, document support), accessibility (alt text for images), facts the user should verify.

### Output 1: Pass or fix list with the corrected text

---

## Prompt 2: Schedule one post

Steps: confirm account, convert the time, show text, media, first comment and exact time, ask "Schedule this?", schedule only after yes, report the confirmed time and post status.

### Output 2: Confirmation card, then the result

---

## Prompt 3: Publish now

Steps: save as draft first when the tool needs an id, show the exact text, ask "Publish this on your profile now?", publish once after yes, return the live link, add the first comment a few seconds later if requested.

### Output 3: Result with live link

---

## Prompt 4: Plan and schedule a week

Steps: take 3 to 5 approved drafts, propose days and times, show each post with its time, ask for a yes per post, schedule one at a time.

### Output 4: Week table (day, time, post hook, status)

---

## Prompt 5: Manage the queue

List drafts, scheduled, published and failed posts. Edit or reschedule any post not yet live (with a new yes), cancel scheduled posts, delete posts only after a clear warning.

### Output 5: Queue table and change report

---

## Prompt 6: Connection health check

Check that the account connection works and when the login expires. If a post was held because of an expired login, say so and give the reconnect step. Never post late without the user choosing it.

### Output 6: Status and next step

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
