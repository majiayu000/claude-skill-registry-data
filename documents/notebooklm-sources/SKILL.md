---
name: notebooklm-sources
description: Turn research, notes and documents into a set of sources built for NotebookLM (also called Gemini Notebook). It writes one focused Markdown source per topic, plus an overview, a glossary and the links to add, ready for the user to add to a notebook. Use when the user asks to prepare, structure or research something for NotebookLM, to build a notebook, or to turn material into NotebookLM sources.
---

# NotebookLM sources

This skill builds the sources for one notebook. Personal NotebookLM has no API, so the skill writes the files and the user adds them. Templates and prompts are in `reference.md`, next to this file.

## 1. Pin down the notebook

- **Purpose:** the questions the notebook must answer, and for whom. If the request doesn't say, ask once.
- **Name:** short and kebab-case. The folder is `~/NotebookLM/<name>/`.
  - If the folder exists, add to it or update it.
  - Say which files change. Never overwrite silently.
- **Output:** local Markdown files by default. When the user asks, also make Google Docs in Drive.

## 2. Data check, before gathering anything

NotebookLM is an outside service (Google).

- **Customer or employer material: stop and ask.** That covers client files, anything from a client's or employer's folder, and names listed in `~/.agent-harness.names`. Such material goes only into a NotebookLM workspace the employer has approved.
- **Never include** secrets, keys, credentials, or other people's personal data.
- **Other people's content** (articles, papers, videos): don't paste it whole into a source.
  - Put the link in `sources-to-add.md`, because NotebookLM imports websites and YouTube links itself.
  - Write your own notes about it, with the link.

## 3. Gather

- **Material the user gives:** files, folders, links and notes.
- **Web research when asked:**
  - prefer primary sources;
  - keep the link for every fact;
  - record when it was checked.

## 4. Write the sources

**One source per coherent topic.** NotebookLM cites by source, so focused sources give sharper answers and citations.

- **Naming:** files are `NN-topic.md`, numbered in reading order.
- **Header:** every source starts with the block in `reference.md`: title, summary, date, origin and key terms.
- **Structure:** H1 to H3 headings, short paragraphs, real Markdown tables, and quotes marked as quotes with their source.
- **Self-contained:**
  - no "see above" across files;
  - acronyms defined on first use;
  - facts keep their link or file reference inline.
- **Size:**
  - The official limit is 500,000 words or 200 MB per source. Keep each source under about 15,000 words, and split by subtopic beyond that. Short is fine for a small topic; never pad.
  - Third-party guides give 50 sources per notebook on the free plan and about 300 on Google AI Pro. Above 50, say so and suggest splitting the notebook.

**Helper files** (templates in `reference.md`):
- `00-overview.md`: the purpose, the questions, one line per source, what's not covered, and open questions.
- `01-glossary.md`: terms, acronyms and names, each with a one-line definition.
- `sources-to-add.md`: links to add directly in NotebookLM (websites, YouTube, Google Docs). This file is for the user, not a source.

## 5. Check

- Every source has its header, and no source runs far past 15,000 words.
- Every fact has a link or file reference.
- If `~/.agent-harness.names` exists, run the check below. Like the guard, it skips blank and `#` comment lines, drops CRLF endings and leading and trailing spaces, and prints file names only, never the names themselves. Any hit: stop and ask the user.
  ```sh
  grep -vE '^[[:space:]]*(#|$)' ~/.agent-harness.names | tr -d '\r' | sed 's/^[[:space:]]*//; s/[[:space:]]*$//' | grep -i -l -F -f - ~/NotebookLM/<name>/*.md
  ```

## 6. Deliver

- **Local:** `~/NotebookLM/<name>/`, holding the sources and a `README.md` with the upload steps and the suggested prompts from `reference.md`.
- **Google Docs, when asked:**
  - Make one Doc per source, in a Drive folder named `NotebookLM - <name>`, with the Google Drive connector.
  - In NotebookLM, use Add source, then Google Drive.
  - After editing a Doc, re-add or sync it in NotebookLM.
- **Report:**
  - the number of sources and the total words;
  - the folder;
  - the links to add;
  - anything left out by the data check.
