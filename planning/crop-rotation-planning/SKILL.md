---
name: crop-rotation-planning
description: "Turns a garden's rotation history, the caller's beds, bed history, rotation interval, demand order and constraints, and a list of candidate crops into a multi-season rotation plan: one family group per bed and season, a verdict for every crop considered (clear, conflict, repeat — interval unknown, caution, unknown) with its rule and evidence, every conflict named, every unplaced crop listed with its reason, and an apply contract. Use after rotation-history-collect, when a person must review a rotation before anything is recorded, or when bed layout needs the families per bed and season. Uses no built-in interval, family or demand convention. Read-only and tool-free: the plan is a function of the blocks it is given."
---

# Plan the crop rotation

Turns a rotation history into a rotation plan a person can review. It makes no tool call: everything it needs is in the blocks it is handed, which is what lets two runs over the same blocks give the same plan. It writes nothing. Reading the history is `rotation-history-collect`, the weight of a claim is `decision-policy`, planting dates are `planting-calendar` and `plant-planning`, placing crops inside a bed is bed layout's work (nolte/kamerplanter-goose#46).

## Input

- **The rotation history block** from `rotation-history-collect`: per crop `family_key`, `nutrient_demand_level`, `green_manure_suitable`; the catalog read status; the mapped and unmapped history; the inspections.
- **The garden context block** from `garden-context`, for the garden's planting runs, context only.
- **Caller inputs**, each taken as written and marked `caller`:
  - **crops** (required): entries `species_key` or `species_key:cultivar_key`, separated by commas;
  - **seasons** (required): consecutive years, separated by commas;
  - **beds**: entries `name` or `name:area_or_volume`, separated by commas; the name is the text before the first colon;
  - **bed history**: entries `bed:season:species_key[:cultivar_key]` or `bed:season:none`, separated by commas;
  - **rotation_years**: a whole number N, the smallest distance in seasons at which a family may stand in a bed again;
  - **demand_sequence**: values separated by commas, compared as text with `nutrient_demand_level`; the value `green_manure` also matches a crop whose `green_manure_suitable` is `true`;
  - **constraints**: entries separated by semicolons, each `pin=bed:season:species_key[:cultivar_key]`, `exclude=bed:species_key[:cultivar_key]`, or free text.

Without the rotation history block, stop and say that `rotation-history-collect` must run first. Without crops or seasons, stop and name the missing one. When the seasons, deduplicated and sorted, are not consecutive whole years, stop and name the gap; never fill it.

## Procedure

### 1. Normalise the inputs

- Key every crop as `species_key/cultivar_key`, with `none` for no cultivar. This is the prefix of a `plant-planning` run identifier.
- A crop named in a pin and not in `crops` becomes a candidate too.
- The plan's beds are the union of the `beds` names, the beds in the bed history and the beds in a pin, ordered by name as text. When the union is empty, there is nothing to place: report every crop under `NOT PLACED` with the reason `no bed supplied`.
- A crop's **family** is its `family_key` from the history block: under `CROPS` for a candidate, under `HISTORY CROPS` for a crop of the bed history or a mapped catalog plant. When it is absent, the family is `unknown`. Never take one from anywhere else.
- A crop's **demand class** is its `nutrient_demand_level`, the cultivar's before the species'; absent means `unknown`.
- A season listed twice is counted once and reported once in the header as a duplicate.
- Every entry that does not parse, every free-text constraint, every history entry after the last planned season and every pin outside the planned seasons goes, verbatim, to `not evaluated` in the header.

### 2. Bed history

Per bed, the history is the caller's entries for it plus the mapped catalog plants at it (season = the year of `planted_on`, or `unknown`). Keep both when they name the same bed and season; list a disagreement between them in `BED HISTORY` and use both.

A bed's history is **established from** the season of its earliest entry with a known season: a caller entry, `none` included, or a mapped catalog plant when the catalog read was `complete`. From that season on, the history is taken as complete: a season it does not name held no crop, unless a mapped plant still stood there (below). Say in `BED HISTORY` that this is an assumption, and on what it rests (`caller`, or `list_plants` level 5). **Every season before it is `unknown`, never empty**, and so is every season of a bed with no such entry. A single `bed:2026:none` establishes 2026 onward and nothing before. A partial or failed catalog read never establishes anything; its mapped plants still count as entries. A planned season always has a state of its own: a pin, a selection, `open` (no crop) or `occupied`.

**How long a mapped plant stood.** The **read day** is the date on the history block's `CATALOG READ` line, the **read year** its year.

- Archived `no`: it is an entry in every season from its own to the read year, because the record says it is still there. With season `unknown`, it is an entry in the read year as well.
- Archived `not recorded`: it is an entry in its own season, and every later season up to the read year that is not planned is `unknown`. In a planned season up to the read year it may still stand, so it is an entry there too and occupies the bed: name it as `<plant_key> possibly still standing; archived state not recorded`.
- Archived `on <date>`: it is an entry in every season from its own to the year of that date, that year included, and in none after it. With season `unknown`, it counts with certainty in the year of that date only, may have stood in any season before it, and establishes nothing. In a planned season, when the date is on or before the read day, the plant **does not occupy** the bed: the slot is filled like any other, names it under `removed` as `<plant_key> removed on <date>` with its family, and compares it (section 3). A date after the read day still occupies.

A caller entry for a later season of that bed, `none` included, settles that season instead: a `none` for a planned season says the bed is free, so no mapped plant occupies it. For a plant removed in a planned season S, a caller entry for S settles S only: the plant leaves the slot's `removed` line and the verdicts judged for S, and stays an entry in S for later seasons. In a planned season after the read year, a plant with archived `no` does not occupy the bed: list it under that slot's `missing_data` as `<plant_key> still recorded as standing; assumed removed before <season>`.

Apart from such a removed plant, a history entry other than `none` in a planned season **occupies** that bed and season: nothing is selected there, the slot is reported `occupied`, and the entry counts as history for later seasons.

A history entry with season `unknown` **reaches** every window, unless it is archived `on <date>`: then it reaches only a window that holds the year of that date or an earlier season. A verdict whose window it reaches is `unknown` (rule 4), whatever its family, when it is not already `conflict` or `repeat — interval unknown`.

A bed **has a caution** when the history block lists at least one recorded inspection for a plant mapped to it. A bed has **missing inspections** when the inspection read of a plant mapped to it failed or was partial.

### 3. The verdict of one crop for one bed and season

For a crop c of family f, in bed B, in planned season S. The **window** is the seasons S−1 down to S−(N−1) when N is supplied (empty when N is 1), and every season before S when it is not. The **entries** are the history entries of B in the window and the plan's own placements (pinned or selected) in B in earlier planned seasons that fall in the window. **A plant the slot B/S lists under `removed` counts as an entry in the window** although it stood in S itself, except when N is 1, which allows a family every season. Take the first that applies:

1. f is `unknown` → `unknown`, missing `family_key of <c>`.
2. N supplied, and an entry in the window has family f → `conflict`, naming that entry.
3. N not supplied, and any entry in the window has family f → `repeat — interval unknown`, naming that entry. Never `conflict`, never `clear`.
4. An entry in the window has family `unknown`, or a history entry of B with season `unknown` reaches the window (section 2) → `unknown`, missing the family or the season of that entry.
5. The window holds a season that is `unknown` for B (section 2: before B's history is established, B has none, or the archived state of a mapped plant is not recorded) → `unknown`, missing `bed history for <B> before <season>`, or `archived state of <plant_key>`. Without N the window reaches back without end, so without an interval no crop is ever `clear` or `caution`.
6. B has missing inspections → `unknown`, missing `inspections of <plant_key>`.
7. B has a caution → `caution`, missing `host range: not recorded`. A recorded pressure never makes a conflict.
8. Otherwise → `clear`.

A caution on B is listed beside every verdict in B, whichever verdict it is. Each verdict carries its rule (the number above), the elements it rests on with their sources and levels, and the missing data.

**What a verdict rests on**, per rule. The level of an element is: the candidate's `family_key` and any entry's `family_key`, the level the history block gives (4); a caller history entry, N and a pinned placement, `caller`; a mapped catalog plant, level 5; a placement the plan selected, the level of the `family_key` it was selected on (4); an inspection, level 3. Whenever N is supplied it is an element of every verdict, because it defines the window.

| Rule | Elements |
|------|----------|
| 1 | the `get_species_info` read that lacks `family_key` for c; N if supplied |
| 2 | c's `family_key`; the matching entry; N |
| 3 | c's `family_key`; the matching entry |
| 4, 5, 6 | c's `family_key`; every entry in the window, including one with unknown family, and every entry with unknown season that reaches it; N if supplied |
| 7 | c's `family_key`; every entry in the window; the entry that establishes B's history; N; the inspection |
| 8 | c's `family_key`; every entry in the window; the entry that establishes B's history, when the window reaches before the first planned season; N |

The **level of a verdict** is `caller` when any of its elements is `caller`; otherwise it is the weakest level among them, the highest number. So a `conflict`, a `caution` and a `clear` are always `caller` (they need N), and a `repeat — interval unknown` against an earlier selection of the plan is level 4.

### 4. Demand preference

With a demand sequence and exactly one known demand class among the crops in B in season S−1 (history or plan): the preferred class is the next value after it in the sequence, wrapping from the last to the first. A crop is `met` when its demand class equals the preferred class, or when the preferred class is `green_manure` and its `green_manure_suitable` is `true`; `unmet` when its class is known and differs; `unknown` otherwise. With no crop or several classes in S−1, or a class not in the sequence, every crop is `unknown`. Without a demand sequence, every crop is `not evaluated`. A group's preference is the best of its crops (`met`, then `unknown` or `not evaluated`, then `unmet`). Preference never makes a conflict.

### 5. Place

Walk the planned seasons in order. Each season is decided completely before the next one starts, and a verdict in season S is computed after every earlier season is decided.

1. **Pins of that season first**, beds by name as text. Place every pinned crop of S in its bed, whatever its verdict, and compute that verdict at its own slot. A pin is never moved. List it under `CONFLICTS` when its verdict is `conflict` or `repeat — interval unknown`, when the slot is `occupied`, when an exclusion names the same bed and crop, or when two pins put two families in one bed and season. A pinned slot takes no further group.
2. **Then every other slot of S that is not occupied**, beds by name as text. Build the family groups: the candidate crops that share a `family_key`, with each crop of unknown family as a group of its own keyed `unknown/<crop key>`. Drop from each group the crops excluded from B; a group left empty is skipped, and its crops get the reason `excluded` for that slot. A group's verdict is its crops' verdict; crops of one known family share it.
3. **Qualifying groups** have the verdict `clear`, `caution` or `unknown`. `conflict` and `repeat — interval unknown` are never selected unless pinned.
4. **Rank** the qualifying groups by, in order: verdict (`clear`, `caution`, `unknown`); the number of beds that already hold the group in this season, pins included, fewer first; demand preference (`met`, then `unknown` or `not evaluated`, then `unmet`); known families before unknown ones; the group key as text. Apply the keys strictly in this order: a later key only breaks a tie on every earlier one, so a group of unknown family held by fewer beds ranks ahead of a known family held by more. Select the first. When none qualifies, the slot is `open`.

The selection becomes part of the history of later seasons in that bed. The order of the input and the current date play no part.

`CONFLICTS` lists only what the plan places and what a pin contradicts: every pinned crop whose verdict is `conflict` or `repeat — interval unknown`, and every pin contradiction above. A candidate that was considered for a slot and not placed there is not a conflict of the plan; its verdict stays in that slot's crop list and under `NOT PLACED`.

### 6. Not placed

A candidate crop that no slot selected or pinned is listed under `NOT PLACED`, with one reason per bed and season: its verdict, `excluded`, `occupied`, `pinned slot` (the slot holds a pin of another crop), or `outranked by <group key>`.

### 7. Report

Return six blocks, in this order and under these names:

```
ROTATION HEADER
  garden:          <tenant> (given | discovered)
  made from:       <the blocks received: rotation history, garden context>
  seasons:         <years>                                  (source caller)
  beds:            <names, with area_or_volume where given | none>   (source caller and pins)
  rotation_years:  <N | not supplied>                       (source caller)
  demand_sequence: <values | not supplied>                  (source caller)
  planting runs:   <from the garden context, context only | not read>
  not modeled:     soil effects other than green_manure_suitable
  duplicates:      <seasons listed twice | none>
  not evaluated:   <entries verbatim | none>
BED HISTORY
  <bed>: established from <season> (caller | list_plants level 5) | not established — <why>
    <season>: <species_key/cultivar_key|none> family <family_key|unknown> (source caller | list_plants level 5; for a mapped plant: archived no | on YYYY-MM-DD | not recorded)
    caution: <inspection records, level 3, host range: not recorded | none>
  assumption: from the season it is established, a history is taken as complete; seasons before it are unknown
  unmapped location history: <as received, context only>
ROTATION PLAN
  SLOT <bed>/<season>
    selected:    <family_key> | unknown/<crop key> | open | occupied
    removed:     <plant_key> removed on <date>, family <family_key|unknown>, ... | none
    pinned:      yes | no
    crops:       <species_key/cultivar_key>: <verdict> — rule <n>; level <n | caller>; <elements, sources, levels>; missing <...>
    demand:      met | unmet | unknown | not evaluated
    rationale:   <the ranking values; every group not chosen with its verdict>
    confidence / uncertainty / missing_data   (per decision-policy)
CONFLICTS
  <bed>/<season> <species_key/cultivar_key>: <verdict or contradiction> — rule <n>; this side <field, source, level>; other side <entry, field, source, level>; pinned yes|no
NOT PLACED
  <species_key/cultivar_key>: <bed>/<season> <reason>, ...
APPLY CONTRACT
  PLACEMENT <bed>/<season>/<species_key>/<cultivar_key | none>: family <family_key | unknown>, verdict <verdict>, pinned yes | no
  Recording is a separate step: the recipe crop-rotation-plan-apply takes this plan once a person has approved it and records the placements that person names, each as a planting run at that bed for that season. This plan writes nothing.
```

The `APPLY CONTRACT` holds one `PLACEMENT` line for every crop of the selected or pinned group of every slot under `ROTATION PLAN`, in the order of the slots and then by crop key as text; a slot that is `open` or `occupied` gives none. It names no tool: the tools are the apply recipe's.

Return no field that was not read; list an unread field as absent with its reason. The plan facts that two runs over the same blocks must agree on are the placements, the verdicts with their rule numbers, the conflicts, the not-placed reasons and the evidence levels; retrieval times and prose may differ, and this property is checked on a fixed fixture, not on a live garden.

## Hard rules

- Never call a tool. Everything is in the blocks.
- Never supply a family, an interval, a demand order or a soil effect; absent is `unknown` or `not supplied`.
- Never report `clear` for a crop of unknown family, for a window the history does not cover, or for a same-family repeat, one after a plant removed in that same season included, unless N is 1.
- Never report a same-family repeat as `conflict` without a supplied interval.
- Never let a recorded pressure or a demand preference produce a conflict.
- Never move a pin, and never hide what a pin breaks.
- Never read `compatible_companions` as a rotation relation.
- Never place runs, area or spacing.
- Never let input order or the current date decide a plan fact; the read day comes from the history block.
- Never write an apply recipe's effect as done: the plan changes nothing, and says what recording it would take.
- Never list a placement in the `APPLY CONTRACT` that the `ROTATION PLAN` did not select or pin.

## Gotchas

- The apply contract names no tool. Kamerplanter derives a bed's rotation from the planting runs at that bed, so recording a rotation is `crop-rotation-plan-apply`'s work: a planting run per placement, at a bed that exists as a location (`spec/mcp/kamerplanter-mcp-server/en.md`, the planning writes). A conflicting placement a pin caused is listed like any other; the person decides whether to name it there.
- A history block full of absent families gives a plan full of `unknown`. That is the honest result while the catalog's family coverage is unmeasured, not a failure.
- Without an interval, a family never returns to a bed within the plan, because a repeat does not qualify; a long plan over few families then ends in `open` slots. Supply `rotation_years` to let a family return.
- A bed with no history at all stays `unknown` wherever its window reaches before the plan. One `bed:season:none` entry establishes that season onward, never the seasons before it.
- Without an interval the window has no start, so no crop is `clear` or `caution`; the best verdict is `unknown`. Supply `rotation_years` to get `clear`.
- This skill itself was not run against a live instance; it has no tool calls to get wrong, and its input blocks inherit that status.

## Source

Governed by `spec/process/crop-rotation-planning/en.md` §A and §D to §G.
