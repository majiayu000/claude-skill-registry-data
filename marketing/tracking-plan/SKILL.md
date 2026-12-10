---
name: tracking-plan
description: Write a marketing and product tracking plan before launch - the business questions to answer, the funnel stages, an event dictionary with names, properties and owners, UTM conventions, conversion definitions, and a QA checklist - so the numbers kpi-review reads later can be trusted. Use when the user says "tracking plan", "event tracking", "what should we track", "set up analytics", "GA4 events", "conversion tracking", "UTM naming", "attribution setup", "our data is a mess", "we can't tell which channel works", or "instrument the funnel". For reading the numbers once they exist, see kpi-review. For deciding what to test, see growth-experiment.
metadata:
  grounded_in:
    - "Lean Analytics - Croll & Yoskovitz"
    - "Google Analytics 4 - recommended events"
  reads:
    - knowledge/markets/positioning.md
    - knowledge/icp/personas.md
    - knowledge/kpis.md
  writes:
    - output/tracking-plan/
---

# tracking-plan

Most analytics problems are naming problems made months earlier. Two people track the same action as `signup` and `Sign Up Completed`, nobody owns the UTM sheet, and a "conversion" means three different things in three dashboards. By the time someone asks which channel works, the data cannot answer.

This skill works backwards: from the decisions the team must make, to the few metrics that inform them, to the smallest set of events that produce those metrics. Anything that does not serve a decision is not tracked yet.

## Method

| Part | Question it answers | Grounded in |
|---|---|---|
| Business questions | What decision will this data change? | Croll & Yoskovitz: a good metric changes behaviour; vanity metrics do not |
| One metric that matters | Which number matters most at this stage? | Croll & Yoskovitz: the stage model (empathy, stickiness, virality, revenue, scale) and one metric per stage |
| Funnel | Which steps sit between first touch and revenue? | Croll & Yoskovitz: the business-model funnels (SaaS, marketplace, media, e-commerce) |
| Event dictionary | What exactly fires, with what properties? | GA4 recommended events: use the standard names where one exists |
| Campaign tagging | Where did the visit come from? | GA4 campaign parameters (utm_source, utm_medium, utm_campaign, utm_content, utm_term) |
| Conversions | Which events count as success, once? | GA4 key events: mark only the events that represent business outcomes |
| QA | Does it fire, once, with the right values? | Standard release practice: test in a debug view before shipping |

Source for event names, checked 09-12-2026: https://support.google.com/analytics/answer/9267735. If the user is on another tool (Segment, Mixpanel, Amplitude, PostHog), keep the same plan and map names to that tool's conventions.

## Process

1. **Load context.** Read `knowledge/kpis.md`, `knowledge/markets/positioning.md` and `knowledge/icp/personas.md`. If `kpis.md` is missing, the plan starts with step 2 and writes nothing about targets.

2. **List the decisions.** Ask for 3-7 decisions the team will make in the next two quarters ("which channel gets next quarter's budget", "is the trial too short"). Each becomes a business question. If the user cannot name one, stop: a tracking plan with no decision behind it tracks everything and answers nothing.

3. **Name the stage and the one metric.** Using the Lean Analytics stages, state which stage the business is in and the one metric that matters now. Say why, from the user's facts.

4. **Draw the funnel** for the business model: first touch, visit, lead or signup, activation, paid, retained, referred. Use the user's real steps, not a generic list. Mark which steps happen in marketing tools, the product, and billing.

5. **Write the event dictionary.** For each funnel step, the event that marks it. Use GA4 recommended names where they fit (`sign_up`, `login`, `generate_lead`, `purchase`, `begin_checkout`, `share`). Otherwise `object_action` in snake_case (`trial_started`, `invite_sent`). One name per action, forever.

6. **Define properties.** For each event, only the properties a business question needs: plan, source, value and currency, method. Never personal data in event properties (email, name, phone).

7. **Set the UTM convention.** Lowercase, hyphens, a fixed list of allowed `utm_medium` values, and one owner of the sheet.

8. **Define conversions.** Mark which events are key events (conversions). Usually 2-4. Each has a written definition and a count rule (once per user, or every time).

9. **Write the QA checklist** and the owner of each event.

10. **Save** and list what cannot be tracked with the current stack.

## Naming rules

| Rule | Good | Bad |
|---|---|---|
| snake_case, object_action | `trial_started` | `Trial Started`, `startTrial` |
| Use the platform's recommended name if one exists | `sign_up` | `user_registered` |
| Past tense of something that happened | `invite_sent` | `send_invite_click` |
| No values in the name | `plan_selected` with `plan: pro` | `pro_plan_selected` |
| No personal data in properties | `method: google` | `email: a@b.com` |

## UTM convention

| Parameter | Rule | Example |
|---|---|---|
| utm_source | Where: the site or sender, lowercase | `linkedin`, `newsletter`, `partner-acme` |
| utm_medium | How: one of a fixed list | `paid-social`, `email`, `referral`, `organic-social`, `cpc`, `partner` |
| utm_campaign | Which campaign, matches the campaign brief name | `q1-launch-reporting` |
| utm_content | Which creative or link | `video-a`, `footer-link` |
| utm_term | Paid keyword only | `project-tracker` |

Never tag internal links with UTMs: it overwrites the real source of the session.

## Thresholds

| Situation | Call |
|---|---|
| More than 30 custom events for a company under 50 people | Too many; cut to what the decisions need |
| More than 5 conversions defined | Too many; the dashboard will not say what success is |
| An event with no owner | Not shippable |
| An event no business question uses | Cut it, or park it in "later" |
| Two names for one action in existing data | P0 fix: pick one, migrate, document |

## Output format

```markdown
# Tracking plan: [product or site]

**Date:** DD-MM-YYYY
**Stack:** [analytics, tag manager, CRM, billing]
**Stage and one metric that matters:** [stage] - [metric], because [reason]
**Context files:** [loaded | MISSING]

## Decisions this plan serves
| # | Decision | Business question | Metric |
|---|---|---|---|

## Funnel
| Step | Event | Where it fires | Tool |
|---|---|---|---|

## Event dictionary
| Event | Trigger (exact moment) | Properties | Key event? | Owner |
|---|---|---|---|---|

## UTM convention
[table, plus the allowed utm_medium list and the sheet owner]

## Conversion definitions
| Conversion | Definition | Count rule | Value |
|---|---|---|---|

## QA checklist

## Cannot track with current stack
```

## QA checklist

- [ ] Every event fires once per action in the debug view, not twice
- [ ] Property values match the dictionary exactly (case, spelling)
- [ ] Key events appear as conversions in the analytics tool
- [ ] A test visit with UTMs shows the right source and medium
- [ ] No personal data in any event or URL parameter
- [ ] Consent banner state is respected where the law requires it

## What this skill cannot know

- Your consent and privacy obligations by country. Legal owns that; the plan flags where it applies.
- Whether your developers can ship it this sprint.
- How your analytics tool attributes across devices or after cookie loss. Attribution in any tool is a model, not a fact.
- Your current data quality, unless the user shares an export.

## Rules

- Never invent a target or baseline. Use `[NEEDS INPUT: ...]`.
- Never put personal data in event names, properties or URLs.
- One name per action. If old data uses another name, write the migration, do not add a second name.
- Attribution claims say which model they use (last click, data-driven, first touch). Never "this channel drove X" without the model.

## Quality checklist

- [ ] Every event traces to a business question
- [ ] Recommended platform names used where they exist
- [ ] Every event has a trigger, properties and an owner
- [ ] 2-4 conversions, each defined with a count rule
- [ ] UTM convention has a fixed medium list and an owner
- [ ] QA checklist included

## Save

Save to `output/tracking-plan/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/kpi-review` to read the numbers this plan produces
- `/growth-experiment` once the funnel is measured and you want to test a step
- `/launch-plan` so the tracking is live before T-0, not after
- `/campaign-brief` for the campaign names that feed utm_campaign
- `/activation-flow` for the activation events inside the product
