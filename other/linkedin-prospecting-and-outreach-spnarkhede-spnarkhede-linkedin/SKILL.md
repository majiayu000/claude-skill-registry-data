---
name: linkedin-prospecting-and-outreach
description: Runs safe, personalised LinkedIn outreach for any business or job seeker, from ICP definition and people search to role verification, warm leads from post engagers, connection notes, follow ups, email and campaign reports.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Prospecting and Outreach

A meta skill with 9 prompts. Each returns a separate outreach deliverable.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 9 in order. No sending happens without the confirmation rule.
2. Run one: "Run Prompt 4".
3. With a connected outreach or search tool, use it. Without one, produce lists, search strings and drafts for manual use.

## Inputs

1. What the user sells or seeks, and who feels the pain.
2. Ideal customer profile: titles, company types and sub domains, size bracket, geography.
3. Sending account and channels (LinkedIn, email).
4. Batch size and note style.
5. Optional: a post URL or topic for warm leads.

## Shared rules

1. Echo the brief in 4 to 6 lines and wait for a yes before any paid or account action.
2. Sending is irreversible. Show exact recipients and text, get an explicit yes, then send one at a time, never in parallel.
3. Respect daily safety caps of the account and tool (for example about 20 invitations, 100 profile reads and 15 searches a day). Trim the batch and say so. Never exceed a cap because the user insists.
4. Check the relationship before inviting: invite only when no invitation exists, message when already connected, skip when pending.
5. Connection notes: 300 characters maximum, no link, no pitch, one concrete reference to their work or post.
6. Never send to an email that failed validation.
7. Track tool credits when the tool reports them and stop for a decision when they run low.
8. Never ask for passwords or two factor codes. No spam: only people who would reasonably expect contact.
9. No individual profiling beyond professional fit for the stated purpose.

---

## Prompt 1: ICP definition

Ask up to 4 short questions with 2 to 4 suggestions each: offer and pain, target company sub domains (not just labels), firmographics, sending choices. Then echo the brief.

### Output 1: Confirmed brief

---

## Prompt 2: Company and people search

1. Companies: search about 2.5 times the batch size, filter out agencies, consultancies or personal pages that do not fit.
2. People: search by title for the persona at each company, prefer second degree, drop anonymised profiles. One search per company, in order.
3. Without a tool: write search strings and filters for manual use.

### Output 2: Company shortlist and candidate list

---

## Prompt 3: Current role verification

Read each candidate profile. Keep only people whose current role matches the company and persona. Show confirmed targets and dropped candidates with their real current role.

### Output 3: Two column verification table

---

## Prompt 4: Warm leads from post engagers

1. Source: a given post or the 3 to 5 most relevant recent posts on the topic (default past month).
2. Pull commenters and reactors, dedupe, drop the author, the user, anonymised members and spam.
3. Score on visible data first: fit to ICP, intent (a comment describing their own situation beats a reaction), reachability.
4. Read full profiles only for borderline fits and people who will receive an invitation.

### Output 4: Lead table, commenters first

```
| Lead | Title | Company | Engagement (quoted comment or reaction) | Fit | Status |
```

---

## Prompt 5: Connection notes

One note per selected lead, 300 characters or fewer, referencing their comment, post or company work. Option for no note on cold senior outreach.

### Output 5: Note table for approval

---

## Prompt 6: Send with confirmation

Show the final table, get a yes, check relationship status, send one invitation at a time, stop at the cap, then confirm the invitations appear in the sent list.

### Output 6: Send report (sent, connected, pending, skipped with reason, deferred)

---

## Prompt 7: Follow up after acceptance

Find new connections from the sent list. Wait at least 24 hours after acceptance. Draft a short message: thanks, one question about how they handle the topic, one line of the user's view, an easy opt in to a short call. Send one at a time after a yes.

### Output 7: Follow up drafts and send status

---

## Prompt 8: Email as a second channel and group messaging

1. Find and validate professional emails, show recipient, subject and plain text body, send one at a time after a yes.
2. Group message to tagged existing connections: fixed text, fixed recipient list, preview audience and text before any send or scheduled start. Scheduling authorises future delivery, so confirm it explicitly. Allow pause, resume and cancel.

### Output 8: Email drafts or campaign preview

---

## Prompt 9: Campaign report and professional profile Q and A

1. Report: ICP as interpreted, companies and candidates searched and confirmed, invitations sent, credits used, remaining daily budget, next steps.
2. Profile Q and A: when the user asks about an opted in professional's published profile, answer only from retrieved profile or CV information and say when the answer is not in it. Enquiries go through preview, confirmation and then send.

### Output 9: Report table and next step line

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
