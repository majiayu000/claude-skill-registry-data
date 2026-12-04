---
name: outreach
description: Find up to 3 people worth contacting about a queued job, from public pages, and write a short message to copy for each. Use when the user says /outreach, "who should I message about this job", "write a DM for this role", or wants to reach a hiring manager or recruiter directly. Nothing is sent.
model: claude-sonnet-5-5
effort: medium
---

# /outreach: who to contact about a job, and what to say

Run from the repo root:

```
npx jev outreach <job id> [<job id> ...] [--fresh]
```

For each job it prints up to 3 people, with their title, where they are
most reachable (X, LinkedIn or GitHub), a link, the public page that shows
them at the company, why them, a message to copy, a short LinkedIn
connection note, and a screenshot or link worth attaching. It also prints
what the search cost. A job id comes from `queue` or `log`.

## What to tell the person

- It needs `ANTHROPIC_API_KEY` in `.env`. The search runs on the Claude
  API's own web search, which Claude Code's login cannot do. Never read
  `.env` or ask for the key in chat. If the command says the key is missing,
  say where the line goes and stop.
- It never sends anything. The person copies a message and sends it.
- Fewer than 3 people is a correct answer. A person appears only if the
  search returned a page showing them at the company.
- A result is stored and reused. `--fresh` researches again.
- Up to 5 jobs per command, about $0.04 to $0.07 a job.
- The message says "I applied" only when the queue shows the application was
  sent. Everything it says about the person comes from `data/profile.json`:
  if a line is missing, add the fact with `/profile` and run `--fresh`.
