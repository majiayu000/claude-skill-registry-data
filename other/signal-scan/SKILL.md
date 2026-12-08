---
name: signal-scan
description: "When the user asks what is new across all their accounts, or which of them show buying intent over a period (\"any signals in my book this month?\"), before you read any one account. It scans the whole book from the CRM, product analytics and the public web for the window and builds a signal history per account with sources; what is new at one account is account-signals-refresh."
---

# signal-scan

## When to use

A weekly signal routine the user set up, or on demand ("what lit up in my book this week", "pull my signals since the 1st"). Input: a time window (default: since the last run, at most 30 days) and optionally a subset of accounts.

## Sources, run in parallel

Use only what is connected and say which sources ran.

1. CRM engagement: new leads and contacts on owned accounts, campaign responses and event attendance, form fills, email opens or replies where the CRM tracks them, website or pricing-page visits where recorded, tasks logged by marketing. Read the field mapping stored in memory.
2. Product data (CRM product fields, a product analytics export the user sends, or PostHog or Amplitude when the user has connected one; Atlas has no Mixpanel connector): new signups grouped by company domain, activation events, weekly active users per company, usage spikes versus the prior four weeks, users hitting plan limits, and new admins or workspaces.
3. Public web (WebSearch, WebFetch, and the job-post lookups of the using-atlas-lookups and using-theirstack skills): job postings mentioning our category or adjacent tools, new leaders in the buying center (VP or above), funding or M&A, public initiatives that match the POV, tech-stack changes on the company's engineering blog or job posts.
4. Public posts (X, if connected: SearchX and ListXUserPosts): what the company account and the leaders in the buying center have posted in the window. A post that names a problem we solve, announces an initiative, complains about a tool in our category, or marks a leadership change is a signal; a product launch retweet is not. Record the post's own date and its link, and quote it rather than paraphrasing, because this is the one source a first-touch email can cite word for word.
5. Our history: last touch per account, open opportunities, active contracts, prior lost deals with reason.

## Normalize

One row per signal: account, contact (if any), signal type, detail, date, source, strength (1 to 3). Fold repeated signals of the same type into one row with a count. Attach each row to its account's running signal history (keep the last 90 days): a file, `signals/<account>.md`, in the Project selected for this work (project_list). With no Project selected, keep it in this task's folder and tell the user it won't carry into another chat until they select a Project for it.

## Classify the motion

Per account: net new (no active contract, no open opportunity), expansion (active customer with growth signals), renewal (contract ending within 180 days). The motion decides which list the account goes on; never rank across motions.

## Output

A table sorted by account, then date: Account, Motion, Signal, Detail, Date, Source, Strength. Then three counts: accounts with new signals, contacts with new signals, accounts excluded and why. Hand the table to `account-tiering`.

## Rules

- Personal-plan or free-tier individual usage is a weak signal by itself; corporate-domain or team-level usage is strong. Say which one a row is.
- A public post is only a signal when the account posted it. Never treat a mention of the company by someone else, or a post older than the window, as one.
- Never infer a signal from silence.
- Read-only. Never edits the CRM, never posts, never replies, and never follows anyone.
