---
name: wiki
license: Apache-2.0
compatibility: Searches and reads the wiki through Upkeep's wiki_search and wiki_page operations, or the notes vault's wiki/ folder; files entries through Upkeep's wiki_add operation, from the `upkeep` Code Mode namespace or `upkeep mcp`.
description: Look up, add to and refresh the wiki of what's known about each repository (its layout, architecture, conventions, tooling and quirks) and the outside sources it uses (libraries, platforms, specs, design systems, tools, devices), and the decisions made on them. Use before researching a repository or an outside source, after learning something lasting about one or settling a decision on one, after a change that leaves a repository's wiki page out of date, or when asked what is known or was decided about either.
---

# Wiki

Lineage: Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), and [Astro-Han/karpathy-llm-wiki](https://github.com/Astro-Han/karpathy-llm-wiki), which packages it as a skill.

The wiki lives in the `wiki/` folder of the notes vault, and Upkeep's dashboard reads it at `wiki/`. Its `README.md` sets the format: a page per repository (`repos/<owner>/<name>`) and per outside source (`sources/<slug>`), topic pages under either, gaps marked `> [!TODO]`, an `index.md` listing every page and an append-only `log.md`. Only Upkeep writes it: its `wiki` job files what's sent, and its `wiki-survey` job writes a repository's pages from its code, so the pages, index and log stay in step.

## Read first

Before researching a repository or an outside source, search the wiki with Upkeep's `wiki_search` operation (words, each matched as a prefix; add `"meaning": true` to ask a question in plain words when the server has QMD set up), then read a page in full with `wiki_page` by its path. Without the `upkeep` Code Mode namespace, read `wiki/index.md` and the pages it points to in the notes vault. A repository's page says what it is, how it's laid out and fits together, what it uses, its conventions, tooling, quirks and decisions, and the commit it was last surveyed at (`surveyed`). A source page says what the source says now, what changed and when, and what was decided, with links. A repository's page lists the sources that touch it. Start from what's there, check the links when the page's `checked` date is old, and treat a recorded decision as standing unless the source has changed since.

## File what you learn

Send entries with Upkeep's `wiki_add` operation, from the `upkeep` Code Mode namespace, or `upkeep mcp` without one, as `{ "entries": [...] }`. Send everything one piece of work found in one call, once you have it all, rather than one call per finding: Upkeep files the entries sent together in one run, side by side, where separate calls can be split between runs and mixed with others. In a run Upkeep started, whose prompt asks for it, end the summary with a fenced `wiki` block holding a JSON array of entries instead; Upkeep files them with the run. Don't edit `wiki/` yourself.

Each entry has:

- `about`: the source's name, such as `WCAG 2.2`, or the repository's `owner/name` for a fact about its own code.
- `text`: one finding in plain words: what it says or what changed, and why it matters to the repositories it touches.
- `links`: where you learned it.
- `repos`: the repositories it touches, as `owner/name`.
- `instructions` (optional): a head start for the filing agent, such as where in the code to look.

File something lasting that the next agent would otherwise research again: what a source says that a repository depends on, a quirk, a change in one, the answer to a page's `[!TODO]` gap, or a decision made on one, with its choices, the pick, why and the Inbox thread it was settled in. Keep one finding per entry.

Leave out what the page already says, anything only about the current run, and private values such as tokens or private repository details. The wiki holds facts and decisions, never how agents should work: that belongs in skills and `AGENTS.md`.

`wiki_entries` shows whether an entry was filed, and in which commit.

## Ask for a survey

An entry carries one finding. When a change leaves a repository's page out of date as a whole, ask Upkeep to survey the repository again instead: its agent reads the code, docs, commits and pull requests, rewrites the repository's pages and the pages of the sources it uses, and leaves gaps for what it can't find.

Queue one with Upkeep's `run` operation, `{ "job": "wiki-survey", "repo": "<owner/name>", "instructions": "<head start>" }`, or `upkeep run wiki-survey --repo <owner/name> --instructions "<head start>"`, once the change has landed on the default branch. The instructions say what changed and where to begin; the survey still reads the whole repository around them. Queue one when:

- the change reshapes the repository: a package or module added, removed or split, a new process or storage, or a different way of building, releasing or deploying it;
- it adds, drops or replaces something the repository is built on, such as a library, platform or tool;
- the repository has no page in the wiki yet, or its page is far behind the code (its `surveyed` commit is old and much has landed since).

Don't queue one for a small fix, a dependency bump or a change the page doesn't describe: a survey is a long agent session, and Upkeep runs none on a schedule, so it only runs when someone asks. For one finding, send an entry instead; `instructions` on `wiki_add` gives the filing agent the same kind of head start. A repository has to be tracked for `wiki-survey`; when Upkeep refuses one that isn't, say so rather than tracking it yourself.
