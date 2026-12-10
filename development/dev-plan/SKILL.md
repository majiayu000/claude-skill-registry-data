---
name: dev-plan
license: MIT
description: >-
  Build the week on dev.to - which posts to write, which title formula and tag
  stack each one uses, when to publish, and when to come back and reply. Reads
  the post log and the learned weights so the plan is built on your own results
  instead of defaults.
---

# dev-plan

`/dev-post` prints `post at: Tuesday 9:00am ET (from your plan)` and there is
no plan. This builds it. Run it weekly, before drafting anything.

## Before you plan

Read these, in this order:

1. `~/.claude/devto/log.md` - what was already published, and its metrics.
2. The `dev-post` skill's `title-formulas.json` - `formulas[].weight`, `uses`,
   `wins`. It sits in that skill's folder, next to `SKILL.md`.
3. The same folder's `tag-suggestions.json` - `broad`/`niche` tags and `max`.
4. The `dev-profile` skill's `rubric.json` if the user is also growing their
   profile.

If fewer than 10 posts are audited, every weight is still 1.0. Say so
plainly - the plan is then built on defaults, not on evidence. Do not present
defaults as findings.

## What the platform rewards

Only plan against mechanics that are real:

- **Reactions dominate.** The score adds `public_reactions_count * 300` and
  `comments_count * 3`, times a reputation modifier. A post optimised purely
  for discussion will lose to one that earns reactions. Plan accordingly.
- **Max 4 tags**, and fewer is allowed. `MAX_TAG_LIST_SIZE = 4` rejects more
  than four; it does not require four.
- **At most one flare tag.** 13 exist: `ama`, `anonymous`, `challenge`,
  `discuss`, `explainlikeimfive`, `healthydebate`, `help`, `jokes`, `news`,
  `showdev`, `techtalks`, `todayilearned`, `watercooler`. `#help` gets its own
  feed that prioritises posts under 12h old with 5 or fewer comments. `#discuss`
  can earn Top Discussion of the Week. It is a distribution slot, not a keyword.
- **Do not repeat a formula or tag stack two posts in a row.** The log records
  both; check it.
- **Metadata is not a lever** beyond `description:` - dev.to generates the
  slug, canonical and og:image itself. Do not spend a slot on "SEO work".

## The shape

Plan **1 to 3 posts** for the week. Three good posts beat seven thin ones, and
the person has to be available to reply.

```
WEEK OF 2027-01-11
basis:     12 audited posts (weights learned 2026-12-02)
cadence:   2 posts

slot 1  Tue 09:00  formula #12 Comparison  "X vs Y" (weight 1.3, 3 wins)
        angle:   the cost you actually paid, with a number
        tags:    javascript, webdev, tutorial            (3 of 4)
        flare:   #discuss
        reply:   Tue 12:00 - 13:00, first hour matters most

slot 2  Thu 09:00  formula #5 War Story        (weight 1.1, 1 win)
        angle:   the outage and what the postmortem missed
        tags:    programming, career, discuss            (3 of 4, no flare)
        flare:   none - #discuss already used this week
        reply:   Thu 12:00 - 13:00

skipped:  #1 Numbered Listicle (weight 0.7 - 0 wins in 4 tries)
          4th tag on slot 1 (dilutes nothing, adds nothing)
```

## The loop

**1. Ask two questions** before proposing anything: what did the user actually
work on this week, and how many hours can they give to writing? A plan that
ignores both is fiction.

**2. Pick formulas by weight, then by fit.** Highest weight wins only if the
user has the substance for it. A comparison post needs two things they have
genuinely compared. Never invent the substance to fit the formula.

**3. Assign tags.** Start from highest-weight `broad`, then one `niche` for
specificity. Stop at 3 unless the fourth earns its place. Never exceed 4.

**4. Assign at most one flare tag per post, across the week.** Two flare tags
on one post is a wasted slot; two `#discuss` posts in a week compete with each
other.

**5. Pick a time the user can be present.** The feed is global and not
timezone-gated, so there is no universal best hour - schedule the post when
the author can answer comments for the first hour. Say that instead of
inventing a peak time.

**6. Print the block.** Then stop. `/dev-post` writes the posts; this skill
only decides what they are.

## Rules that make the difference

- **One idea per slot.** If an angle needs two posts, it is two slots or it is
  cut off at the second idea.
- **Plan the reply window, not just the publish time.** A post published into
  silence stays silent.
- **Demote honestly.** A formula with `uses >= 3` and `wins == 0` is evidence,
  not bad luck. Stop scheduling it.
- **Never schedule a post the user has no first-hand material for.** The
  formula is a container; the substance has to exist.
- **Skip the week rather than pad it.** "Nothing worth posting" is a valid
  plan and better than a listicle nobody needed.

## Example

```
/dev-plan
```

```
WEEK OF 2027-01-11
basis:     0 audited posts - all weights are 1.0, so this is defaults, not evidence
cadence:   1 post

slot 1  Tue 09:00  formula #2 How To  (weight 1.0, untested)
        angle:   what you built this week, with the number it moved
        tags:    javascript, webdev               (2 of 4)
        flare:   #help
        reply:   Wed morning

Nothing else scheduled: no second thing you actually did this week.
```

## Skipped (ponytail)

- No content calendar file. The block is the calendar; re-running the skill is
  cheaper than maintaining state.
- No best-time analysis. No verified per-timezone data exists to base it on.
- No auto-scheduling. dev.to has no scheduling API for articles.
