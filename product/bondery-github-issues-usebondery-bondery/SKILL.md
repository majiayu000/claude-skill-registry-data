---
name: bondery-github-issues
description: >
  GitHub bugs and feature requests from the issue form through Plane and the
  release, until the production version is live. Use when triaging a GitHub
  issue, replying to a bug or feature request, creating a Plane card from an
  issue, linking a release candidate or production version, closing a GitHub
  issue, or running the issue follow-up script.
metadata:
  version: "1.0.0"
  namespace: bondery
---

# Bondery GitHub issues

Route public bug and feature reports from the GitHub issue form through triage, Plane MAIN, release candidates, and production ship. Public comments use [bondery-support-replies](../bondery-support-replies/SKILL.md). This skill adds version paragraphs and pipeline rules only.

## When to use

- Triage a new or updated GitHub issue on the Bondery repo
- Draft a public comment (ack, needs info, duplicate, decline, RC, production, already shipped)
- Create or update a Plane MAIN card sourced from a GitHub issue
- Close or keep open an issue with the correct GitHub close reason
- Run or review output from the issue follow-up script at RC or production ship
- Map issue form "Where" answers to Plane Surface labels

## When not to use

- Security vulnerabilities (private report at https://usebondery.com/security)
- General questions (mailto `team@usebondery.com` via issue picker contact link)
- Marketing copy, UI strings, changelog prose, transactional email
- Public ROADMAP cards for bugs (bugs never get a ROADMAP card)
- Posting without operator approval (see non-negotiables)

## Non-negotiables

1. **Show the exact comment text and ask the operator whether that text may be posted.** One yes covers that text only. Do not post, close, or reopen until they say yes.
2. **The follow-up script defaults to a dry run.** `--post` is not permission. Ask with the printed text in the question. Pass `--post --issue N` only after yes for that issue.
3. **Public sentences use [bondery-support-replies](../bondery-support-replies/SKILL.md)** (name, no recap, sign-off Sveetya, feedback invite). This skill adds the version paragraph only.
4. **No Plane id and no Plane URL on GitHub.**
5. **A Plane MAIN card only when the work is accepted.** Source: Users. State Inbox. Link the public issue URL in the description. Title `[Bug]` or `[Feature]` plus an outcome. Do not rewrite the GitHub title. See [bondery-pm](../bondery-pm/SKILL.md).
6. **Close as `completed` only when the live production version resolved it, or when that version already shipped.** Close as `not_planned` for a duplicate or a decline. Leave `❓ needs info` and accepted work open.
7. **Pull requests that fully resolve an issue use `Refs #N` in the commit message.** Do not use `Fixes`, `Closes`, or `Resolves`. Those close the issue at merge.
8. **An RC comment names `vX.Y.Z-rc.N` and does not tell a self-hoster to upgrade.** RC is not a self-host channel.
9. **No invented ship date.**
10. **Do not backfill a missed RC comment as a stack of comments.** The production comment still names the version, the changelog, and the pull request.

## Decision tree

| Task                                                                                                                                              | Read                                                                       |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Triage states, labels, Plane Surface map, close reasons, `Refs #N`, RC vs production, stage HTML marker, reopen after merge, MAIN release handoff | [references/pipeline.md](references/pipeline.md)                           |
| Full comment letters the operator can approve                                                                                                     | [references/comments.md](references/comments.md)                           |
| Issue form purpose and template paths                                                                                                             | [references/forms.md](references/forms.md)                                 |
| Founder voice, greeting, feedback invite, anti-slop                                                                                               | [../bondery-support-replies/SKILL.md](../bondery-support-replies/SKILL.md) |
| MAIN card fields, Inbox, Source and Surface labels                                                                                                | [../bondery-pm/SKILL.md](../bondery-pm/SKILL.md)                           |
| Release operator runbook, tags, deploy gates                                                                                                      | [../bondery-release/SKILL.md](../bondery-release/SKILL.md)                 |
| Changelog URL target and user-outcome prose                                                                                                       | [../bondery-changelog/SKILL.md](../bondery-changelog/SKILL.md)             |
| Public ROADMAP card (opt-in only; not for bugs)                                                                                                   | [../bondery-roadmap/SKILL.md](../bondery-roadmap/SKILL.md)                 |

Full index: [references/README.md](references/README.md).

## Issue follow-up script

The script lives at `.agents/skills/bondery-github-issues/scripts/issue-follow-up.mjs`.

Default behavior prints the comment and the planned action. It does not write to GitHub. `--post` without `--issue` must fail and write nothing.

```bash
node .agents/skills/bondery-github-issues/scripts/issue-follow-up.mjs --stage rc --version 1.9.0-rc.1
node .agents/skills/bondery-github-issues/scripts/issue-follow-up.mjs --stage production --version 1.9.0
node .agents/skills/bondery-github-issues/scripts/issue-follow-up.mjs --stage production --version 1.9.0 --post --issue 12
```

After the operator approves the printed text for issue 12, you may add `--post --issue 12`. RC and production dry runs help batch-review comments before ship.

## Pipeline overview

Do not paste the full state machine here. Read [references/pipeline.md](references/pipeline.md) before you triage, comment, close, or move Plane cards.

High level:

- **Needs info** → one question, label `❓ needs info`, no Plane card, stay open.
- **Duplicate** or **decline** → label if duplicate, comment, close `not_planned`, no Plane card.
- **Already shipped** → production-style comment, close `completed`, no new Plane card unless one already exists for tracking.
- **Accepted** → ack comment, Plane MAIN Inbox card, stay open through RC and production.
- **RC** → comment the RC tag, stay open.
- **Production** → comment version and changelog, close `completed`, hand off MAIN card per release handoff.

## Pre-ship checklist (GitHub issue action)

- [ ] Exact comment text shown; operator said yes before post, close, or reopen
- [ ] Voice matches [bondery-support-replies](../bondery-support-replies/SKILL.md); version paragraph from [references/comments.md](references/comments.md) when applicable
- [ ] No Plane id or Plane URL in the GitHub comment
- [ ] Close reason matches pipeline (`completed` vs `not_planned`); accepted and needs-info issues stay open until rules say close
- [ ] MAIN card only for accepted work: Source Users, Inbox, issue URL in description, `[Bug]` or `[Feature]` outcome title without rewriting GitHub title
- [ ] Surface label on MAIN card matches form "Where" map in [references/pipeline.md](references/pipeline.md)
- [ ] PR commits use `Refs #N`, not `Fixes` / `Closes` / `Resolves`
- [ ] RC comment names `vX.Y.Z-rc.N` only; no self-host upgrade instructions for RC
- [ ] Production comment includes changelog link `https://usebondery.com/docs/changelog/X.Y.Z`, self-host update doc when relevant, and stage HTML marker
- [ ] No invented ship date; no stacked backfill RC comments
- [ ] Production comment posted → MAIN card Release queue → Released per [../bondery-pm/references/release-handoff.md](../bondery-pm/references/release-handoff.md)
- [ ] ROADMAP card only when [bondery-roadmap](../bondery-roadmap/SKILL.md) opt-in rules pass (not for bugs)
- [ ] Script: dry run reviewed; `--post --issue N` only after yes for that issue
