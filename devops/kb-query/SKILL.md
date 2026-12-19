---
name: kb-query
description: Search the knowledge base and the LLM wiki for the answer to a question or for the guide to a piece of work (auth, deploy, mobile, payments, infrastructure, state of a project) and answer citing the files. Use before designing or reimplementing something infrastructural, or when the user asks what we already know about a topic.
---

# kb-query

Replace `<KB_DIR>` and `<WIKI_DIR>` below with your folders (the same ones as in your global `AGENTS.md`).

1. Read `<WIKI_DIR>/wiki/index.md` and pick the relevant pages (`projects/`, `concepts/`,
   `decisions/`, `lessons/`).
2. Search the stable KB with a text search (`rg -i "<keywords>"`) in `<KB_DIR>/patterns/`,
   `<KB_DIR>/project-memories/` and any guide folder you keep there.
3. Read only the relevant files, not the whole archive.
4. Answer citing every source as `[source: <relative path>]`. If sources disagree, the stable KB
   wins over the wiki for rules, the wiki wins over the KB for the state of projects, and the
   instructions of the current project win over both.
5. If the answer is not there, say so explicitly. Do not invent one.

The KB and the wiki are read-only: do not modify them.
