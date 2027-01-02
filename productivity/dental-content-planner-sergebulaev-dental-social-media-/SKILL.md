---
name: dental-content-planner
description: "Monthly social media content calendar for a dentist or dental practice: first-run interview (practice type, dentists, networks, voice) saved as memory, then a month of posts from the benefits calendar, Children's Dental Health Month, Dental Hygiene Month, the school year and 100+ dental post ideas, with network, format and the rule each post needs. Use for: what should I post this month, dental content plan. Not for one post (use dental-post-writer)."
license: MIT
---

# Dental Social Media Skills: content planner

A month of posts for one dental practice: what to post, when, on which
network, in which format, and where each idea comes from. The first run is a
short interview that fills the business memory; every later run plans from it.

## When to use

- "content calendar for my dental practice", "what should I post this month",
  "plan December", "social media plan for a dentist".
- First time with this bundle: it runs the interview first.
- Not for writing a single post (use `dental-post-writer`), and not for the
  countdown, observance posts or review replies (use `dental-benefits-countdown`).

## Memory

Memory is the first of these folders that exists: (1) `./dental-memory/` in
the current working folder; (2) `memory/` inside this bundle, only when it is a
git clone (`.git` next to it); (3) the plugin setting `memory_dir`, which reads
`${user_config.memory_dir}` here, or the `DENTAL_MEMORY_DIR` environment variable,
skipped when empty, still a literal `${...}`, or not an absolute path; (4)
`${CLAUDE_PLUGIN_DATA}/memory`, skipped when literal; (5) no disk: chat mode,
one file in the project, handed back when it changes. Never write under the
plugin's own folder. If nothing exists, offer to create `./dental-memory/`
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
4. The month file `dental-memory/plan-YYYY-MM.md` (same table) and new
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
4. **Data hooks.** From `../../references/sources.md`, list which feeds will
   produce posts this month and on which days. The countdown dates come from
   `dental-benefits-countdown` (`autopilot/trigger.py` with the profile's
   `benefits_deadline`; by default every 2 weeks from Oct 1 through
   November and every week in December for a Dec 31 deadline, the same
   shape before another deadline, unless the profile sets
   `countdown_offsets`); plan the slot, not the
   numbers. Never put a number in the plan that you have not computed or
   fetched: write "countdown, days left from the trigger", not a guessed count.
   Plans that do not run on the calendar year: ask the owner which plan-year
   ends matter to their patients before planning a second countdown.
5. **Evergreen.** Fill the rest from `../../references/post-ideas.md`, matched
   to the business's pillars and to what the owner said they want more of.
6. **Balance.** Mix pillars across the month (see cadence). No two
   promotional posts in a row. At least one post per week that is pure help.
7. **Compliance pre-check.** For each idea, note the rule it will need
   (`../../references/compliance.md`), so the writer is not surprised: the
   plan names it ("needs the provider statement", "no patient photo without a
   consent.md entry", "conditional plan-year wording").
8. **Write files**, show the table, end with `learned:`.

## The interview (first run only)

One message, numbered, skippable questions:

1. The practice name, the dentists' names as licensed (Dr. ..., DDS or DMD).
2. General practice, or a specialty recognized by the National Commission (which one)? This decides whether "specialist" may ever appear.
3. City, state and the ZIP codes you serve; the office phone and website.
4. Days the office is open, and closures you already know for the holidays.
5. Most of your patients' dental plans: calendar year (ends Dec 31) or another plan year? The countdown posts every 2 weeks from 3 months before the deadline (Oct 1 for Dec 31) and every week in the last month; want other days instead?
6. Who answers reviews offline (a name or a role, and a phone or email), for review replies.
7. Networks you use (Facebook, Instagram, Google Business Profile...) and how often you want to post.
8. Who you want to reach: families, kids and parents, adults putting off care, seniors, cosmetic patients.
9. Paste 2-3 posts or emails you wrote, so drafts sound like you.
10. Words or topics you never want in a post.


Write answers into `profile.md` and `voice.md`; anything skipped stays
`[confirm]`. Say in one line what each missing answer blocks.

## Cadence (default; the owner's choice wins)

| Network | Posts a week | Best for |
|---|---|---|
| Facebook | 3 | parents and families, benefits countdown, office news |
| Instagram | 2-3 | team, office, tips as checklist cards; no patient faces without consent |
| Google Business Profile | 1 | hours, holiday closures, the countdown |
| LinkedIn | 0-1 | hiring, referring dentists, community |
| Threads / X / Bluesky | 0-2 | quick tips, observance days |


## Pillars

- **Benefits and calendar** (Benefits Countdown, plan-year reminders, school and holiday dates): the reason to book now.
- **Education** (brushing, flossing, mouthguards, what a checkup includes, myths): saves and shares.
- **Team and office** (hygienists in October, staff spotlights with their yes, technology you really have): trust.
- **Community and proof** (school visits, your own facts from `facts.md`, consented stories only): calls.


## Hard rules

- Plans name sources, not numbers. A number appears only in the writer's post,
  after it was fetched.
- No idea that depends on a client, patient or member story without a line in
  `consent.md`.
- Dates are local to `timezone` in the profile; say the timezone in the table.
- Voice rules: `../../references/voice-rules.md` (no em dashes in any first line).

## Anti-patterns

- A calendar of "national days" that have nothing to do with the business.
- Filling every day: two strong posts beat five filler posts.
- "Post about insurance" without saying which date, which source and which day.
- A patient spotlight, testimonial or before and after in the plan with no
  `consent.md` entry behind it.
- Treatment promotions timed to the benefits deadline ("crown sale before
  Dec 31"): plan the checkup reminder, not the procedure.

## Resources

- `../../references/calendar.md`, `../../references/sources.md`,
  `../../references/post-ideas.md`, `../../references/compliance.md`
- `../../references/memory.md`, `../../references/precedence.md`

## Related skills

- `dental-post-writer`: writes, checks and drafts each post of the plan.
- `dental-benefits-countdown`: Benefits Countdown, the date-driven posts and
  HIPAA-safe review replies.

License: MIT.
