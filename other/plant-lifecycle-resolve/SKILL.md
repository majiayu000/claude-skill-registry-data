---
name: plant-lifecycle-resolve
description: "Establishes a Kamerplanter plant's lifecycle — annual, biennial or perennial, its sowing, bloom and harvest windows, dormancy and frost sensitivity — where the species record does not state it outright, by inferring from the phase assignment, the growing periods and the garden's frost dates before falling back to cited research. Use when a recipe must judge whether a plant is on schedule, when overwintering or lifting is due, or whether a sowing window has passed. States the botanical and the cultivated cycle separately and marks every unverified value rather than guessing it."
---

# Resolve a plant's lifecycle

`cycle_type` **is not a field.** Measured 2026-08-07, `mcp__kamerplanter__get_species_info` returns no explicit annual/biennial/perennial value on either species probed. The cycle is inferred — and every inference here is a claim, not a lookup.

Read-only throughout. Tools are on the `kamerplanter` MCP server as `mcp__kamerplanter__<tool>`. Companion to `species-baseline-verify`, which checks the same record's plausibility; both are governed by one spec and share its evidence rule.

## The evidence rule

**No botanical value may be asserted from recall.** Read it from the record and label it, or research it and cite it. Three independent, non-quoting sources before anything counts as *established*; source ranking, the four confidence levels, and the rule that only *established* licenses a change are all in `species-baseline-verify` — apply them identically here rather than restating them.

Where a value cannot be established, mark it as missing and say what would settle it. **Never fill a window with a plausible month.**

## Input

- **species_key**, required, and the **tenant**.
- **site_key**, optional: the garden's site, from the caller, a garden context block that names exactly one, or the record of the given plant.
- **plant_key**, optional: a plant of this species. Steps 1 and 3 read one plant; without it, report both as `not run (no plant given)` and start at step 2. Never pick a plant yourself.

## Resolution order

Steps 2 and 4 can settle the question; steps 1 and 3 support or contradict, and both run whenever a plant was given. Skip step 4 only when step 2 settled the botanical cycle as well as the cultivated one.

### 1. The instance's own assignment (needs a plant)

The plant's `current_phase` from `mcp__kamerplanter__get_plant`, matched against `mcp__kamerplanter__list_phase_definitions` (29 definitions measured).

**A plant assigned `dormancy` supports perennial and settles nothing.** A biennial also rests over winter, and a phase can be assigned wrongly. Any other phase says nothing about the cycle. `active_growth` at 180 days and `dormancy` at 120 carry `typical_duration_days`, `stress_tolerance` and `watering_interval_days`; a phase whose `phase_started_at` plus `typical_duration_days` lies before the date of the observation being judged reframes "not flowering yet" from normal to notable.

Carry the phase as support for, or a contradiction to, what step 2 or 4 establishes, and name a contradiction as a finding.

### 2. Growing periods and month fields

From `mcp__kamerplanter__get_species_info`, called with `tenant`:

| Pattern | Indicates |
|---------|-----------|
| Sowing and harvest inside one calendar year | Cultivated as an annual. The botanical cycle stays open, since leek and onion show the same months: go to step 4 |
| Bloom window in the year after sowing | Biennial |
| Bloom and harvest recurring over several years in the record | Perennial |

Read `growing_periods[]` before the top-level months. Measured, `Allium porrum` carries two periods — summer and winter leek — each with its own `direct_sow_months` and `harvest_months`; the top-level fields are their union and are too wide to reason with.

### 3. Overwintering profile (needs a plant)

`mcp__kamerplanter__list_overwintering_profiles` returns per plant: `hardiness_zone_min`, `hardiness_rating`, `winter_action` with `winter_action_month`, `spring_action` with `spring_action_month`, plus `auto_generated`, `user_overridden` and `derived_path`.

**An `auto_generated: true` profile with `user_overridden: false` is a derivation, not an observation.** It inherits any error in the species baseline it came from, so it corroborates and never establishes. A `user_overridden: true` profile is an observation and outranks the species record.

### 4. Researched, under the three-source rule

Only where the record is silent or self-contradictory. Resolve the accepted scientific name against POWO/WCVP or GBIF first — a wrong name makes every subsequent source the wrong plant.

Research per plant: life form; germination and sowing windows, including whether the species is started indoors or direct-sown and any stratification or vernalisation requirement; bloom window; harvest window; dormancy and overwintering method; frost sensitivity.

## Anchor timing to the garden, not to a rule of thumb

Call `mcp__kamerplanter__get_sowing_calendar` with `tenant`, the record's `scientific_name` as `query`, and the `site_key` when one is known. An unnarrowed call is refused, and a `species_key` as `query` finds nothing and raises no error. When `species-baseline-verify` already read the dates in this run, use those.

It returns `frost.last_frost_date`, `frost.first_frost_date` and `frost.eisheilige_date`, plus per-species bars. **With a `site_key`, a date is the garden's unless a label applies; name the site.** Judge each date on its own:

- `generic default, not the garden's`, with no evidence level: read without a `site_key`, or marked as filled by the response (`last_frost_source: default`, `eisheilige_assumed: true`). Missing: the `site_key`, or the site's own date when one was passed.
- `possibly a server default`, still used, as site data, with the label named as uncertainty: the response lacks that field, and the last frost is 05-01 or the Eisheilige date 05-15, which the server fills in when the site stores none. Missing: whether the site stores it.

A `null` gets no label. Call none of these dates observed or measured in the garden: a stored one can be the typical date of its hardiness zone.

Carry the label into every window anchored to the date.

`eisheilige_date` answers the mid-May frost question, and a sowing or planting-out recommendation is checked against it rather than against a remembered date. When `first_frost_date` is `null`, every autumn claim (lifting tubers, bringing containers in, last harvest) is unanchored, and saying so is the answer. Do not substitute a date.

`sowing_indoor_weeks_before_last_frost` is counted back from `last_frost_date`; a direct-sowing window is counted forward from it.

## State both cycles

**Name the botanical cycle and the cultivated one separately whenever they differ.** Onion and leek are botanically biennial and grown as annual vegetables. Recording only one answers half the questions asked of it wrongly — "will it flower this year" and "when do I harvest" have different answers from the same plant.

This is the most common divergence in an edible catalogue and the reason the value cannot simply be copied out of a botanical reference.

## Report

State, per resolved value: the value, which step established it, the confidence, and the sources where researched. List separately:

- values read from the record
- values inferred, naming the inference
- values researched, with sources and confidence
- values that could not be established, naming what would settle each

Close with the resolved cycle — botanical and cultivated where they differ — and the windows anchored to the frost dates, naming the site and each date's label, if any.

## Hard rules

- **Never** invent a month, a window, or a cycle type. Establish it or mark it missing.
- **Never** treat an `auto_generated` overwintering profile as independent evidence.
- **Never** call `mcp__kamerplanter__get_sowing_calendar` without a name as `query`, and **never** call a labelled frost date the garden's.
- **Never** substitute a date for a `null` `first_frost_date`; report the autumn half as unanchored.
- **Never** judge against the union of `growing_periods[]` when more than one exists.
- **Never** collapse the botanical and cultivated cycle into one value where they differ.
- **Never** call a tool that changes state. Forbidden by name: `mcp__kamerplanter__confirm_care_task`, `mcp__kamerplanter__add_plant_diary_entry`, `mcp__kamerplanter__archive_plant`, `mcp__kamerplanter__set_plant_location`, `mcp__kamerplanter__create_site`, `mcp__kamerplanter__claim_diary_analysis`, `mcp__kamerplanter__submit_diary_analysis`, `mcp__kamerplanter__transition_plant_phase`, `mcp__kamerplanter__assign_species_phase_sequence`, `mcp__kamerplanter__assign_nutrient_plan`, `mcp__kamerplanter__record_feeding_event`, `mcp__kamerplanter__create_inspection`, `mcp__kamerplanter__clone_nutrient_plan`, `mcp__kamerplanter__set_nutrient_plan_phase_targets`, `mcp__kamerplanter__create_substrate_mix`, `mcp__kamerplanter__set_plant_substrate`, `mcp__kamerplanter__create_location`, `mcp__kamerplanter__create_plant`, `mcp__kamerplanter__create_planting_run`, `mcp__kamerplanter__create_succession_plan`, `mcp__kamerplanter__generate_succession_runs`.
- Report an absent tool as an explicit step result naming the tool. Never substitute another.

Governed by `spec/process/species-baseline-verification/en.md`.

## Gotchas

- Of the forbidden tools listed under Hard rules, two sit closest to this skill's own subject: `transition_plant_phase` repairs a wrong phase, and `assign_species_phase_sequence` carries no tenant and rewrites the resolved sequence in every garden. Resolving is reading.
