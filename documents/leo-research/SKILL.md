---
name: leo-research
description: Investigate a question against primary sources and save the findings as Markdown in the repo. Use to research a topic or gather docs or API facts.
---

# Research

**Adapted from:** MattPocock `research` (MIT, https://github.com/mattpocock/skills).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

Spin up a **background agent** to do the research, so you keep working while it reads.

**Subagent model:** see `leo-setup` (Subagent model).

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it under the `research` path from `.agents/leo.md` (default `docs/research/`). Tell the user the file path.
