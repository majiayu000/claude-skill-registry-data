---
name: repo-tier-list
description: Ranks every public repo of a user or org into an S to F tier list image, scored on README, license, CI, tests, recent pushes and stars. Use when asked for a repo tier list, to rank or tier their GitHub repos, or which projects are S tier.
---

# Repo Tier List

Every public repo, ranked S to F on one image. Funny enough to post, honest enough to act on. Every tier comes from the script's score, never from a vibe.

## 1. Get a token if one is at hand

Without a token GitHub allows 60 requests an hour, which checks README, CI and tests for about 50 repos. If `GITHUB_TOKEN` is not set and `gh auth status` shows the gh CLI is logged in, ask the user first: "Can I use your gh token for this run? It only makes read-only calls to public endpoints." Only on a yes, run with it for that one command and don't store or print it:

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/tier_list.py <user> --svg tiers.svg
```

On a no, or without gh, run without a token. The image footer will say how many repos were fully checked.

## 2. Run it

```bash
python3 scripts/tier_list.py <user-or-org>                       # text table + cheapest moves
python3 scripts/tier_list.py <user> --svg tiers.svg              # 1200x675 image, dark
python3 scripts/tier_list.py <user> --svg tiers.svg --theme light --no-credit
python3 scripts/tier_list.py <user> --json                       # every signal, score and reason
python3 scripts/tier_list.py <user> --md                         # table for a README or post
python3 scripts/tier_list.py <user> --include-forks --include-archived
python3 scripts/tier_list.py --local ~/code                      # local clones, no network
```

Forks and archived repos are left out by default. Only public endpoints are called and private repos are never fetched, so the names on the image are already public.

README, CI and tests come from one recursive git-tree call per repo. The script reads `X-RateLimit-Remaining` from the repo listing, keeps 5 requests spare, and spends the rest on the top repos by stars, then last push. Without a token that is about 54 repos per hour; with `GITHUB_TOKEN` (or `GH_TOKEN`) it is every repo. Repos past the budget, empty repos and repos whose tree failed are marked "(partial)". Their unknown README, CI and tests each count at the rate seen in the fully checked repos: if 60% of checked repos have tests, an unchecked repo gets 60% of the tests points. That way unchecked repos are neither favoured nor punished. With no repo checked, these three signals are left out instead. The image footer says how many were fully checked. Tell the user which signals were skipped and that a token fills them in.

`--local DIR` scores DIR itself if it is a git repo, otherwise each git repo directly inside it. Description, stars, homepage and topics only exist on GitHub, so local mode scores README, license, CI, tests and last commit.

Exit codes: `0` written · `1` GitHub unreachable or rate limited before the repo list loaded, or the SVG path is not writable · `2` unknown user or org, no repos left after filters, or no git repos in `--local DIR`.

## 3. The formula (say it when asked "why is my repo a C?")

Points out of 100: README 20, tests 15, pushed in the last 90 days 15, description 10, license 10, CI 10, stars 10, homepage or Pages 5, topics 5. Stars are log-scaled and full at 100, so a tidy zero-star repo still makes S (90). A signal that could not be checked counts at the checked repos' rate (see above), or leaves the denominator when nothing was checked. It never counts as missing. Cut-offs: S 85, A 70, B 55, C 40, D 25, F below. This is a heuristic about repo hygiene, not about code quality or the person; say so if anyone treats it as a verdict. The weights live in `WEIGHTS` in the script, and `references/sources.md` lists the endpoints and limits.

## 4. Show the image

Open the SVG for the user. Then give the tier counts and two or three lines of commentary tied to real reasons from the output: "4 repos in F, and 3 of them are just missing a README." Playful, never mean: joke about the repos, not the person, and name something good (the S tier, the most starred repo) before anything else.

## 5. The 3 cheapest moves

The output ends with up to three repos that move up a tier for the least effort, cheapest first and ties broken by stars, e.g. "add a LICENSE and a description to `parser` (B to A)". Present those, each with the exact files or settings to touch. Offer to draft the missing README with `readme-glow-up` or a LICENSE file, but don't push anything.

## 6. Caption for X or LinkedIn

One or two short drafts in the user's voice, built on one number from the output:

> Ranked all 23 of my public repos. 2 S tier, 6 F tier, and 5 of those F's are just missing a README. Fixing that this weekend.

Plain: no "thrilled to share", no "journey", no stacked emoji, one hashtag at most. Let the user pick and edit. For an SVG-hostile platform (X, LinkedIn), convert to PNG first, e.g. `rsvg-convert tiers.svg -o tiers.png`.

## Do not

- Tier repos by hand or change a tier the script gave. Change the input (flags, token), not the result.
- Call a repo bad because it has few stars, or rank people. It's their repos' paperwork being scored.
- Use the gh token without asking, save or echo it, fetch private repos, use the token for anything but these public reads, or post anything yourself.
- Run it on someone else's account for a dunk. Suggest they run it on their own, or on friends who agreed.
