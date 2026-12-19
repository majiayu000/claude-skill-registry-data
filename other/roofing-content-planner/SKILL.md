---
name: roofing-content-planner
description: "Monthly social media content calendar for a roofing contractor or roofer: first-run interview (license, service area, NWS counties, networks, voice) saved as memory, then a month of posts from storm season, hurricane and hail season dates, the roofing calendar and 100+ post ideas, with network, format and the rule each post needs. Use for: what should I post this month, roofing content plan. Not for one post (use roofing-post-writer)."
license: MIT
---

# Roofing Social Media Skills: content planner

A month of posts for one roofing business: what to post, when, on which
network, in which format, and where each idea comes from. The first run is a
short interview that fills the business memory; every later run plans from it.

## When to use

- "content calendar for my roofing business", "what should I post this month",
  "plan December", "social media plan for a roofing contractor".
- First time with this bundle: it runs the interview first.
- Not for writing a single post (use `roofing-post-writer`), and not for the
  data-triggered post of the day (use `roofing-storm-watch`).

## Memory

Memory is the first of these folders that exists: (1) `./roofing-memory/` in
the current working folder; (2) `memory/` inside this bundle, only when it is a
git clone (`.git` next to it); (3) the plugin setting `memory_dir`, which reads
`${user_config.memory_dir}` here, or the `ROOFING_MEMORY_DIR` environment variable,
skipped when empty, still a literal `${...}`, or not an absolute path; (4)
`${CLAUDE_PLUGIN_DATA}/memory`, skipped when literal; (5) no disk: chat mode,
one file in the project, handed back when it changes. Never write under the
plugin's own folder. If nothing exists, offer to create `./roofing-memory/`
from `memory.example/`. Start every task by printing `memory: <absolute path>`.
Full rules: `../../references/memory.md`.

## Input

- The month (default: next month) and the networks (default: `profile.md`).
- How many posts a week (default: the cadence table below).
- Anything already booked: events, launches, closures, promotions.

## Output

1. One line: `memory: <path>`.
2. A table, one row per post: date (local), network(s), pillar, idea, source
   (feed, calendar date, or the owner's own news), format, card kind or photo.
3. Under it, the three posts that matter most this month, with a first line.
4. The month file `roofing-memory/plan-YYYY-MM.md` (same table) and new
   ideas appended to `ideas.md` as `proposed`.
5. One closing line: `learned: ...`.

## Steps

1. **Memory.** Resolve the folder and print it. If `profile.md` is still the
   template, run the interview (below) and stop after writing the answers,
   unless the owner also asked for the plan in the same message.
2. **Rules and lessons.** Read `rules.md`, `lessons.md` (candidates are soft
   preferences, promoted rules are hard), `ideas.md` (do not repeat a
   `declined` idea; do not reuse an idea `used` in the last 90 days).
3. **Dated hooks.** From `../../references/calendar.md`, take the month's
   dates that fit this business (state and audience from the profile).
4. **Data hooks.** Storms cannot be scheduled. From `../../references/sources.md`
   and the state's season (hail season in the Plains in spring, hurricane
   season June 1 to November 30 on the Gulf and Atlantic coasts, winter storms
   in the north), reserve open "Storm Watch" slots and say that
   `roofing-storm-watch` (or the autopilot) fills them when NOAA reports hail
   or the NWS issues a warning in the service area. Never put a hail size,
   a date of a storm or a count in the plan: write "hail post if reported",
   not a guessed storm. When the month has no storm, the slot becomes an
   evergreen safety or education post.
5. **Evergreen.** Fill the rest from `../../references/post-ideas.md`, matched
   to the business's pillars and to what the owner said they want more of.
   For a Florida business skip ideas marked "(not for Florida: 489.147)".
6. **Balance.** Mix pillars across the month (see cadence). No two
   promotional posts in a row. At least one post per week that is pure help.
7. **Compliance pre-check.** For each idea, note the rule it will need
   (`../../references/compliance.md`), so the writer is not surprised: the
   plan names it ("needs the license line", "no homeowner photo without
   consent", "education only, no claim offer").
8. **Write files**, show the table, end with `learned:`.

## The interview (first run only)

One message, numbered, skippable questions:

1. Your business name and your license or registration line exactly as your state wants it in ads (CSLB License #..., CCC..., OK...). If your state does not license roofers, say so.
2. State, city and ZIP codes you work in.
3. Your service area for storm posts: your shop address or a center point, and how many miles you travel for a job.
4. The NWS codes for your area: county codes (OKC143 for Tulsa County) for thunderstorm and tornado warnings, and forecast zone codes (OKZ060) for winter storm, wind and hurricane warnings. Not sure? Name the counties; the skill looks both up from your shop's location (api.weather.gov/points).
5. The smallest hail that is worth a post for you (default 1.00 inch, quarter size).
6. Do you do insurance-claim work? (yes/no)
7. Networks you use (Facebook, Instagram, Nextdoor, Google Business Profile, LinkedIn...) and how often you want to post.
8. What you want to be known for: repairs, replacements, metal, commercial, gutters, inspections.
9. Paste 2-3 posts or emails you wrote, so drafts sound like you.
10. Words or topics you never want in a post.


Write answers into `profile.md` and `voice.md`; anything skipped stays
`[confirm]`. Say in one line what each missing answer blocks.

## Cadence (default; the owner's choice wins)

| Network | Posts a week | Best for |
|---|---|---|
| Facebook | 3 | homeowners, local groups, storm posts |
| Instagram | 2-3 | job photos with consent, the hail checklist card, reels of crews at work |
| Google Business Profile | 1 | the same storm or job post, pasted by hand (Publora does not post there) |
| Nextdoor | 1 | neighborhood storm safety (by hand; Publora does not post there) |
| LinkedIn | 1 | commercial roofing, property managers, hiring |


## Pillars

- **Storms and safety** (Storm Watch, hurricane and hail season): the reason neighbors follow you.
- **Education** (roof parts, shingles vs metal, maintenance, how insurance works in general terms): saves and shares.
- **Jobs and people** (before and after with consent, crews, local work, hiring): trust.
- **Proof and process** (inspections, estimates, warranties with terms, your own facts from `facts.md`): calls.


## Hard rules

- Plans name sources, not numbers. A number appears only in the writer's post,
  after it was fetched.
- No idea that depends on a client, patient or member story without a line in
  `consent.md`.
- Dates are local to `timezone` in the profile; say the timezone in the table.
- Voice rules: `../../references/voice-rules.md` (no em dashes in any first line).

## Anti-patterns

- A calendar of "national days" that have nothing to do with the business.
- A "storm special" or a promotion timed to a storm: it reads as storm
  chasing and invites the deductible and claim rules.
- Insurance-claim posts that do more than educate. In FL skip claim topics
  entirely (no claim or payout wording passes there; ideas marked "not for
  Florida" are left out of a Florida plan).
- Filling every day: two strong posts beat five filler posts.
- "Post about storms" without saying which source fills it.

## Resources

- `../../references/calendar.md`, `../../references/sources.md`,
  `../../references/post-ideas.md`, `../../references/compliance.md`
- `../../references/memory.md`, `../../references/precedence.md`

## Related skills

- `roofing-post-writer`: writes, checks and drafts each post of the plan.
- `roofing-storm-watch`: Storm Watch, the data-triggered post.

License: MIT.
