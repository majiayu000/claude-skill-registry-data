---
name: site-analysis
description: "Builds the site profile for one Kamerplanter garden: seven parameters (light and exposure, area and container volume, soil and substrate, climate and season, water availability, environmental constraints, existing observations), each reported known or unknown with its value, source, retrieval time and evidence level. Use when crops are about to be judged against a site, before selecting or planning anything, or when asked what is and is not known about where something would grow. Light, area, volume and water have no source for a site in the measured catalog and are known only when the caller supplies them; it never infers them from a site's name or type."
---

# Analyse a site

Turns what is known about a garden's site into a profile that says, parameter by parameter, what is known, what is unknown and where each value came from. It judges no crop: matching candidates to the profile is `crop-selection`. It recommends nothing, reads no photo and writes nothing.

The garden's own fields come from `garden-context`; the context of one plant is `plant-context-collect`. The weight a claim carries is `decision-policy`'s. Every tool below is on the `kamerplanter` MCP server and is addressed as `mcp__kamerplanter__<tool>`. All of them are read-only.

## Input

- **The garden context block** returned by `garden-context`, with the tenant already resolved. Without it, stop and say `garden-context` must run first; this skill does not re-collect the garden.
- **Site facts from the caller**, each optional: light and exposure, available area or container volume, water availability, environmental constraints, the garden's hardiness zone. They are taken verbatim and marked source `caller`.
- **A species** to narrow the sowing calendar with (step 3), taken from the caller's candidates or from the garden's own plants: a name, or a `species_key`.
- **A year**, optional: the season the caller plans. Without it, the calendar answers for the current year.
- **A site_key**, optional: the site the caller chose. Without it, the sites come from the garden context block (step 3).

## Procedure

### 1. Soil and substrate

Take the soil-and-substrate entry from the garden context. When it is present, copy its value and source; the substrate properties it carries come from `mcp__kamerplanter__list_substrates`. A bed or container's own substrate is not known: only a plant carries a `substrate_key`, so say the profile describes the substrates the garden's plants reference. When the entry is absent, the parameter is unknown, with that entry's reason.

### 2. Caller-supplied facts

Light and exposure, area or container volume, water availability and environmental constraints are known only when the caller supplied them. Copy the caller's words unchanged; do not translate "sunny" into hours of light or a bed into square metres. Otherwise the parameter is unknown, kind `no source`: no tool reads it for a site, and what the server stores for a single location is not the site's.

### 3. Climate and season

**Choose the site first.** Take the caller's `site_key`; without one, the `site_key` in the garden context's site and location entry when it names exactly one. When it names none, or several and the caller chose none, make the call without one: never pick one.

Call `mcp__kamerplanter__get_sowing_calendar` with `tenant`, that `site_key`, a `query` naming the species from the input, and `year` when one was given. `query` takes a name: a `species_key` finds nothing and raises no error, so for a key first call `mcp__kamerplanter__get_species_info` with that key and `tenant`, and use the `scientific_name` it returns. If the first species gives no name or no result, try up to two more candidates. Without a `query` the server refuses the call, so with no species to narrow it by, climate is unknown with that as the reason. Record `last_frost_date`, `first_frost_date` and `eisheilige_date` exactly as the response gives them under `frost`, `null` included, and rename nothing. Name the year they belong to, which comes back as `year`; when it is not the year asked for, say so. The response also carries per-species bars; read the frost dates only.

**Say whose dates they are.** Judge each date on its own and name the site when a `site_key` was passed; the first line that fits decides:

- Read without a `site_key`, or marked as filled by the response (`last_frost_source: default` for the last frost, `eisheilige_assumed: true` for the Eisheilige date): label it `generic default, not the garden's` and give it no evidence level. List under missing data `site_key` with the reason (`no site known`, or `several sites: <keys>`), or, when one was passed, the site's own date.
- The response lacks that field, and the last frost is 05-01 or the Eisheilige date 05-15: label it `possibly a server default`, use it at the level of site data, name the label as uncertainty, and list under missing data whether the site stores it.
- Every other date is the garden's, without a label, also a 05-01 or 05-15 the response does not mark as filled.

A `null` is a missing date and gets no label. The label belongs to the value: whoever uses the date carries it. Call none of these dates observed or measured in the garden: a stored one can be the typical date of its hardiness zone.

Call `mcp__kamerplanter__list_hardiness_zones` once. It lists zones; it does not say which one the garden is in. The garden's zone is the caller's value when given, and unknown otherwise. Compare the caller's zone with the listed `zone` values, or with `zone_number` when it has no letter. When it is not among them, report that mismatch and treat the zone as unknown (kind `error`: not a listed zone), showing the caller's text in the reason. A zone that cannot be validated is not used to reject a crop.

### 4. Existing observations and measurements

Mirror the two entries of the garden context for current measurements and historical observations, with their status and reason. They are collected per plant, so at garden level they are `not collected`. Do not restate them.

### 5. Report

Return one block with an entry for each of these seven parameters, in this order, each `known` or `unknown`: light and exposure; area and container volume; soil and substrate; climate and season; water availability; environmental constraints; existing observations and measurements.

```
SITE PROFILE: <tenant> (given | discovered)
<parameter>: known | unknown
  value:     <what was read or supplied>        (known)
  source:    <tool, or "caller">                (known)
  retrieved: <timestamp>                         (known)
  level:     <evidence level per decision-policy, or none for a generic default> (known)
  reason:    <kind>: <why>                       (unknown)
UNKNOWN: <parameter (kind), parameter (kind), ...>
MISSING DATA: <site_key (no site known | several sites: <keys>) | <date> of site <key> (filled by the server | not known whether stored) | none>
```

Kinds of unknown: `no source` (the measured catalog offers none), `not supplied` (the caller could supply it and did not), `not collected` (a source exists but is read per plant), `error` (a call failed; quote the error). Caller-supplied and catalog site facts are site data, evidence level 5; the garden decision policy has no separate level for climate.

The climate value names the site its dates were read for, or carries the label on each date. The unknown and missing-data lines are their own lines at the end, separate from the data. An unknown parameter means the constraint it feeds is undetermined: a later step narrows its question rather than substituting a general assumption about gardens.

## Hard rules

- Never fill an unknown parameter with a typical value, a default or a guess.
- Never derive light, area, volume or water availability from a site's name, a location's name, or a site's type.
- Never report a hardiness zone as the garden's unless the caller supplied it.
- Never call `mcp__kamerplanter__get_sowing_calendar` without a `query`, and never with a `species_key` as the `query`.
- Never call a labelled frost date the garden's, and never call any frost date observed or measured in the garden.
- Never judge a crop; hand the profile to `crop-selection`.
- Call no per-plant tool. Plant-level evidence is the caller's request.
- Pass `tenant` on every call; never rely on a default membership.
- Call no tool that changes state. Forbidden by name: `mcp__kamerplanter__confirm_care_task`, `mcp__kamerplanter__archive_plant`, `mcp__kamerplanter__set_plant_location`, `mcp__kamerplanter__create_site`, `mcp__kamerplanter__add_plant_diary_entry`, `mcp__kamerplanter__claim_diary_analysis`, `mcp__kamerplanter__submit_diary_analysis`, `mcp__kamerplanter__transition_plant_phase`, `mcp__kamerplanter__assign_species_phase_sequence`, `mcp__kamerplanter__assign_nutrient_plan`, `mcp__kamerplanter__record_feeding_event`, `mcp__kamerplanter__create_inspection`, `mcp__kamerplanter__clone_nutrient_plan`, `mcp__kamerplanter__set_nutrient_plan_phase_targets`, `mcp__kamerplanter__create_substrate_mix`, `mcp__kamerplanter__set_plant_substrate`, `mcp__kamerplanter__create_location`, `mcp__kamerplanter__create_plant`, `mcp__kamerplanter__create_planting_run`, `mcp__kamerplanter__create_succession_plan`, `mcp__kamerplanter__generate_succession_runs`.
- Report a tool error verbatim, mark the affected parameter unknown with kind `error`, and continue. A partial profile with a named gap is useful; one that hides a failed call is not.

## Gotchas

- `mcp__kamerplanter__get_sowing_calendar` answered `validation.error` to an unnarrowed call, naming the species count and a `limit` ceiling of 25 (`spec/mcp/kamerplanter-mcp-server/en.md`). Without a `site_key` it returned `05-01`, `null` and `05-15`; with the key of the garden's site the last frost was another date and a first frost was present. `year` changed only the year inside the dates (measured 2027-01-01).
- `mcp__kamerplanter__list_hardiness_zones` returned 26 zones, each with `zone`, `zone_number`, `subzone` and its temperature range, and nothing that ties a zone to a garden.
- The server fills a last frost or an Eisheilige date the site does not store with 05-01 and 05-15, also when a `site_key` is passed. Newer versions mark that in `frost`, and fill the last frost with 05-15 or, for a protected site, 05-01; the measured instance does not return the fields (read in the server's source, not measured). A missing first frost stays `null`.
- This skill itself was not run against a live instance; tool names come from the specs named above.

## Source

Governed by `spec/process/site-analysis-and-crop-selection/en.md` §A, "The site profile".
