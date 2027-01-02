---
name: diary-measurements-read
description: "Reads the recorded measurements of one Kamerplanter plant from its diary — lists the entries without a type filter, opens the most recent ones, and returns the measurements objects with a read report of how many entries were listed, opened and carried no measurements. Use when a nutrient assessment needs tier 1 evidence (an EC, pH or runoff value) and nothing else in the run fetches it, or when a recipe must know whether the diary was read. Pages through the list without a type or date filter, opens up to eight entries without stopping early, and reports a rejected call verbatim."
---

# Read a plant's recorded measurements

Fetches the diary measurements a later question rests on, and reports how much of the diary was read, so that an empty result can be told from a diary nobody read. It judges nothing: what a value means is `nutrient-imbalance-assess`. Without this step a nutrient assessment never sees a tier 1 reading, even for a plant whose diary holds a perfectly good one.

Every tool below is on the `kamerplanter` MCP server and is addressed as `mcp__kamerplanter__<tool>`. All of them are read-only.

## Input

- **plant_key**: the plant instance whose diary to read.
- **tenant**: the garden's slug, or the garden `plant-context-collect` or `garden-context` already resolved. Never rely on a default membership.

## Procedure

### 1. List the entries

Call `mcp__kamerplanter__list_diary_entries` with `plant_key`, `tenant` and `limit` 100, the maximum. Page with `offset` until as many entries were returned as the response's `total` states, and stop after 5 pages or at an empty page before that: then report the list as incomplete, with both numbers.

Do **not** filter by entry type. `measurements` is an open field carried by any entry regardless of its type, so an EC or pH value recorded against an observation or a note is exactly the reading this step exists to find, and a type filter would hide it.

The tool also takes `analysis_state`, `created_from`, `created_to`, `entry_type`, `species_key` and `tag`. Leave them out: a filter can hide the reading. There is no sort parameter; entries come newest first by `created_at`. Report a `validation.error` verbatim as a step result and continue with what came back.

### 2. Open the most recent entries

For at most the eight most recent entries by `created_at`, call `mcp__kamerplanter__get_diary_entry` with the entry key and read the `measurements` object. Open all of them, in parallel where the client allows it, and do not stop at the first usable value: a clean tank EC in one entry says nothing about the salty runoff in the next, and a height says nothing about either.

### 3. Report

Return, as its own line: how many entries were listed out of the `total`, how many were opened, and how many carried no `measurements`. That line is what tells the caller the diary was read. Then the measurements found, each with its entry key and date, exactly as recorded, with no normalisation: `measurements` has no declared schema, and ambiguous values are discarded by the assessment that reads them, not here.

An empty result after a real read is ordinary. It means no tier 1 evidence; recorded feedings, which `nutrient-imbalance-assess` reads itself, can still reach tier 2. Report a tool error verbatim and say that the diary was not read.

## Hard rules

- Never filter the list by entry type, and never pass a date filter.
- Never report a list shorter than its `total` as complete.
- Never open more than eight entries, and never stop before all of them are read.
- Never interpret, convert or discard a measurement; report it as recorded.
- Never report an empty list as "read" unless the listing call succeeded.
- Call no state-changing tool. Forbidden by name: `mcp__kamerplanter__confirm_care_task`, `mcp__kamerplanter__archive_plant`, `mcp__kamerplanter__set_plant_location`, `mcp__kamerplanter__create_site`, `mcp__kamerplanter__add_plant_diary_entry`, `mcp__kamerplanter__claim_diary_analysis`, `mcp__kamerplanter__submit_diary_analysis`, `mcp__kamerplanter__transition_plant_phase`, `mcp__kamerplanter__assign_species_phase_sequence`, `mcp__kamerplanter__assign_nutrient_plan`, `mcp__kamerplanter__record_feeding_event`, `mcp__kamerplanter__create_inspection`, `mcp__kamerplanter__clone_nutrient_plan`, `mcp__kamerplanter__set_nutrient_plan_phase_targets`, `mcp__kamerplanter__create_substrate_mix`, `mcp__kamerplanter__set_plant_substrate`, `mcp__kamerplanter__create_location`, `mcp__kamerplanter__create_plant`, `mcp__kamerplanter__create_planting_run`, `mcp__kamerplanter__create_succession_plan`, `mcp__kamerplanter__generate_succession_runs`.
- Call no Home Assistant tool.

## Gotchas

- The parameter names of `mcp__kamerplanter__list_diary_entries` come from the checked-in `tools/list` snapshot of 2026-12-22; its order, `total` and the range of `limit` (1 to 100, default 20) were measured on 2027-01-01.
- A listed entry already carries `measurements`. Opening it stays required by the governing spec; the list is not a substitute for the read.
- This skill itself was not run against a live instance; tool names come from `spec/mcp/kamerplanter-mcp-server/en.md`.

## Source

Governed by `spec/process/nutrient-imbalance-detection/en.md`, the requirement to read the plant's recent diary entries before assessing. The procedure was moved here from step 2 of `recipes/nutrient-imbalance-check.yaml` so that `daily-garden-check` and the nutrient check load one copy.
