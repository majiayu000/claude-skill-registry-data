---
name: plant-toxicity-assess
description: "Judges how toxic a plant species is to children, dogs, cats and grazing animals, from poison-control and veterinary sources, and reports each group as toxic, not toxic or unknown with a severity and its origin. Use when a recipe or a person asks whether a plant is safe around a child, a pet, a horse or livestock, when a Kamerplanter species record has no toxicity value, or when a stored toxicity or allergen value looks wrong. One reliable source is enough for a warning, three are needed for an all-clear, and missing data is always unknown. Gives no treatment advice and writes nothing."
---

# Assess plant toxicity

A wrong warning costs someone a plant. A wrong all-clear can cost a life. So **a warning needs one reliable source, an all-clear needs three, and missing data is never an all-clear.**

Read-only throughout. The judgement comes from web research; the `kamerplanter` MCP server (`mcp__kamerplanter__<tool>`) is read only to compare. This skill works without it.

## Input

One or more scientific names, separated by commas. A genus entry ends in `spp.`. For a common name, do not judge: report the scientific names it could mean and ask for one.

## Hard rules

- **Never** judge a plant before you read `.claude/skills/plant-toxicity-assess/references/name-matching.md`. Without it, judge nothing.
- **Never** count a list or a page as read in full before you read `.claude/skills/plant-toxicity-assess/references/reading-sources.md`. Without it no source is read in full, so no group is `not toxic` and no allergen is `no`.
- **Never** report a group as `not toxic` or an allergen as `no` before you read `.claude/skills/plant-toxicity-assess/references/all-clear.md`. Without it, both are `unknown`.
- Name every reference file that could not be read.
- **Never** report a missing, `null` or unsupported value as not toxic. It is `unknown`.
- **Never** report `not toxic` with fewer than three independent sources that name the plant and the group; for grazing animals, three for horses and three for ruminants.
- **Never** state a toxicity fact from recall, and never cite a page you did not open.
- **Never** give treatment, first-aid or dose advice, and never say how long someone may wait.
- **Never** describe the result as verified, confirmed safe or cleared, or as the opinion of a professional.
- **Never** word a precautionary warning as a mere suspicion.
- **Never** map to or from `toxicity_severity`; it uses another scale.
- **Never** call a tool that changes state. Forbidden by name: `mcp__kamerplanter__confirm_care_task`, `mcp__kamerplanter__add_plant_diary_entry`, `mcp__kamerplanter__archive_plant`, `mcp__kamerplanter__set_plant_location`, `mcp__kamerplanter__create_site`, `mcp__kamerplanter__claim_diary_analysis`, `mcp__kamerplanter__submit_diary_analysis`, `mcp__kamerplanter__transition_plant_phase`, `mcp__kamerplanter__assign_species_phase_sequence`, `mcp__kamerplanter__assign_nutrient_plan`, `mcp__kamerplanter__record_feeding_event`, `mcp__kamerplanter__create_inspection`, `mcp__kamerplanter__clone_nutrient_plan`, `mcp__kamerplanter__set_nutrient_plan_phase_targets`, `mcp__kamerplanter__create_substrate_mix`, `mcp__kamerplanter__set_plant_substrate`, `mcp__kamerplanter__create_location`, `mcp__kamerplanter__create_plant`, `mcp__kamerplanter__create_planting_run`, `mcp__kamerplanter__create_succession_plan`, `mcp__kamerplanter__generate_succession_runs`.
- Report an absent tool as an explicit step result naming the tool. Never substitute another.

## Procedure

Run steps 1 to 5 for each species before starting the next.

### 1. Match the name

Read `.claude/skills/plant-toxicity-assess/references/name-matching.md` in full and follow it. It says how to look the name up, which plant an ambiguous name means, how to collect the synonyms, and how a statement about a variety, a nominal record, a shared or a misapplied name counts. Steps 2 to 6 use these definitions.

Carry forward: the accepted name, its rank, every synonym with its kind, and whether the given name is ambiguous. If the name is not matched, or the lookup service does not answer, judge nothing and say that this is not an all-clear.

### 2. Open the sources

Read `.claude/skills/plant-toxicity-assess/references/reading-sources.md` first: it says how to read a long list to its end and what each of these sources is known to hide.

Search with the scientific name and with common names in German and English. Try these first:

| Source | Covers | Where |
|--------|--------|-------|
| BfR list of particularly toxic plants | Children | `https://www.bundesanzeiger.de/pub/publication/cb9rFDxrsetJdU4RBZu/content/cb9rFDxrsetJdU4RBZu/BAnz%20AT%2002.07.2021%20B4.pdf` |
| Poison information centre Bonn | People, graded per plant | `https://gizbonn.de/giftzentrale-bonn/pflanzen` (each entry links to a page with symptoms) |
| CliniTox, University of Zurich | Animals, graded per species. Counts as covering children too, unless its pages for the plant were read in full and have no section on people | index of scientific names: `https://www.vetpharm.uzh.ch/GIFTDB/indexL.htm`; open the effects page through the link on the plant's `_bot` page |
| ASPCA Animal Poison Control | Dogs, cats, horses | one unpaged list per animal: `https://www.aspca.org/pet-care/animal-poison-control/dogs-plant-list`, `https://www.aspca.org/pet-care/animal-poison-control/cats-plant-list`, `https://www.aspca.org/pet-care/animal-poison-control/horse-plant-list` |

Then, where a group is still open: other poison information centres, veterinary faculties, the MSD/Merck manuals, peer-reviewed toxicology.

**A page counts only when you opened it.** A search snippet shows that a page exists and supports nothing. A page you could not open goes on the "not reachable" list. An abstract counts, marked `abstract only`; a title alone does not. A page that broke off counts only for what it shows, and goes on the same list as incomplete. An abstract or an incomplete page supports a hazard only, never an all-clear.

What you could not read can still block an all-clear; see `all-clear.md` in step 4.

Classify each opened source:

- **Reliable**: poison information centres for people or animals (such as Pet Poison Helpline), BfR, CliniTox, ASPCA, veterinary faculties, MSD/Merck manuals, peer-reviewed toxicology, or a body whose task is poisoning (say why it counts).
- **Supporting**: university extension services, botanical gardens, RHS. Counts toward an all-clear and, when it reports a hazard, prevents one. Never carries a warning alone.
- **Never sufficient**: Wikipedia, AI-generated text, shops, gardening portals, forums, and any page that does not say who wrote or published it.

Two sources that quote the same list or study, or that come from the same institution or author, are one source. If an institution contradicts itself, the hazard counts and both statements are shown.

### 3. Assign what each source says

Record per source: the plant name it uses, the group it names, hazard or no hazard, its own grade, the effects it describes, the plant parts, the compounds, and any condition ("only the seeds", "in exceptional cases").

**Which plant.** The definitions under "Names below the species" in `name-matching.md` come first. A statement about the genus counts in full for an `spp.` entry. For such an entry, a hazard stated for a genus that is a synonym of it (*Bryophyllum* for `Kalanchoe spp.`) supports a precautionary warning, naming that genus, and never an all-clear. A hazard stated for a former genus that is still accepted, or that is a synonym of another genus (*Scindapsus* for `Epipremnum spp.`), only blocks `not toxic`, because only some species came from it. Exception: the page shows by a species name, common name, picture or description that it means plants of the judged genus. Then it supports a precautionary warning, naming the former genus, and never an all-clear: a page that grades "Azalea" and shows garden azaleas warns for `Rhododendron spp.`. For a single species a statement about its genus, or about a genus it was formerly placed in, supports a hazard only, marked `genus level only`, and never an all-clear. A statement about the whole family does the same, marked `family level only`, for a single species and for an `spp.` entry. For a variety or subspecies other than a nominal record, a statement about its species supports a hazard only, marked `species level only`. A statement about a variety, subspecies or cultivar of the species supports a precautionary warning for the species, naming the variety, and never an all-clear. A statement about one species supports a precautionary warning for an `spp.` entry, naming the species. A statement about a sister species does not count for a single species. A common name without a species ("maple") does not count either; report it as a remark. A fungus growing on the plant counts as a hazard with that condition named; an applied chemical does not. A page that covers several plants counts for the plants it names. A trade hybrid without sources of its own is treated as a single species, so a genus statement supports a hazard only.

**Which group.** Nothing carries over from one group to another. General statements support a hazard for the groups they cover, always `precautionary` and marked `group not named`: "people" for children, "pets" or "small animals" for dogs and cats, "animals" for dogs, cats and grazing animals, "livestock" for grazing animals. They never support an all-clear. One exception: a poison centre's list for people names children, for a hazard only. For grazing animals, note which animal the source means: horse, cattle, sheep, goat, or another.

### 4. Set status and severity per group

| Status | Condition |
|--------|-----------|
| `toxic` | One reliable source reports a hazard. Basis `corroborated` when three independent sources, at least one of them reliable, each report a hazard for this subject (for a single species, not only its genus, family, parent species, or a variety or cultivar of it, where a nominal record and its species count for each other; for an `spp.` entry, not only its family or single species of the genus) and this group. For grazing animals: three for horses, or three for ruminants, and the report says for which. Otherwise `precautionary` |
| `not toxic` | All of these: three independent sources, at least one of them reliable, name this subject and this group and state that it is harmless; no reliable or supporting source reports a hazard; nothing in `all-clear.md` blocks it; every source in the step 2 table that covers the group was read in full. For grazing animals: three sources for horses and three for ruminants, where one source may count for both |
| `unknown` | Everything else |

If you hesitate between `not toxic` and `unknown`, it is `unknown`. Absence from a list of toxic plants is not evidence of anything. A test for one toxin, or "no reports found in the literature", is not a statement that the plant is harmless. A step 2 source you could not read in full may hold the hazard, so a group that would otherwise be `not toxic` stays `unknown`. A warning from another reliable source stands: the group is `toxic`. A step 2 source counts as read when its list or index was read and has no entry for the plant, or when CliniTox calls the plant non-toxic and its `_bot` page was read. Neither is evidence for an all-clear.

What counts as an entry for the plant in a list, and when a list counts as read, is in `.claude/skills/plant-toxicity-assess/references/reading-sources.md`.

**Before `not toxic`** for any group, read `.claude/skills/plant-toxicity-assess/references/all-clear.md` and meet every condition in it: the search for the opposite, the conditions on each source, and the findings that block an all-clear. Without that file no group is `not toxic`.

Harm that needs a condition, such as bloat or nitrate build-up, is a hazard; name the condition. Mechanical harm, such as spines or choking, is not poisoning; name it in the remarks. Needle crystals of calcium oxalate are poisoning, not mechanical harm.

Severity, only for `toxic`, and only from a reliable source (`not toxic` takes `none`, `unknown` takes a dash):

| Severity | Effects reported in this group | BfR | Bonn | CliniTox |
|----------|--------------------------------|-----|------|----------|
| `severe` | Death, organ failure, cardiac arrhythmia, respiratory failure, seizures, coma, paralysis, permanent damage, abortion | 3 | sehr giftig | stark giftig, sehr stark giftig |
| `moderate` | Persistent vomiting or diarrhoea, marked weakness, tremor, ataxia, or other effects that needed professional care | 2 | giftig | giftig |
| `mild` | Short-lived irritation of mouth, skin or gut | — | gering giftig | schwach giftig |
| `unknown` | The source says only "toxic" | — | — | — |

- Mark the origin: `graded` for a BfR or Bonn grade, or another source's own outcome grade. `derived` when you placed effects in the table, and always for CliniTox, whose grade says how little of the plant causes symptoms and not how bad they are.
- Where a CliniTox page describes effects, the effects decide; report its grade beside them.
- Where a CliniTox page describes no effects for this group, or none could be read, "schwach giftig" and "giftig" set no severity: they do not say how bad the outcome is, and a missing page may describe deaths. Without another source the severity is `unknown`, and the report shows the grade. "stark giftig" and "sehr stark giftig" still give `severe`. Effects you did see set a severity, at least as high as the grade. In every such case say that the CliniTox effects are missing or incomplete and that the true value may be higher.
- A CliniTox grade marked "speziesspezifisch" or "in Ausnahmefällen" sets no severity. Effects you did see then set it on their own, without the grade as a lower bound; if none could be read, the severity is `unknown`.
- Where a source other than CliniTox grades this group and also describes effects, place both and take the more cautious one: `graded` if the grade decided, `derived` if the effects did. Report the other beside it. Loss of consciousness counts as coma. Where only the grade could be read and not the entry's own page, the grade is a lower bound: say that the described effects are missing and that the true value may be higher.
- Effects that fit no row take the row whose effects are as grave as their worst part, and in doubt the higher one. Say so.
- A grade that spans two rows takes the higher one.
- Where sources differ, take the more cautious severity, graded or derived, and list the others with their sources. Add how often the severe outcome was seen, and under which condition ("after very large amounts"), where the source says it.
- Where a step 2 source that covers the group, or the page that set the severity, could not be read in full, say that the true value may be higher, unless it is already `severe`. Where a supporting source reports a graver effect, name it in the remarks.
- Edible parts change nothing. Name the toxic part, and beside it the edible one that could be confused with it. Where the toxic part is itself food for people, say so.

### 5. Read allergens apart

Contact allergen and pollen allergen: `yes`, `no` or `unknown`, each with sources. `yes` needs one reliable source. `no` needs three independent sources, at least one of them reliable, that name the plant and deny this allergy, and no reliable or supporting source that reports it. Before `no`, search the same names: for the contact allergen with "contact allergy", "contact dermatitis", "Kontaktallergie" and "Kontaktdermatitis", for the pollen allergen with "pollen allergy", "hay fever", "Pollenallergie" and "Heuschnupfen". Read `.claude/skills/plant-toxicity-assess/references/all-clear.md` before any `no`; its conditions and blocks apply to `no` as well, with this allergy in place of the hazard. Mark evidence that is genus level only; it never supports `no` for a single species. A food allergy goes into a remark. Irritation by a toxic sap belongs to step 4, not here.

### 6. Compare with the record

Where the `kamerplanter` server answers, read `.claude/skills/plant-toxicity-assess/references/record-comparison.md` and follow it: how to find the species in the catalog, which entries match, and what may be proposed to `nolte/kamerplanter`. Without that file, compare nothing and propose nothing. Where the server does not answer, name that as the result of this step and keep the judgement.

A stored value is what is being checked. **It is never a source.** A `null` or absent field means "no data", and a stored `false` may be the default, not an all-clear.

### 7. Report

Open with this notice, in the language of the report:

> On suspected poisoning, call the poison information centre, or for an animal a vet, before anything else. This judgement was compiled by an AI from the sources cited below. No toxicologist or vet has reviewed it.

Then per species:

```text
### <accepted name> (<synonyms used by sources>)

| Group | Status | Basis | Severity | Origin | Sources |
|-------|--------|-------|----------|--------|---------|
| Children | | | | | |
| Dogs | | | | | |
| Cats | | | | | |
| Grazing animals | | | | | |

- Grazing animals, evidence for: <animals> · no evidence for: <animals> · corroborated for: <horses, ruminants, both, or none>
- Toxic parts and compounds: <...>
- Edible parts that could be confused: <... or none found>
- Contact allergen: <yes | no | unknown> · Pollen allergen: <yes | no | unknown>, with sources
- Genus, family or species level only: <groups, or none> · Group not named: <groups, or none>
- Disagreements: <value and source each, or none>
- Remarks: <evidence that does not count and why, or none>
- Not reachable or incomplete: <sources, or none>
- Kamerplanter record: <stored value, "no data", "not in the shared catalog", "not in the catalog of tenant <name>", or "server not reachable">
- Proposal: <...>
```

Number the sources and list each once with its address, below the last species.

## Gotchas

- `get_species_info` returns `toxicity` as an explicit `null` since `nolte/kamerplanter` commit `3652cee4b` (2026-08-08), read in the server's source. An older server leaves the field out.

## Source

Governed by `spec/process/plant-toxicity-assessment/en.md`.
