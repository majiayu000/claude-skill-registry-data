---
name: magnet
description: Makes an open source repository contributor-friendly from end to end. Audits the repo with a Contributor-Readiness score, then runs the right steps in order - docs and templates, contributor bots, a backlog of good first issues, a contributor-facing README, open source programs (GSSoC, Hacktoberfest, SWoC, GSoC and 50 more), PR review at scale, retention and launch. Use when someone asks how to get more contributors or stars, make a repo beginner-friendly or "contributor friendly", prepare for Hacktoberfest/GSSoC/GSoC or any open source program, or says their project has no contributors. Routes to the magnet-* skills for each step.
license: MIT
metadata:
  author: Priyanshu Doshi
  repo: https://github.com/Priyanshu-byte-coder/contributor-magnet
---

# Contributor Magnet

Contributors don't arrive because a repo is good. They arrive because it is **findable**, **easy to start**, and **answers them fast**, and they stay because they are **seen**. Every step here serves one of those four.

Each skill encodes what works in practice for repos running hundreds of contributors, including the failure modes: hoarded issues, AI-slop floods, review backlogs and the silence after a program ends.

## The skills

| Step | Skill | Does |
|---|---|---|
| 1 | `magnet-audit` | Scores the repo out of 100 and lists the biggest wins first |
| 2 | `magnet-setup` | CONTRIBUTING, issue forms, PR template, labels, code of conduct, security policy, devcontainer |
| 3 | `magnet-bots` | GitHub Actions for claiming, idle claims, welcomes, thanks, labels, duplicates, stale |
| 4 | `magnet-issues` | Turns the codebase into a backlog of specific, claimable issues |
| 5 | `magnet-readme` | The contributor half of the README: why build here, first PR in 15 minutes, wall of contributors |
| 6 | `magnet-programs` | Picks and prepares open source programs so there's never a dead season |
| 7 | `magnet-launch` | Gets the repo found: topics, listings, launch posts, perks |
| ongoing | `magnet-review` | Weekly: the PR queue, slop filtering, kind fast reviews, merge chains |
| ongoing | `magnet-retain` | Monthly: shoutouts, contributor ladder, seasons |

## Run it

1. **Audit first.** Run `magnet-audit` on the repo. Read the report to the user: score, the three biggest wins, and anything surprising (hoarded issues, look-alike labels, slow first responses). If the user only asked a narrow question (just labels, just a program), answer that with the matching skill and skip the rest.
2. **Agree on the plan.** Propose the steps that move the score most, in the order above, with what each will add. Ask about the decisions that are theirs:
   - Review capacity: how many PRs a week can they really review? This sets the claim cap, the number of issues to open, and which programs to join. A flood they can't review hurts more than no contributors.
   - AI policy: allowed, allowed with disclosure, or not allowed.
   - Programs: which season they're in and whether they want one (see `magnet-programs`).
   - Anything already in place that must stay (existing bots, label schemes, templates).
   Wait for answers before writing files, unless the user said to just do it.
3. **Set up, in order.** `magnet-setup` → `magnet-bots` → `magnet-issues` → `magnet-readme`. Each one adapts to what exists: never overwrite a maintainer's CONTRIBUTING or workflows wholesale; merge what's missing into them.
4. **Re-audit** and show the before/after score and card. The card (`card.svg`) is made for sharing; offer the badge for the README.
5. **Grow.** `magnet-programs` for the next program window and `magnet-launch` for discovery.
6. **Keep it running.** Suggest a weekly `magnet-review` pass and a monthly `magnet-retain` pass. If the agent supports scheduled runs, offer to schedule them.

## Ground rules

- **Changes go through a branch and a PR** unless the user says otherwise. Workflows only run once merged to the default branch; say so.
- **Nothing public without a yes.** Creating issues, labels, comments or posts is visible to everyone. Show a dry run first (every script has one) and wait for approval.
- **Match the project's voice.** Bot messages, issues and docs should sound like the maintainer: short, warm, specific. No emoji walls, no "🚀 Exciting!" filler.
- **Capacity beats volume.** If the maintainer can review 5 PRs a week, set up for 5, not 50.
- **No dark patterns.** Never gate PRs on starring the repo, never fake activity, never promise mentorship or review times the maintainer can't keep.
