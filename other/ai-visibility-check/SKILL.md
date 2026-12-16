---
name: ai-visibility-check
description: 'Measure whether AI assistants name us for the questions of the target audience, and who we lose against.'
---

# AI visibility check

> First `brain-read` (context). Last `brain-write` (result with source).

Recommended tool: `ai-search-skills` (`locagoi/ai-search-skills`, `/ai-visibility`). The steps below are the manual fallback.

## Steps
1. Load the question set from `firma/ki-fragen.md` (keep it stable).
2. Ask every question to every assistant with web search.
3. For each answer, record: named yes/no, position, competitors named, sources cited.
4. Analyze: mention rate per assistant and overall, trend against the previous run.
5. Mark failures of an assistant as a failure.
6. Send the result to `seo-luecken`.

Measurement runs cost money: frequency and scope only within the approved budget.
