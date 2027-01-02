---
name: pest-ipm-planning
description: "Turns a pest or disease candidate, as the pest pressure assessment left it, into an integrated pest management plan for one plant in four ordered stages — confirmation and monitoring, environmental correction, cultural and mechanical controls, targeted treatment — reaching a treatment only at the pest process's own threshold and giving every treatment its prerequisites and its safety constraints quoted verbatim from the record (safety interval against the time to harvest, protective equipment, dosage, application method, active ingredient). Use when a recipe must say what to do about a pest or disease suspicion and in which order, or when the daily check needs the pest management domain. Never identifies a candidate or re-runs the falsification tests, labels monitoring methods and pest humidity ecology as not recorded, excludes a treatment whose interval cannot be checked, and records nothing: a monitoring step names the inspection write a later apply step would make and calls nothing."
---

# Plan integrated pest management

Answers "what should be done, in which order" for a candidate the pest process already judged. It never answers "what is it": identification, the evidence ladder, the falsification tests, the treatment threshold and the checks on beneficials, safety interval and rotation belong to `pest-pressure-assess`, and the candidate arrives with the status and tier that skill gave it. The environmental side comes from `plant-health-assessment` when the caller has its hand-off, the harvest timing from `growth-stage-assessment`, the weight of a claim from `decision-policy`.

It writes nothing. A plan is a proposal to a person; recording an inspection or a treatment is a separate, later apply step that this skill names and never calls.

Every tool below is on the `kamerplanter` MCP server, addressed as `mcp__kamerplanter__<tool>`, and read-only. Tool behaviour is quoted from `spec/mcp/kamerplanter-mcp-server/en.md` and `spec/process/pest-pressure-assessment/en.md`, measured 2026-08-07, 2026-08-16 and, for the values of `preys_on`, 2026-12-31.

## Input

- **The pest report** from `pest-pressure-assess`, as it returned it: the pest or disease candidate with its catalogue key, its status, the tier, the tests run and not run, the beneficial check, the treatments it named with their safety intervals, and the observation that would settle it.
- **The plant context block** from `plant-context-collect`: `allows_harvest`, `planted_on`, the cultivar's `days_to_maturity`, the inspections, the gaps list.
- **The IPM hand-off** from `plant-health-assessment`, optional: the `environment` and `water` candidates with what they rest on.
- **The harvest hand-off** from `growth-stage-assessment`, optional: the days since `planted_on` against `days_to_maturity`, and its assessment date with its origin (`caller` or `newest observation`).
- **Caller facts**, each optional, marked `caller`: the setting (enclosed: greenhouse, tent, indoors; or open: outdoors), the planned harvest date, the assessment date, and the **steps done**: which environmental, cultural or mechanical steps were carried out, or cannot be carried out and why. Only this statement reports a step as done; never infer it from the care log, the diary, an inspection or a changed measurement. A hand-off that itself quotes the caller saying so counts. Never read the current date.

Without the pest report, stop and say that `pest-pressure-assess` must run first. A report that names no pest or disease candidate gives the valid empty plan "no pest or disease candidate".

## Hard rules

- Never identify a candidate, re-run a falsification test, or write *identified* where the report says *not contradicted*.
- Never reach stage 4 below the pest process's threshold.
- Never state a monitoring method, a pest's humidity preference or a contraindication as recorded.
- Never scale, convert or invent a dosage, an interval or a protective measure; quote them.
- Never recommend a stage-4 measure while stage 2 is not assessed or a needed correction is outstanding, and never take a correction as done unless the caller says so.
- Never recommend a treatment whose interval exceeds, or cannot be checked against, the time to harvest, unless `allows_harvest` is false as read or a recorded 0 meets an `application_method` of `release` or `cultural`, never read a missing interval as zero, and never read a missing `allows_harvest` as false.
- Never apply the interval check to a release, and never lift it for an entry of `treatments[]` because that entry is biological.
- Never recommend a release from either list in an open or unknown setting, unless the entry itself names an organism of the table in `release-rules.md`.
- Never offer two measures sharing an `active_ingredient` as alternatives.
- Never read the current date into the facts.
- Call no Home Assistant tool.
- Call no tool that changes state. Forbidden by name: `mcp__kamerplanter__confirm_care_task`, `mcp__kamerplanter__archive_plant`, `mcp__kamerplanter__set_plant_location`, `mcp__kamerplanter__create_site`, `mcp__kamerplanter__add_plant_diary_entry`, `mcp__kamerplanter__claim_diary_analysis`, `mcp__kamerplanter__submit_diary_analysis`, `mcp__kamerplanter__transition_plant_phase`, `mcp__kamerplanter__assign_species_phase_sequence`, `mcp__kamerplanter__assign_nutrient_plan`, `mcp__kamerplanter__record_feeding_event`, `mcp__kamerplanter__create_inspection`, `mcp__kamerplanter__clone_nutrient_plan`, `mcp__kamerplanter__set_nutrient_plan_phase_targets`, `mcp__kamerplanter__create_substrate_mix`, `mcp__kamerplanter__set_plant_substrate`, `mcp__kamerplanter__create_location`, `mcp__kamerplanter__create_plant`, `mcp__kamerplanter__create_planting_run`, `mcp__kamerplanter__create_succession_plan`, `mcp__kamerplanter__generate_succession_runs`.

## Procedure

### 1. Take the candidate as given

The status is one of the four values `pest-pressure-assess` defines in its step 3; read it from the report's `status` line and give none yourself:

| Status read | Means here | Order |
|-------------|------------|-------|
| `identified` | the treatment threshold is met | highest |
| `not contradicted` | the candidate survived every test the record could support, which is weaker than identified | second |
| `undetermined` | the report could not decide, for lack of evidence | third |
| `rejected` | a test the report ran ruled the candidate out | lowest |

"At least `not contradicted`" below means `identified` or `not contradicted`. A report wording that maps to none of the four is reported verbatim and treated as `undetermined`.

Plan only for a candidate the pest report names, with its status and tier unchanged. Never identify, never resolve a candidate from memory, never re-run a falsification test, and never write *identified* where the report says *not contradicted*. A `rejected` candidate gets no plan, only the line saying it was rejected and by which test.

**The treatment threshold** is the pest process's own, and the report's `threshold` line says whether it is met. Carry it with the tier. A report without that line, or one that says `met` for a candidate that is not `identified`, counts as not met.

### 2. Read the record, only for the keys named

- For a pest candidate, call `mcp__kamerplanter__get_pest` with its `pest_key`; for a disease, `mcp__kamerplanter__get_disease` with its `disease_key`. Skip the call when the pest report already quotes the full record, and say so.
- Call `mcp__kamerplanter__get_treatment` for a `treatment_key` those records name, when the nested `treatments[]` entry lacks a field the safety block needs.
- Call `mcp__kamerplanter__search_glossary` for a term the plan uses in a domain-specific sense (for example Karenz); a definition is not evidence.

Quote `treatments[]`, `beneficials[]` and `environmental_triggers[]` as returned. Read no other key and call no other tool. Report a tool error verbatim and continue with what remains; report an absent tool by name.

### 3. Order the stages

Exactly four, in this order. Each step names its stage, what it rests on and its level.

1. **Confirmation and monitoring.** The observation that would raise the evidence tier, usually the one the pest report named: an inspection of the named plant part, a sticky trap, the person checking the leaf undersides with a hand lens. A monitoring method is general knowledge of the taxon, **labelled "not recorded"** (tier 5, level 8): the pest record carries no monitoring field. Recording what was found is an inspection a later apply step would write.
2. **Environmental correction.** Rule 5 of `decision-policy`: correct an environmental cause before treating the plant. For a **disease**, cite its `environmental_triggers` verbatim (tier 2, level 4) against the plant's situation and the health hand-off's `environment` and `water` candidates. For a **pest**, any humidity or temperature correction is general knowledge, **labelled "not recorded"**: the pest record has no humidity ecology. Settle every possible cause, one by one:
   - **The causes to settle** are the `environment` and the `water` candidate of the health hand-off. For a disease whose record names at least one `environmental_triggers` entry, they are instead each of those entries, plus either candidate that is `supported` or `suspicion`. An empty, `null` or absent trigger list names none, so the two candidates count.
   - **Ruled out**: the candidate is `contradicted`, or the plant's situation for the trigger is known and does not fit. The weather is the plant's situation only for a plant the caller places outdoors.
   - **Needs a correction**: the candidate is `supported` or `suspicion`, or the trigger fits the plant's situation.
   - **Not assessed**: everything else, such as no hand-off, a candidate `not assessable`, or a trigger whose counterpart at the plant is unknown. Name what would assess it.

   Stage 2 lets stage 4 through only when no cause is not assessed and no correction is outstanding. When every cause is ruled out, report `no correction needed` and why. One cause that is settled never makes up for another that is not assessed; when a correction is outstanding as well, name both.

   A general measure that addresses no needed correction (raising humidity against mites although the environment is `contradicted`) is listed as supporting, and blocks nothing.

   **Count one correction per factor** (temperature, humidity, light, air movement, water), so hot and dry air needs two. Each has its own state, and one outstanding correction is enough to block. It is **done** when the caller's steps done name it, **unavailable** when the caller says it cannot be carried out, and otherwise **outstanding**. A measure counts for every factor it plainly addresses: shading for temperature and light, misting for humidity. A statement that does not make plain which factor it addresses, or that arrives marked as not assigned to a plant, leaves the correction outstanding; quote it and say so. For one that is done, name as uncertainty that its effect is not shown.

   `not assessed` and `outstanding` each block every stage-4 measure (step 4). A step the caller reports as done does not lift `not assessed`: nothing says it was the right correction.
3. **Cultural and mechanical controls.** Removing affected parts, isolating the plant, hosing off, barriers, traps, sanitation: general knowledge, labelled "not recorded", unless a recorded treatment's `treatment_type` plainly places it here. A step the caller does not report as done or unavailable is **proposed**. It blocks nothing: a stage-4 measure stays recommendable, and its status names the proposed steps it comes after. Only a step this plan recommends for the plant as it stands now belongs in that list: never a supporting one, one that is excluded or not recommendable, or one for the next planting (crop rotation). In an **open** setting, the conservation and encouragement of natural enemies belongs here.
4. **Targeted treatment.** Only when the threshold of step 1 is met. Below it, stop after stage 3 and say that a treatment is not justified, naming the monitoring method of stage 1 as what would change that. At the threshold, order the measures **mechanical, then biological, then chemical**: substances typed `mechanical` or `cultural` first, then beneficial releases (where the setting rule of step 4 is met) and biological treatments, chemical ones last, and say why the earlier stages are not enough before opening with a chemical. Check each beneficial against `preys_on`, as the pest process requires; one that does not list the candidate is a finding, not a measure (the rule is in `.claude/skills/pest-pressure-assess/references/release-rules.md`).

A `treatment_type` whose stage is not plain from its value is reported as **"stage not determinable from the record"**, with the value as read: the value set is not recorded. Never guess its stage.

**Where a recorded treatment goes.** One that applies a substance is a targeted treatment and belongs in stage 4, whatever its `treatment_type`: every `application_method` other than `cultural` and `release`, and a `cultural` one whose name names a substance put on the plant (dabbing with spirit). So diatomaceous earth or a kaolin spray typed `mechanical` stands in stage 4. A release stands in stage 4 too. One that applies no substance goes where its `treatment_type` places it; when it carries out a correction of stage 2 (climate control), it stands in stage 2 and has that correction's state, or is supporting when no correction is needed or the cause is not assessed.

The setting comes from the caller. Without it, state it as inferred from the site type or the location. `frost_sensitivity` and `hardiness_zones` alone do not settle it: the setting is then `not stated`. In both cases say that introduction and conservation are different recommendations.

### 4. Give every measure its block

Read `.claude/skills/pest-ipm-planning/references/measure-blocks.md` before you judge any entry of `treatments[]` or `beneficials[]`, in whatever stage it stands, and give each its block as written there: the prerequisites, the safety constraints, the exclusions, the setting rule and the status. Skip the file only when the candidate's record carries neither list. Without the file, no treatment and no release is recommendable: say so.

Safety values are quoted from the record, never scaled, converted or invented.

### 5. Give each step its kind

| Step | Kind |
|------|------|
| a monitoring step for a candidate the report names | recommendation, with no consequence unless an input states one |
| an environmental or cultural step, candidate at least `not contradicted` in the pest report | recommendation |
| an environmental or cultural step, candidate below that | observation |
| a recorded treatment placed in stage 2 or 3, candidate at least `not contradicted`, no exclusion applying | recommendation |
| a stage-4 treatment at the threshold, prerequisites (a) to (c) holding, for `application_method: release` also the setting rule, and no exclusion applying, also when it comes only after proposed steps | recommendation |
| a release with its prerequisites (a) to (d) holding | recommendation |
| a stage-4 treatment or a release below the threshold, or any recorded treatment or release excluded or not recommendable | observation, with the reason |
| a beneficial with no matching `preys_on` value | observation |

**The named mutation**: a monitoring step names the inspection-recording tool as the write a later apply step would make; a treatment or a release names `no tool measured`, since the measured catalog has no tool that records either. Both are named, never called.

### 6. Weigh it

Apply `decision-policy` to every recommendation: evidence (level, source, retrieved-at, one entry each), confidence from the highest level that supports it, uncertainty (what would change it), missing data (each input it did not have, with the observation that would supply it). Read pest tiers as levels from the table "How the existing ladders relate": tier 1 is level 3, tier 2 is level 4, tier 3 as that table splits it, tier 4 has no level, tier 5 is level 8.

### 7. Report

Return the block in `.claude/skills/pest-ipm-planning/references/report-format.md`, every field in the order given there, and no field that was not read. Read the file before you write the report.

Give one finding per step. A recommendable release counts as a justified measure: `TREATMENT: justified` when at least one stage-4 treatment is recommendable, with or without a release; `justified (release only)` when a release is recommendable and no stage-4 treatment is; `not justified` when a candidate exists but the threshold is not met or every stage-4 measure is excluded or not recommendable. A recorded treatment placed in stage 2 or 3 never counts here; `not applicable` when there is no candidate. Return no field that was not read. The facts two runs over the same input must agree on are the stages and their steps, the state of each correction, the threshold, the kinds, the exclusions, the quoted safety values, the evidence levels and the missing-data list; retrieval times and prose may differ, and byte-identical prose is not claimed.

## Gotchas

- The inspection-recording tool a monitoring finding names as its mutation is `mcp__kamerplanter__create_inspection`. The finding carries that name in its output; this skill never calls it, and it sits closest to this skill's subject, which is why it is forbidden by name above.
- No tool in the measured catalog records a treatment or a release, so the mutation of either is `no tool measured`. The server spec's Non-Goals still list IPM write tools as unimplemented although its write table records the inspection write as measured; that line is stale.
- Most plans stop after stage 3: without a recorded inspection the pest process rarely reaches tier 1, and a photo alone is tier 4. `TREATMENT: not justified` is the ordinary result, and the monitoring step is the useful part.
- The `pest-ipm-plan` recipe runs no health assessment, so for a pest there is no hand-off and stage 2 stays `not assessed`: a stage-4 treatment or release against a pest is then never recommendable from that recipe alone, whatever steps the caller reports as done. That is deliberate (rule 5 of `decision-policy`). The daily check runs the health assessment first and hands it over, but without supplied weather or a watering measurement both candidates there are usually `not assessable`, with the same effect.
- The value set of `treatment_type` is not recorded, so "stage not determinable from the record" is expected for some values until a live run shows them.
- A time to harvest is never taken from `get_harvest_readiness`: a plant without any harvest observation gets the same answer as an immature one, and no estimate.
- This skill itself was not run against a live instance; treat the first real run as the measurement.

## Source

Governed by `spec/process/plant-health-and-ipm-planning/en.md` §A, §D, §E, §G, §H and §I.
