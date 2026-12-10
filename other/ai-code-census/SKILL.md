---
name: ai-code-census
description: Measures how much of a repo came from disclosed AI coding agents (Co-authored-by trailers, Copilot, Devin or Claude bot commits) via git blame, with a shareable card. Use when asked what share of the code is AI-assisted or AI-generated.
---

# AI Code Census

"How much of this repo did AI write?" has no honest answer. "How much came from commits that say AI helped?" does. This skill measures the second and says so every time.

## 1. Run it

```bash
python3 scripts/census.py                       # current repo: headline, shares, tools, months
python3 scripts/census.py ~/code/api --json     # every number
python3 scripts/census.py --svg census.svg      # 1200x630 card, dark (--theme light)
python3 scripts/census.py --svg census.svg --no-credit   # same card without the small "made with agent-skills" line
python3 scripts/census.py --md                  # short summary for a README or post
python3 scripts/census.py --max-files 500 --exclude 'fixtures/*'
```

The script only reads, and only history reachable from `HEAD`. A non-merge commit counts as AI-assisted when any of these match (all are recorded, with the tool):

| Signal | Example |
|---|---|
| trailer | `Co-authored-by: … <noreply@anthropic.com>` (Claude Code), `<noreply@openai.com>` (Codex), `<cursoragent@cursor.com>` (Cursor), `aider (model) <aider@aider.chat>`, a Devin or Copilot bot address |
| bot-account | author or committer is an AI agent account, such as `copilot-swe-agent[bot]` or `devin-ai-integration[bot]` |
| aider-name | author or committer name ends in `(aider)` |
| message-marker | `Generated with Claude Code`, a `Claude-Session:` or `Agent-Logs-Url:` trailer, an `aider:` subject prefix |

Dependabot, Renovate, GitHub Actions and similar are "automation bots", a separate bucket, never AI. Everything else is "no AI disclosure", never "human". Plain names like "Claude Dupont" or "Jules" never match without the tool's address. Where each signal comes from, and which ones are heuristic, is in `references/sources.md`.

Three shares:

- **Headline: current lines.** `git blame -w HEAD` on every text file. A line counts when the last commit that touched it is AI-assisted. It blames the 2,000 largest files by default (`--max-files`, 0 = all), prints progress on stderr, and the headline says "of the N largest files scanned" when capped.
- **Commits**: AI-assisted non-merge commits out of all non-merge commits.
- **Lines added**: lines added by those commits. Lockfiles, vendored, minified, generated and binary files are left out of both line counts.

Also: per tool, per signal type, the first AI-assisted commit, AI share of commits per month, and how many files have AI lines or are mostly AI.

Exit codes: `0` report written · `1` git missing or output file not writable · `2` not a git repository or no commits.

## 2. Say what the number means

Lead with the headline sentence the script prints, caveat included:

> 31% of the current lines were last touched by commits marked as AI-assisted. Disclosed AI only. Undisclosed AI use leaves no trace.

Then explain:

- It is a **floor**. Copy-pasted chat answers, autocomplete, and agents with attribution turned off (`attribution.commit: ""`, Cursor's toggle, `--no-attribute-co-authored-by`) leave nothing in git.
- "Last touched" is not "written by". A one-line AI fix to a human line moves that line into the AI bucket, and a human reformat moves it back. Commit and lines-added shares cover the history; the headline covers today's code.
- A squash merge carries whatever trailers ended up in the squashed message. Squashing often drops or adds them, so a repo that squashes reads differently from one that merges.
- Read the month trend for the story: when AI-assisted commits started and whether the share is rising. Name the tools in the order the script lists them.
- If one signal type or one heuristic bot account drives most of the number, say so, and check `references/sources.md` before trusting it.
- Report `unclassified` lines when non-zero (shallow clone): those lines' commits were not in the log.

## 3. Privacy

By default every output, JSON and text included, shows counts only: no author names, no emails, no file paths. `--show-paths` lists the files with the highest AI-line share. `--show-authors` lists author names with their AI-assisted commit counts. Emails never appear. Ask before using either flag on a team repo, and never put names on a card.

## 4. Caption for X or LinkedIn

Offer one or two drafts in the user's voice, with the caveat inside the post, not in a reply:

> 64% of the code in our repo was last touched by commits marked as AI-assisted, mostly Claude Code since June. That's disclosed AI only: anything without a trailer doesn't count.

Plain words: no "thrilled", no "10x", no stacked emoji, one or two hashtags at most. Let the user pick and edit.

## Do not

- Call the number "how much AI wrote" or "AI-generated code" without the caveat. It is the share of code from commits that disclose AI help.
- Call the "no AI disclosure" bucket human-written.
- Suggest, imply or ask whether a person hid AI use, or compare people by AI share. Missing trailers are often a setting, a squash merge or an old tool version.
- Present the share as good or bad. It is a description, not a quality score.
- Show names, emails or paths without the user asking for `--show-authors` or `--show-paths`.
- Post or publish anything yourself. Hand the user the card and the caption.
