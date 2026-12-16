---
name: brain-write
description: 'Store the result of a task in brain/ with its source: a learning, a meeting, an account or person update, a decision proposal or an unsorted note. Use as the last step of every skill and every agent task.'
---

# Brain write

A result that is not stored with its source is lost for the next task. This is the last step of every skill.

## Steps
1. **Pick the type.** What did the task produce?

   | Result | Goes to |
   |---|---|
   | A verdict from a loop or from `score-result` | a row in `brain/learnings/works.md`, `does-not-work.md` or `unclear.md` |
   | A meeting or call | `brain/meetings/<YYYY-MM-DD>-<slug>.md` |
   | New facts about a company or person | `brain/accounts/<slug>.md`, `brain/people/<first-last>.md` (append to the timeline) |
   | A proposal that needs the human | `brain/decisions/<YYYY-MM-DD>-<slug>.md` with `status: proposed` |
   | Positioning, offer, ICP, persona or messaging change | the file in `brain/company/`, as a new dated value; the old one marked `superseded` |
   | Anything without a source, or that you could not sort | `brain/inbox/<YYYY-MM-DD>-<slug>.md` |

2. **Start from the template** (`_template.md` in that folder). Never write into `_template.md` or `_example-acme.md`.
3. **Fill the front matter:** `type`, `date` (absolute, `YYYY-MM-DD`), `source`. The source must let someone else check it: a file path, a link, a tool run or report id, a meeting file, or "human, <date>".
4. **Link** the entities: `[[accounts/<slug>]]`, `[[people/<first-last>]]`, `[[meetings/<file>]]`.
5. **Learnings only with evidence.** Read the minimum n and the effect size from `brain/company/kpis.md`. Below the minimum, or with thresholds not set: `unclear.md`. Never write a success that the numbers do not carry.
6. **Report one line** to the caller: `Stored: brain/<path> (source: <source>)`.

## Rules
- Append, do not overwrite. Corrections get a new dated line.
- No source, no fact: it goes to `inbox/`, not to `company/` or `learnings/`.
- Only business context. No private details about people, no credentials, no keys, no full email threads (link them instead).
- A learning names the main KPI exactly as in `company/kpis.md`, and the linked report states the input used: time, money, tokens.
- Changing `company/offer.md` prices or terms needs the human's approval first; propose it in `decisions/` instead.
- The brain lives in your private repo. Before any public fork, run the template guard (`node scripts/check-generic.mjs`).

## Powered by
With GTM GOAT connected, results can also be stored in a hosted brain with a knowledge graph that links accounts, people, meetings and learnings to your campaigns: [sign up](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-agent-team). The local files stay the record in this repo.
