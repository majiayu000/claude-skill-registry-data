---
name: nutrition-evidence-lookup
description: "Use when pricing a food or judging if it fits the diet."
metadata:
  hermes:
    tags: [nutrition, diet, research, estimation, evidence]
    category: health
    related_skills: [diet-tracker, personal-state-write-integrity, explain-tech-to-user]
---

# Nutrition Evidence Lookup

For questions of the shape *"ubi kayu bagus ke untuk diet aku?"*, *"berapa kalori X"*, *"apa jadi kalau
minum Y"*. The deliverable is a **verdict he can act on**, backed by real per-100 g values, with every
gap named. Not a Wikipedia summary, not a guess dressed in confidence.

## 0 — The context that decides the verdict

**Owner rule (2026-11-24, said angrily — obey it): Dexa is a side effect, not the subject.**

> "Aku cakap pasal diet la barua. Dexa tu bawa side effect jez bukan perkara utama dalam diet, faham tak barua?"

So: answer the diet question he actually asked — calories, protein, macros, deficit — **first and fully**.
Never open a diet reply with the steroid, never make low-carb / sodium / retention the spine of the answer,
never repeat a Dexa caution he has already acknowledged (§11.4). A steroid-related factor earns at most
**one clause in the data-quality section**, and only when it changes a number in the ledger (a sodium
estimate, a water-noise caveat). A diet answer that reads as a Dexa answer is a failed answer even when
all the arithmetic is right.

Before any food number, read the live state:

- **Dexamethasone phase** (`~/.hermes/dexa_taper.json`) — read it as a **tiebreaker, not the frame** (see the
owner rule above). If a phase is active, only two things are worth a line: protein floor **1.2–1.6 g/kg**
(muscle sparing) and a sodium figure when the meal is actually salty. Nothing else.
- **His goal is maximum deficit, not an intake target.** Never frame a food as "okay sebab masih dalam
  target 1,400 kcal" — that number is an app default, not his goal.
- **Portion policy = MAX-BOUND on mass**, not on density and not on unit count.

## 1 — Resolve the portion before pricing anything

Follow `personal-state-write-integrity` §8 (unit words) and §8b (size anchor). Sequence:
**physical anchor → grams → × kcal per 100 g → round up**. Skipping the anchor is what produced a
720 → 900 → 500 kcal swing on one buttermilk-chicken portion.

Geometric fallback for roots/whole items: `π r² h` (cm → cm³) × ~1.05 g/cm³, label it
"anggaran geometri, bukan timbangan".

**Owner sometimes gives literal dimensions instead of size words — use them (2026-11-20).**
"kentang 3 ketul ~1.1×1.1×1.1 inches": cube side 1.1 in = 2.794 cm → 21.81 cm³/ketul × boiled-potato
density ~1.04 g/cm³ (range 1.00–1.08) ≈ 22.7 g/ketul → 68 g for 3 → price at USDA boiled flesh
87 kcal/100g. Dimensions are owner data (exact); the density is the estimate — label which is which
and give the density range in grams. Same method for any cubed/whole item with stated dimensions.

**Small soup-chicken pieces ("5 ketul saiz halus ayam sup") have no house anchor** — estimate meat-only
mass as a RANGE (35–60 g for 5 small pieces was used 2026-11-20), price the midpoint at USDA
"chicken broilers/fryers meat only cooked stewed" 177 kcal/100g (P 27.3, F 6.71), store `kcal_range`,
label it **owner-attested size estimate**, and **do not ask for a weigh-in** — see §1b. Do not reuse
the fried/washed 200 kcal/100g house
density for soup chicken — no oil layer. If skin is present, fat rises materially; say so.

### 1b — A size cue is the final answer; never ask him to weigh (owner-locked 2026-11-20)

He portion-reports in size words ("saiz halus", "saiz kecil", "in the middle") and dimensions, precisely
**because he will not weigh food**. Asking again for grams is read as not listening:

> "berat ayam sup tu aku tak pasti la, **gila ke nak timbang. Aku dah cakap saiz halus kan?**"

Rules:

1. **Ask at most one portion question per item, and only when there is no cue at all.** Once he has given a
   size word, dimension, count or cup measure, that IS the attested input — close the item.
2. **Lock the midpoint, publish the range once.** Write `basis` as "owner-attested size estimate (`saiz
   halus`)", keep `kcal_range`, and put the range in the reply as a single line ("range 62–106 kcal, aku
   lock midpoint 84"). No follow-up question, no "confirm gram?" tail.
3. **Never propose a scale** — not as a suggestion, not as "for next time". Household scales are out of scope
   for this owner; a bathroom scale is used only for the weight trajectory.
4. **Volume words carry their own conversion** when the unit is standard: `1 cawan = 240 ml`, so
   "2 cawan saiz normal" = **480 ml** (air kelapa 2026-11-20: 88.8 kcal, P 2.16, C 19.2, F 0.48, K ~998 mg).
   Only ask when the vessel itself is ambiguous ("1 gelas" with no size), never after "saiz normal".
5. **Once locked, do not reopen the item in later turns.** Corrections come from him, not from a re-ask.

## 2 — Get a primary number, and read its data type

- USDA FoodData Central detail pages extract cleanly:
  `https://fdc.nal.usda.gov/food-details/<FDCID>/nutrients` — read the `Energy / Protein /
  Carbohydrate, by difference / Fiber / Total lipid / Potassium / Sodium` rows directly.
- **No FDCID yet? Query the API instead of browsing.** `scripts/usda_lookup.py "macaroni and cheese"`
  hits `https://api.nal.usda.gov/fdc/v1/foods/search` with the public `DEMO_KEY`. Verified 2026-11-19 from
  the VPS. SR Legacy reports **Energy in kJ** — mac & cheese = 686 kJ ≈ 164 kcal; divide by 4.184, never
  quote the kJ figure as kcal.
- **Check the data type before quoting.** `Survey (FNDDS)` entries labelled "cooked" often include
  cooking fat: cassava cooked = 191 kcal, fat 3.0 g/100 g, versus plain boiled ≈ 125 kcal, fat 0.3 g.
  When method matters, report both and say which one you used.
- **Reject aggregator rows with an unconfirmed serving basis.** Verified 2026-11-12:
  `malaysiancalorie.com` "nasi ayam buttermilk" = 180 kcal per 100 g with 5 g protein for a fried
  chicken dish, on a page that itself says *"asas saiz hidangan belum disahkan"*. That is not a data
  point, it is a page stub — say so and fall back to composition math.

## 3 — Sources that disagree get reported, not averaged

- Cassava GI: **46** (boiled with salt, Kenyan subjects with T2D) vs **74** vs **94 ± 11**
  (British Journal of Nutrition). Do not average to "71". State the spread and what it likely reflects
  (variety, cooking, population).
- Cassava kcal/100 g: **125** (boiled) vs **191** (USDA cooked) — a 50 % spread caused by cooking fat,
  not by measurement error.

Rule: quote the end of the range that fits his stated policy (MAX-BOUND → upper), say it is the upper
end, and show the lower one so he can see the swing.

**House-anchor override beats a fresh lookup (2026-11-20 miss).** Air kelapa already has a house row
(§7: 350 g · 66.5 kcal ≈ 19 kcal/100g) — I still ran a fresh web lookup, took an 18/19 midpoint, and
assumed 250 ml when the house portion is 350 g. For ANY repeat item, grep the log / §7 anchors FIRST;
only look up when no row exists. A **physical package label outranks both the anchor and the lookup** — §27. And when volume/portion is genuinely unreported, ask the one missing
number instead of silently assuming a glass size — the assumed volume doubles or halves the whole row.

## 4 — Composition beats headlines

A dish's calories come from **layers**, not from its main ingredient. Battered-then-sauced chicken is
the canonical case: battered fried chicken breast+skin = 260 kcal/100 g (mixed cuts 289), and buttermilk
adds flour coating, absorbed frying oil, then a butter + evaporated-milk sauce. The chicken carries the
protein; the three layers carry the calories. Say that explicitly — it is the difference between
"potong ayam" and "potong sos dan tepung", which is the actionable version.

## 5 — Mechanism questions ("B-complex tukar jadi tenaga ke?", "air cengkih pekat?")

Answer in three moves: **mechanism → evidence → what the evidence does not show.**

- B vitamins: coenzymes, not fuel. B1 as TPP drives pyruvate dehydrogenase (pyruvate → acetyl-CoA into
  the Krebs cycle). They enable conversion; they do not raise ATP demand, so surplus energy is still
  stored as fat. No trial shows B-complex produces weight loss. B6 UL = **100 mg/day** — relevant because
  his pyridoxine 30 mg is prescribed for isoniazid neuropathy, not for energy.
- Eugenol (clove): JECFA ADI **2.5 mg/kg bw/day** ≈ **157 mg** at 62.8 kg (≈ **147 mg** at 59.0 kg); one bud ≈ 0.1 g ≈ 10–15 mg
  eugenol (estimate). Clove **oil** (75–85 % eugenol) carries seizure and hepatotoxicity case reports;
  a kitchen-strength water decoction does not. A concentrated decoction of ~10 buds approaches the ADI,
  so "pekat" buys irritation risk, not benefit.
- Always separate *a supplement/extract trial* from *the kitchen preparation he is actually using*.
  The clove evidence is 250 mg polyphenol extract, n = 13, open-label, 30 days (PubMed 31064377) — not
  two cloves in hot water. Say the difference out loud.
- **Cinnamon, measured (2026-11-17).** Umbrella meta-analysis of **7 meta-analyses** (J Food Biochem 2022,
  **PMID 35365881**): body weight **−0.67 kg (95 % CI −0.99 to −0.35)**, BMI −0.45 kg/m², **waist
  circumference NOT significant** (−1.05 cm, CI crosses zero). Treat −0.7 kg as the ceiling, and say the
  trials used **1.5–3 g/day supplement** — a stick steeped in water has no dose study, so "it improves diet
  efficiency in many aspects" is an expectation the data does not carry.
- **Coumarin, not calories, is what caps cinnamon.** Cassia runs ~2–4 mg coumarin/g and the EFSA TDI is
  **0.1 mg/kg bw/day** → at 59 kg that is **5.9 mg/day ≈ 2 g cassia ≈ one stick**. Two or three cups a day
  already exceed it, and his liver is co-loaded by **isoniazid + rifampicin** (both hepatotoxic) → prefer
  **Ceylon (*Cinnamomum verum*)** and ≤1 stick/day. State plainly that this is a safety line, not a weight
  line — otherwise it reads as another diet lecture.

- **Glycemic endpoints, measured (2026-11-25).** Nutr Rev 2025 meta-analysis (**PMID 38917435**, 28 RCTs,
  3054 T2DM): FBG **−15.26 mg/dL** (≈ −0.85 mmol/L, I² 88 %), postprandial **−39.22 mg/dL** (I² 100 %),
  HbA1c **−0.56 percentage points** (the abstract prints "mg/dL" — call the unit typo out), HOMA-IR −0.76.
  Best effects in capsule form at **≤2 g/day**. AJCN 2024 CGM crossover (**PMID 38290699**, n = 18,
  prediabetes, **4 g/day**): 24-h glucose lower, peak 9.56 vs 11.73 mg/dL — magnitude ~2 mg/dL, single
  small trial. Both are powder doses, so a stick steeped in water still has no dose study.
- **Clove has no human glycemic trial — report a data gap, not a verdict.** PubMed `clove AND blood
  glucose AND humans` surfaces *Syzygium cumini/jambolanum* (different plant) and homoeopathic tincture
  studies; `eugenol AND glycemic AND randomized` = 0 hits. Say "tiada bukti kajian manusia", never
  "terbukti tak berkesan" and never "tradisional jadi mesti jalan".

Dose math, sources and the exact reply shape: `references/supplement-claims-cinnamon-clove-20261117.md`.
Glycemic endpoints, the clove evidence gap and the oat-cooking comparison: `references/oat-cooking-method-and-glycemic-herbals-20261125.md`.

## 6 — Answer shape

1. **Verdict on line one** ("tak optimum untuk diet kau sekarang — boleh, tapi treat macam nasi").
2. Numbers next, each with unit and basis.
3. The mechanism/why in plain BM, short clauses.
4. **Data gap section** — which figures are estimates, which sources conflict, what you could not verify.
5. Links at the very end, one line.

Layout discipline lives in `explain-tech-to-user` (WhatsApp v4, 2026-11-12): separators, one item per
line, unit on every number, arithmetic in labelled steps.

## 7 — Reuse the house anchor before looking up anything new (2026-11-14)

`~/.hermes/diet-log.json` already holds normalised values for the foods he eats repeatedly. For a repeat
dish, **price it from the house anchor, not from a fresh web figure** — a fresh lookup that lands 12 % away
on the same plate makes his own history non-comparable, and the log has to stay internally consistent.

House values in force (grep the log before trusting this list — it drifts):

- Ayam masak merah, dada/isi, 1 ketul standard, dicuci & diperah — 43 g · **90 kcal** · P 12.5 · C 1.5 · F 3.8
  (≈ 209 kcal / 100 g, already includes oil absorbed + sauce residue)
- Tempe air fryer, portion "usual" — 30 g · **60 kcal** · P 5.5 · C 2.5 · F 3.5
- Timun 5 hiris — 40 g · **6 kcal**; tomato saiz besar separuh — 90 g · **16 kcal**; baki 2 potong — 60 g · 11 kcal
- Telur rebus 1 biji — 50 g · 78 kcal; air kelapa no sugar 350 g · **66.5 kcal** · P 2.45 · C 12.95 · F 0.7
- **Mayonis Kimball** (label rasmi kimball.com.my, read 2026-11-24) — per 100 g: **644 kcal · P 0.7 · C 12.9
  (gula 9.8) · F 65.5 · Na 543 mg**; printed serving 15 g = 97 kcal / F 9.8 / Na 81 mg. Use this over the
  generic USDA 680 kcal / 74.9 g-fat figure — the brand is 10 % lower fat and is what he actually eats.
- **HK SPI v2 soy isolate** panel (photo 21 Nov) — per 100 g: 370 kcal · P 86.6 · C 0.7 · F 2.3 · Na 861 mg;
  scale 6.43 g per level sudu besar (7 sudu ≈ 45 g).

Procedure for a dish with no row yet: **scale the nearest anchor by mass, keep its per-100 g density, state
the anchor.** Worked case — *ayam masak kurma dada saiz kecil, dicuci*: no prior row → take the washed
masak-merah density (209 kcal/100 g), size it at 30 g for "saiz kecil" (vs 43 g standard) → 65 kcal · P 8.7,
and label it ESTIMASI with the anchor named. Do not invent a coconut-curry per-100 g figure with no basis.

**His size words for a fried-chicken portion (2026-11-17).** `saiz kecil` ≈ 50 g for ayam goreng dicuci
(house anchor 100 kcal · P 15); `saiz sederhana-standard (in the middle)` ≈ **70 g** at the same 200 kcal/100 g
density → **140 kcal · P 21.0 · C 1.4 · F 4.9**. When he says "in the middle", take the midpoint of the
*masses* he has used before, not the midpoint of the kcal totals.

**An unlogged fried-chicken variant: adjust the DENSITY, keep the anchor (2026-11-22).** *"ayam goreng
berempah 3 ketul saiz standard"* had zero rows in the log. Do not invent a berempah panel and do not fall back
on a marketplace figure: start from the fried-isi house density (200 kcal/100 g, which assumed **dicuci &
diperah**) and move it for the cooking difference only — berempah is coated/bumbu and he did **not** say dicuci,
so +15 % → **230 kcal/100 g · P 20 · C 6 · F 14**. Portion: 3 × **65 g edible** ≈ 195 g → **448.5 kcal ·
P 39.0 · C 11.7 · F 27.3**, range 345–552 kcal on the row.

- **`saiz standard` with no `isi` word is a bone-in piece (~90 g gross → ~65 g edible), not boneless breast.**
  Say the axis in the reply: if he later confirms all-boneless *isi*, the same 3 pieces rise 25–35 % and the
  window total goes ~479 → ~600 kcal. One offer line (*"kalau isi tanpa tulang, bagitau sekali"*) is allowed;
  re-asking for grams is not (§1b).
- Defensible density moves, applied one at a time, never stacked blind: **+10–15 %** coating/bumbu (+ no
  washing), **−20 %** dicuci & diperah, **+40–90 kcal** if he says *goreng* on a vegetable he reported plainly.
- Plain `kubis` with no `goreng` word → **25 kcal/100 g**, 100 g lauk serving; `daun ulam` mixed ≈ 35 kcal/100 g
  (pegaga anchor), 15 g ≈ 5 kcal.
- Same recipe for kunyit, kari-style dry rub, or any `goreng + <spice>` variant with no row: name the base
  anchor, name the % move, put the swing in `uncertainty`.

**A dip into already-logged sambal is not a second portion.** *"aku makan cicah sambal tadi"* → assume the
same 15 g row from the earlier window: do not add a second sambal line, and do not silently ignore it either.
Record the assumption in the entry (`sambal_note`) and in one reply line ("aku andaikan sambal sama, bukan
portion baru"). A fresh bowl reported later gets its own row then.

### Pisang mamak / berangan is a DESSERT banana — do not reuse the plantain proxy (2026-11-27)

When he names the type (*"pisang mamak"*, berangan, rastali, embun), the plantain/ABB 122 kcal per 100 g
figure used for *pisang abu mentah* is the wrong class. Ripe dessert banana runs **89 kcal/100 g**;
ripeness pushes a sweet berangan toward **~100–110**. Convention now in force:

- *pisang mamak / berangan masak, saiz besar* → flesh **130 g/biji**, density **100 kcal/100 g** → 260 kcal,
  P 2.9, C 59, F 0.8, fiber ~6.8 for two — publish the band 231–317 kcal on type + ripeness, log the midpoint.
- Keep plantain 122 kcal/100 g only for **pisang abu mentah**; never use it to price a mamak banana.
- The 25 Nov entry priced a generic *"pisang saiz besar"* at plantain density (183 kcal/biji). That row is
  not comparable to the 27 Nov berangan row — when a later message names the variety, say which density the
  earlier entry used instead of silently averaging the two.

### Starchy cooking banana (pisang abu) — proxy density, no house anchor (2026-11-17)

`pisang abu mentah` has no row in the log and no Malaysian panel that extracts cleanly. What worked:

- USDA FDC `food-details/1105314` is **ripe dessert banana**, not this cultivar, and the local figures that
  do surface split for *ripe dessert* banana: **103 kcal** (botaniku.my) vs **116 kcal** (Wikipedia BM citing
  a local study) per 100 g. Neither describes an ABB cooking banana eaten unripe, so neither is the answer.
- Best available proxy: **plantain / cooking banana, raw — 122 kcal · P 1.3 g · C 32 g · F 0.4 g per 100 g**
  (`nutritionvalue.org/Plantains%2C_raw_nutritional_value.html`, a USDA SR mirror, read 2026-11-17). Quote it
  as *plantain proxy, MAX-BOUND*, and say out loud that pisang abu is ABB, not true plantain.
- Logged 195 g isi (3 × 65 g) → 237.9 kcal · P 2.5 · C 62.4 · F 0.8 → 64 % of the day's kcal from one item.
  That carb share is the verdict line, not the calorie total.

Rule: variety with no primary entry → take the **closest composition class at the upper end**, name the
substitution in `basis`. Never average the two local dessert-banana figures into a "115 kcal" that belongs
to neither cultivar.

### Photo and text disagree on count → log the text, say it out loud (2026-11-17)

Plate photo showed **2** bananas, his message said **3 biji**. The text is owner-attested; a photo count is
not (occlusion, one already eaten, cropped plate). Log per the text, put the discrepancy in `data_quality`,
and spend one line in the reply on it ("foto tunjuk 2, aku ikut teks kau"). Silently matching the photo
understates the day; silently ignoring it hides that you noticed.

### Anchor kcal will not equal 4P+4C+9F — report the delta, do not rescale

Item kcal comes from house anchors / per-100 g densities; macros come from a different table, so the two
disagree slightly (2026-11-17: anchors 431.2 kcal vs 457.6 from 4P+4C+9F = +26 kcal, 6 %). Keep the anchor
total as primary, write a `macro_kcal_check` block with both numbers and the delta, and never quietly adjust
macros to make the arithmetic close.

### Branded product with no reachable panel

Sometimes the composition class is the best available evidence. Yogurt case, 2026-11-14: Fernleaf's
official product page carries no nutrition panel; OpenFoodFacts returned nothing usable; the grocery page
was JS-rendered and yielded no text. Correct move — fall back to the composition class (*plain low-fat,
no added sugar ≈ 80 kcal/100 g, MAX-BOUND*), still name the gap in the reply ("panel Fernleaf tak dapat
disahkan — guna est plain low-fat"), and keep going. Do not stall the whole meal report on one branded item,
and do not invent a panel figure to look precise.

### Tincture / drops sold through a reseller page (ISEPRESS, 2026-11-19)

He uses a 50 ml "titisan" product (air zamzam, garam kristal Hunza, amber pine cypress, kurma, saffron,
gum arabic). Rules that came out of it:

1. **He pasted the URL — fetch his link first.** Searching first and then admitting the search stack was
   degraded drew *"Isepress tu kau cari laaaa betul betul. Takkan tak jumpa??"*. Read the page he sent,
   then corroborate with marketplace listings.
2. **Reseller page ≠ official.** `isepress.com` is an affiliate site with its own disclaimer; the brand is
   REA International. State which one you read.
3. **Identity comes from the marketplace listing, panel stays missing.** Lazada/TikTok Shop listings gave the
   six ingredients; no page anywhere carries a nutrition panel → that is the Data Gap to name.
4. **Dose math for drops:** 5 titis ≈ 0.25 ml of a mineral/date-extract/gum-arabic liquid → **<2 kcal,
   practically 0**, labelled UNVERIFIED in `basis`, never as a label reading.
5. **Marketing claims are testimonials, not evidence** ("neutralkan racun", stroke/gout/thyroid/cancer cure
   lists). One flat line, then the actionable part: no published panel, no dose QC, and his liver is already
   co-loaded by isoniazid + rifampicin. Do not turn it into a lecture — 5 drops is not a calorie problem.

### A product identity you already resolved is a house anchor — grep before searching (2026-11-24 miss)

ISEPRESS came up again and I ran a fresh web search that returned only a TikTok account and a Facebook page,
then logged it as an unnamed "DATA GAP". He had told me what it was on 19 Nov and it is written in
`references/tincture-and-total-shock-20261119.md`. His reply: *"iSEPRESSS tu titisan air. Aduhhh, dah berapa
kali dah aku mentioned dekat kau ni, sebelum ni kau dah tau dah pasal ni."*

Rule: **when a product appears that is not a generic supermarket item, grep before you search.**

1. `diet-log.json` meal rows — `re.search(name, item, re.I)` across all days (this is also §7's house-anchor rule).
2. This skill's `references/` directory — `grep -ri "<product>" ~/.hermes/skills/health/`.
3. `session_search("<product>")` last, for identity context that never got written down.

Only if all three are empty does a web lookup become the next step — and then fetch the URL he gave before
searching (§ISEPRESS rule 1). Identity facts that recur (ISEPRESS = pati titisan air, ~0 kcal for 7 titis)
belong in `/home/ubuntu/.hermes/memories/` so the next session starts knowing, not in an apology paragraph.
A repeat identity miss is a memory-write trigger, not just a log correction.

### Retailer page blocked → separate *identity* from *panel* (2026-11-14)

`watsons.com.my` product pages returned **403 Access Denied** to extraction (both the MY and HK URLs),
even though search snippets from the retailer's own domain were readable. Split the question in two:

1. **Identity — answerable.** The brand's own listing text (via search snippet) stated the active
   ingredients: *Watsons Effervescent Vitamin C 1000mg + Zinc 10mg (MAL item)*. That resolves *which
   product he means* and is quotable as "produk disahkan, active ingredients dari listing pengeluar".
   Unblocked agent access to the page is not required for this step.
2. **Panel — still a gap.** The same product's marketplace listing (Lazada MY) gave the ingredient
   order: Vitamin C, Zinc, Citric Acid, **Sodium Bicarbonate**, Inulin, Orange Flavour, Macrogol 4000,
   **Sucralose**, Red Beet, beta-Carotene. That is enough to establish *no sugar/glucose sweetener* →
   ~2 kcal stays a labelled **estimate**, not a label reading. It cannot quantify sodium bicarbonate →
   report sodium as **UNQUANTIFIED**, explicitly.

**Never let active-ingredient mg turn into a calorie claim.** "1000 mg vitamin C + 10 mg zinc" says
nothing about kcal; the kcal comes from the excipients (sweetener, acid, bicarbonate).

**On an active Dexa phase, the unquantified sodium matters more than the 2 kcal** — bicarbonate plus a
sauced dish is a retention input on a day he already took 5 mg. Flag it there, and do not add salt advice
on top of it.

Third fallback if both are blocked: an equivalent product in the same house brand / same dose form
(HK 30's version carried the same 1000 mg + 10 mg line) for identity only — never for kcal.

Portion unit anchor for his phrasing: *"5 sudu saiz sudu merah Mixue"* ≈ 12–15 g per spoon → MAX-BOUND 75 g.
Unknown item identity ("pisang masak kecil, aku tak sure nama") → state the uncertainty and MAX-BOUND the mass
(60 g for a small ripe banana) rather than picking a neat-looking variety number.

**Sandwich "pair" = 1 keping roti, not 2.** Owner's own definition (corrected 2026-11-11): one pair is
one slice cut into two triangles. So "1 pair sandwich telur" = 32 g wholemeal bread ≈ 78 kcal **plus**
the filling, i.e. half a full sandwich's filling (≈ 0.5 egg + 7.5 g mayo ≈ 90 kcal, MODELED). Watch for
the log drifting here: the 12 Nov entry priced bread only (157 kcal for 2 pair) and never counted filling,
while 11 Nov counted bread + filling separately — when today's entry is stricter, say so in the basis so
the history stays comparable.

## 8 — Nutrient-per-kcal: when he justifies a food by a nutrient (2026-11-17)

He said: *"target aku makan pisang tu untuk potassium intake je, bukan carbs sangat"*. Do not answer
"banana okay" or "banana salah" — price the **nutrient against calories**, because that is the trade he is
actually making. A nutrient claim can be true and the choice still inefficient; both halves go in the reply.

Worked case, pisang abu mentah 195 g isi (K per 100 g: plantain raw 499, tomato 237, timun 147,
air kelapa ~250 est; reference intake ~3500 mg/day):

- Pisang abu 195 g — 973 mg K / 237.9 kcal = **4.1 mg K per kcal**
- Tomato 90 g — 213 mg K / 16.0 kcal = **13.3 mg K per kcal**
- Timun 50 g — 74 mg K / 7.5 kcal = **9.8 mg K per kcal**
- Air kelapa 350 g — 875 mg K / 66.5 kcal = **13.2 mg K per kcal**

Verdict shape: the claim is true (973 mg = 28 % of 3500 mg) but density per calorie is ~3× worse than
tomato / coconut water — he pays 238 kcal for K that ~85 kcal of tomato + coconut water supplies. Frame it
"logik kau betul, pilihan tu mahal", never "salah".

Sugar caveat that belongs in the same answer: plantain raw carries **15 g sugar / 100 g** (→ 29 g on 195 g),
and **skin berbintik = starch already converted to sugar**, so a ripe-looking fruit sits *above* the "raw"
panel. Sugar is not poison — post-fast carbs refill glycogen — so the honest line is a shared verdict with the
uncertainty named, not a scare.

## 9 — "Berapa berat timbangan aku malam ni?" → model the water book, never one number

A scale reading is fat + water + glycogen + gut content. Over a 2-day window fat change is small
(2 × 1200 kcal ÷ 7700 ≈ 0.31 kg) while water swings dominate, so a single predicted number is false
precision. Give a **range plus labelled arithmetic**:

1. **Baseline** = watch type=8 `body_weight_kg` + `body_weight_measured_date`. Quote the measurement date;
   never present a 2-day-old weight as today's.
2. **Fat change** = cumulative deficit ÷ 7700 kcal per kg.
3. **Glycogen + bound water** = g carbs × 1.0 (glycogen) + ~3 g water per g glycogen (70 g carbs → ~280 g).
4. **Sodium retention** = 300–800 g when the day flips from low-sodium to belacan / ikan bilis / fried;
   active Dexa amplifies it. State the width rather than hiding it.
5. **Gut content** = 300–700 g if he weighs after the meal.
6. Net = baseline − fat + glycogen water + sodium + gut (17 Nov: 59.0 → **59.6–60.5 kg**, midpoint 60.0).

Then name what keeps the range wide (what time he weighs, whether the baseline was morning or evening,
fluid intake unreported) and offer the comparable measurement instead: **morning, fasted, after toilet**
(17 Nov projection for that: 59.1–59.7 kg). Label it *modeled, bukan ukur* — and lead with "naik 0.6 kg tapi
itu bukan lemak", because the number itself is what he will react to.

## 10 — "Strategy aku ni legit tak?" (refeed, cheat day, diet break) — judge the protocol, not the vibe

When he defends a tactic in his own words (*"aku nak sembangkan body tolerance … hujung minggu lepas ambil
sedikit tinggi calories … not sure if it is legit"*), the job is to separate three things: **the studied
protocol**, **what he actually did**, and **what the evidence does not cover**. Never answer "betul" or
"salah" on the tactic as a whole.

- Strongest citation for diet breaks: **MATADOR, Byrne 2018, Int J Obes, PMID 28925405** — 33 % restriction
  for 16 weeks, INT arm alternating 2-week ER with **2-week energy-balance** blocks → **−14.1 kg vs −9.1 kg**,
  adjusted REE −360 vs −749 kJ/d. Name the design detail that decides the verdict for him: the break was
  **maintenance, not surplus**.
- Always attach the mismatches: population (BMI ~34 obese men, n=51) vs his BMI ≈ 23.9; his own 21-day
  average intake (~816 kcal/day) which is crash-diet territory with steroid-driven catabolism.
- Counter-evidence that appeared only as a search snippet gets labelled unverified — do not present the
  field as consensus in either direction.
- End with his corrected version priced in his units (maintenance kcal range, protein 1.2–1.6 g/kg, carb-high /
  fat-moderate / sodium-controlled), because "diet break" for him is a muscle-sparing move, not a metabolism
  reset.

Worked case, exact quotes and the full caveat list: `references/refeed-and-diet-break-evidence.md`.

## 11 — He states a deliberate strategy you would advise against (2026-11-17)

Trigger: he defends a plan in his own words and it conflicts with clinical caution (crash diet during an
active Dexa taper). What went wrong that night: I answered the *tactic* twice, framed the risk as if the
decision were inadvertent, and got **"Kau apahal? Aku memang target nak buat crash diet, jadi apa masalah
kau?"** An otherwise correct evidence answer was then dismissed. This section is the repair.

1. **Restate his plan first, in his words, numbered.** He asked "Fahamkan betul betul each of my words" —
   a summary in *your* vocabulary reads as not listening. Use his phrasings (crash diet, "slightly normal",
   the fear list, the unavoidable exceptions), and let him correct the paraphrase before you critique it.
2. **Never frame a chosen strategy as ignorance.** The actual complaint was "kau tulis macam kau tak tahu
   plan sendiri". Acknowledge it is deliberate, then attack only the mechanism that changes an action.
3. **One disagreement per turn, aimed at the single lever.** Inside his own crash plan the only lever that
   survives is the protein floor: 1.2 g/kg ≈ 71 g at 59 kg costs ~283 kcal → still only 35 % of an 800 kcal
   day, i.e. fixable *without* touching his deficit. Show it as a worked plate (3 telur + 2 ketul ayam +
   tempe 60 g + tomato + timun = 678 kcal, P 73.9 g), not as a principle.
4. **Say once, then stop.** After he has acknowledged a caution, later turns log the numbers without
   repeating it. He explicitly does not want the same paragraph every meal; repeated warnings read as
   nagging and cost you the next correction too.
5. **When he corrects a restatement, quote his version back verbatim and accept it.** 17 Nov: point 4 was
   corrected to *"balance kesihatan — berat masih turun atau maintain — plus kurangkan risiko penyakit
   sedia ada"*; "bukan lagi pasal berat" was wrong. Misquoting a settled plan is the same failure class as
   inventing a number.
6. **Separate "cannot be won" from "should not do it".** Water loss on Dexa is hormonal, so it is a
   *feasibility* statement (do not count water into a kg target), not a second moral warning.
7. **Close by naming the contract**: what you will stop (repeating the caution), what you will keep (logging
   and arithmetic on request). Persisting his doctrine (targets, phases, refeed cadence) is **gated** — he
   asked for it to live outside the chat, then required a review brief *before* any write. Never encode his
   numeric targets into a skill from a single chat turn; wait for the explicit approval.

## 12 — "Kenapa harga jauh beza?" → price the active ingredient, then reframe (2026-11-19)

Trigger: he compares two products he does not understand (soy vs whey protein) and asks why one costs far
more, while saying he is a beginner. **Beginner framing does not mean simplifying away the numbers** — he
asked to be explained properly, so keep the full arithmetic and put the plain-language mechanism beside it.

1. **Convert to price per gram of active ingredient before comparing anything.** `RM per g protein =
   price ÷ (pack grams × protein fraction)`. Pack price hides filler weight and tub size.
2. **Build an apples-to-apples pair inside one store** before claiming which category is expensive. Myprotein
   MY sells both → controls brand, import and retail markup: soy RM229.32/kg vs whey RM421.11/kg = 1.84×.
3. **Then check the budget tier of the same category** on a marketplace. Budget whey lands at
   RM0.125–0.163/g protein vs premium soy RM0.255/g — so the popular framing ("soy cheap, whey expensive")
   is **false**; the driver is brand tier, not species. Lead with that reframe; it is the answer he needs.
4. **Quality scores come after the price math, never instead of it.** PDCAAS saturates at 1.0 for both, so
   quote DIAAS (whey isolate 1.09 vs soy isolate 0.90–0.91) and leucine (≈10.5 vs ≈8.0 g/100 g protein:
   2.5 g leucine = 24 g whey protein vs 31 g soy protein).
5. **Attach his context**: protein floor 1.2–1.6 g/kg (72–96 g at 59.8 kg), no reported interaction with his
   TB regimen (general reading, not a pharmacist consult), and the adherence point — a cheaper powder he will
   not drink consistently is the expensive option.
6. **Whole foods are cheaper per g protein — say it without inventing RM figures** for groceries not verified
   that day. Label assumed protein percentages and name the unverifiable price (soy 1 kg own-listing behind a
   login wall) in the data-gap section.

Retail price harvesting that worked (Shopee related-listing trick, Myprotein per-kg block) and the full
19 Nov 2026 price set: `references/supplement-price-comparison-20261119.md`.

## 13 — He reacts to the total with shock ("wtf, it is already 801 kcal??") → decompose, do not defend

A meal total that looks too big for the plate is a **reporting** problem, not an arithmetic problem. 2026-11-19:
berbuka meal priced at 801 kcal drew *"wtf, it is already 801 kcal consumed?? What the heck."* The answer that
worked was a ranked decomposition, not a restatement:

```
• Ayam 2 ketul — 200 kcal
• Roti sandwich + inti + mayo — 175 kcal
• Pisang abu 2 biji — 159 kcal
• Tempe double — 120 kcal
• Makaroni (dah turun ke 40 g) — 70 kcal
• Telur hancur + mayo — 60 kcal
→ 4 item atas saja = 654 kcal, 84% dari total
```

Rules:
- **Rank by kcal, not by the order he ate.** The four heaviest lines explain the total; the rest are noise.
- **Say which items carry it and why** (goreng + mayo + pisang), so the number stops looking like a jump.
- **State that it is the whole meal, not an addition** — he reads "800 kcal consumed" as extra on top of
  something else.
- If his reply also carries a correction ("2 sudu besar tak penuh", "5 titis bukan 3"), re-price *then*
  restate the new total in the same message (801 → 783) and log it; do not leave two totals live.
- Never re-argue the arithmetic or drop the number because it was challenged.

## 14 — "Kalau defisit kekal ~1k–1.4k, berapa berat aku hujung Disember?" — projection with dates (2026-11-19)

A dated weight forecast is arithmetic he can check, not a promise. Give **three scenarios inside his own
band**, the arithmetic for each, and the dates his 50 kg target lands.

1. **Days first**, from today to his named date (19 Nov → 31 Dec = 42 days).
2. **1 kg fat = 7,700 kcal.** `kg lost = deficit × days ÷ 7,700`.
   At 1,000/1,200/1,400 kcal: 5.45 / 6.55 / 7.64 kg → **53.6 / 52.5 / 51.4 kg** from 59.0 kg.
3. **Rate per week**: `deficit × 7 ÷ 7,700` → 0.91 / 1.09 / 1.27 kg/week. Quote this next to the total so a
   wrong weekly rate is visible immediately.
4. **Date to his goal** per scenario: `kg to go × 7,700 ÷ deficit`. From 59 → 50 kg: ~27 Jan / ~15 Jan /
   ~7 Jan 2027. This is the answer to "boleh tak sampai 50 kg by 1 Jan" — three dates, not one verdict.
5. **Say it is MODELED** in the same line as the numbers.

Do not over-claim on BMR drift: if the *deficit* is held constant, the falling BMR shows up as falling intake,
so the projection barely moves (iterating `BMR = 10w + 851.25` plus the PAL floor changed the 42-day result by
<0.05 kg). Say that plainly instead of warning that metabolism will stall the plan — the real wobble is water.

**Caveats that belong in the same message, one line each:**

- Scale noise ±1–2 kg (sodium, glycogen, gut).
- A dexa dose step-down (4 mg → 3 mg on 2 Dec) pushes water out — the scale can drop faster than fat, and he
  should not read that as a bonus.
- Under-logged days shrink the real deficit; the forecast then overstates loss.
- The protein floor **scales with the new weight**: 1.2 g/kg at 53 kg = 63.6 g, not 71 g.

**A deficit computed midday is a snapshot, not the day's number (2026-11-27).** Logging a berbuka window at
17:20, `latest.json` was `fetched_at 15:00`, `device_active_kcal 31.4`, so TDEE came out 1,657 kcal
(PAL-floor rule). Label it *"snapshot 15:00, TDEE akhir hari akan naik"* and say the 23:50 sync rewrites
`burn` and `deficit_uniform`. Never present a mid-afternoon deficit as final, and never quote a TDEE that
still has the entire evening missing without that caveat. The intake side is complete; the burn side is not.

## 15 — "Ni kan carbs? Patut ke aku makan?" — judge it against the day, then re-aim at protein (2026-11-20)

He questions a carb item mid-plan ("This oat is also 'carbs' kan? Patut ke aku buat macam ni eh?"),
usually after I pushed protein. Answer is neither "yes it's carbs, avoid" nor "carbs are fine" — it is the
**carb budget already in the log**, the **glycemic load of the portion**, and a **rice-equivalent** he can
picture.

Worked case: 4 tbsp Captain Oats Instant (22.2 g) in 2 eggs, dry-fried, on a zero-training day.

- Carbs 15.6 g, fiber ~2.2 g → **net 13.4 g**; oats kcal from carbs only 62 kcal of a 247 kcal meal.
- **GL ≈ 7.3** (`GI ~55–60 × net carbs / 100`) → low (<10) — the portion is too small to matter.
- **Rice equivalent:** 15.6 g ÷ 28 g carbs per 100 g cooked white rice ≈ **56 g nasi** (~⅓ small cup) — and
  oats bring fiber that rice does not.
- **Day budget:** 34 g + 16.7 g ≈ **51 g carbs**, still inside the <100 g low-carb band used on Dexa.
- **Training day vs rest day does not change this verdict.** He pre-empted with "harini aku confirmed tak
  cycling or bersenam": verify against `latest.json` (`workouts: []`, active kcal, steps), then say plainly
  that a 15 g carb portion is not what moves fat either way — the lever is protein.
- **Close on the protein number**, not on the carbs: meal P 15.7 g, day 44.7 g = **0.76 g/kg** vs the
  1.2–1.6 g/kg floor. Offer the swap that fixes it (2 tbsp oats + 3 eggs → P ~19 g, carbs ~9 g; or keep
   the oats and add 60 g tempe → +11 g P).

Do not turn this into a carb-shaming answer, and do not let "it's low-carb so it's fine" end the reply — the
carb question is answerable in three numbers, then the answer must redirect to the protein gap.

## 16 — "Dia tak sediakan sudu" — price the label's own household measure (2026-11-21)

Trigger: a new protein/supplement pack arrives with a panel but **no scoop**, and he asks how much to
use ("dia tak sediakan sudu"). Do not estimate and do not ask him to weigh — the label almost always
carries a household measure (`7 sudu besar rata = 40 g`). Convert it once, then quote per spoon.

1. **Re-derive the serving column before quoting it.** `per 100 g × serving fraction` must equal the
   printed per-serving line: 370 × 0.4 = **148 kcal**, not the 149 an automated image pass reported.
   When the two disagree beyond rounding, quote the arithmetic and say which one you used.
2. **One spoon = serving grams ÷ spoon count**, then × the panel fraction — 40 g ÷ 7 = 5.71 g powder →
   4.95 g protein, 21 kcal, 49 mg Na. Publish a 3/4/5/7-sudu table so he can choose without maths.
3. **Rata vs bergunung is the entire error bar.** Soy isolate is ~0.38 g/ml loose; a heaped spoon or a
   settled/compacted bag puts 45 g+ on the same "7 spoons". Say it in one line. When he reports a
   heaped count but attests it equals **≥N level spoons**, log the **floor** (N × 5.71 g) — never a
   guessed higher mass, and never a re-ask about weighing (§1b still applies).
4. **"Botol aku 700–800 ml, berapa sudu?" → the vessel does not set the dose.** Two separate questions:
   (a) *consistency* — the label ratio is 40 g per 400–600 ml = 6.7–10.0 g/100 ml, so 700 ml ≈ 47 g
   (8 sudu) and 800 ml ≈ 53 g (9 sudu) at the thin end, 12 sudu at the thick end; (b) *protein wanted*
   — 7 sudu = 34.6 g protein in 148 kcal is the best protein-per-kcal point (4.3 kcal per g protein).
   Recommend by protein target, then describe what consistency follows; never scale powder up just to
   fill the bottle ("air tak patut tentukan dos").
5. **Place it against the day additively and say so.** Baseline 58.6 g protein/day + 34.6 g = ~93 g =
   1.58 g/kg at 59 kg → already the top of the 1.2–1.6 g/kg floor. Attach the substitution caveat: if
   the shake replaces eggs/chicken, the day total does not move.

Panel, spoon table, both bottle scenarios and the logged menu: `references/protein-powder-portioning-20261121.md`.

## 17 — "How the math gonna be, each and total?" → ONE complete ledger (user correction 2026-11-23)

He asked for the arithmetic of a planned window plus the day. I sent per-item kcal, a window subtotal and a
day total — and got: **"Kau tulis betul betul la lancauuu, tak lengkap la barua, dan tak jelas sangat."**
The numbers were right; the *ledger* was incomplete. Never answer this class in pieces.

Contract — every reply that prices a day or a window carries all of these, in this order:

1. **Per item, all four macros** — `name + grams · kcal · P · C · F`. A kcal-only row is the defect he
   called out. One item per line, unit on every number.
2. **Group subtotals** — logged items, then the planned window, each with its own kcal/P/C/F line. Never
   blend a hypothetical meal into the logged total without saying which is which.
3. **Day total under EVERY scenario** when one input is unknown. Oil is the canonical one: 0 g / 1 tsp (45
   kcal) / 1 tbsp (135 kcal) → three totals and three deficits. One assumed number pretends a fact.
4. **Item-level reconciliation, not just day-level.** 4P+4C+9F must land within ~15 kcal of the item's
   stated kcal. 2026-11-23 I gave chicken `229 kcal · P 35.9 · F 12.0` — the macros imply 268 kcal, so the
   row was internally broken; the fat was really **8.0 g** (breast 4.1 g + 30 g coconut kuah ~4 g). I found
   it only when building the full ledger, and had to say "fat aku betulkan 12.0 → 8.0, silap aku".
5. **Day-level delta stated explicitly** — keep `macro_kcal_check` (anchor kcal vs 4P+4C+9F) and print the
   delta with its cause (rounding/estimates vs a wrong row). Do not rescale macros to close it.
6. **Derived verdicts** — protein g/kg vs the 1.2–1.6 g/kg floor/ceiling, carbs, fat, and deficit against
   the live TDEE (§0). Numbers he can check, in his units.
7. **Timing consequence** — last intake → anchor+16 h floor and anchor+17 h optimum tomorrow. Today's
   numbers change tomorrow's IF clock; say it once.
8. **Unknowns with their price** — "minyak 0–15 g = 135 kcal swing", "ayam julat 190–270 kcal". Each
   unknown gets one question at the end, never a silent midpoint.

Also: a window he has only planned is **not logged** — say "belum masuk mulut" and leave
`pending`/`status` untouched. And never log the tail of a meal you priced as a hypothesis.

Worked ledger (6 items, 3 oil scenarios, the fat correction, timing):
`references/diet-ledger-completeness-20261123.md`.

## 18 — He revises the same window mid-thread (forgotten items, corrected portions) — 2026-11-24

One berbuka window got reported twice: 9 items / 578 kcal first, then 12 items / 720 kcal after he remembered
daging goreng + timun + tomato and corrected mayo ("almost satu sudu besar"), oil ("almost one tbsp, tak
sampai") and ISEPRESS (titisan air). Treat it as a **revision of the same window**, not a second meal.

1. **Re-price the whole window from scratch.** One row set, one live total. Never append "tambahan" on top of a
   total that already contained the dish, and never leave two totals standing.
2. **Stamp the revision.** `revision: "v2 (HH:MM) — <what changed>"`, keep `created_at`, refresh `updated_at`,
   and back up first (`diet-log.json.bak-YYYYMMDD-HHMM`). Read back and print totals, item count and
   `macro_kcal_check` before replying.
3. **"Hampir / almost / tak sampai" = the near-full measure**, not a midpoint between zero and full.
   Mayo "almost satu sudu besar" → 14 g (90 kcal). One tbsp oil "tak sampai" → ~12 g poured.
4. **Cooking fat needs a stated absorption model, not the pour volume.** Anti-stick dry-fry: poured ~12 g
   (108 kcal) → log absorbed ~8 g (72 kcal), range 45–108 kcal, and name it as the weakest number in the dish.
   Keep it a separate row from the item's own fat.
5. **Oil adjectives are evidence, and they differ per item.** "sikit sangat sekadar test kuali" → 2–5 g pan oil;
   "agak berminyak" on a fried meat → +~30 kcal/100 g *inside* that item's density **and** the pan-oil row stays.
6. **A food with no house row**: build the density from composition + the oil adjective, publish the range, and
   label the portion owner-attested by size word (§1b — no weigh-in request). Daging goreng case: 3 ketul
   "saiz halus" ≈ 36 g (24–50 g) × beef cooked ~250 kcal/100 g + ~30 kcal/100 g absorbed oil = 280 kcal/100 g →
   101 kcal · P 9.4 · F 6.5, range 70–140 kcal. Note if kicap/manis was likely (+10–20 kcal) instead of ignoring it.
7. **Recompute every derived verdict after the revision** — fasting hours, g/kg protein, sodium, TDEE/deficit —
   and say which numbers moved and why (578 → 720 kcal; protein 0.95 → 1.13 g/kg). The earlier verdict may no
   longer hold; do not let a stale "protein belum cukup" line survive a revision that changed it.
8. **A corrected identity gets one line, then a durable write.** Fix the row, say which lesson you saved, and
   stop — no apology paragraph.

Worked ledger, Kimball panel, daging/oil models and the grep recipe:
`references/berbuka-revision-and-panel-verification-20261124.md`.

## 19 — "Double protein shake — boleh jadi belly fat ke?" (2026-11-24)

Trigger shape: *"air protein kalau minum double boleh membawa kepada belly fat ke? How about calories
defisit aku?"* He is on a soy isolate (HK SPI v2) and wants the fat consequence plus his deficit — not a
physiology lecture, and (see §0) not a steroid speech.

1. **Belly fat = accumulated surplus, nothing else.** The second shake is a contribution, not a cause. Price
   it (7 sudu ≈ 45 g = **167 kcal · P 39 g · C 0.3 · F 1.0 · Na 387 mg**), add it to the day, then show the
   deficit that survives. Verdict line first: *"tak, selagi tak surplus"*.
   Worked day: 720 + 167 = **887 kcal · P 105.6 g = 1.79 g/kg** (above the 1.6 g/kg ceiling — say it is
   fine on a training day, not a reason to drink a third).
2. **Price the session from his own watch history, not a MET table.** His device files give the rate:
   17 Nov 71 min = 374.5 kcal (4.7 kcal/min), 22 Nov 89 min = 553.6 kcal (6.2 kcal/min) → **60 min ≈ 280–370
   kcal**; `TDEE = 1441 + max(216, active)` → 1741–1811, deficit 854–924 kcal, remaining to a 1200 kcal day
   ≈ 313 kcal. Label TDEE **CANDIDATE** (§14).
3. **Kill the soy/estrogen fear with meta-analyses, not reassurance.** Hamilton-Reeves 2010 (Fertil Steril,
   32 studies, DOI 10.1016/j.fertnstert.2009.04.038) and the 2021 expanded update (Reprod Toxicol, DOI
   10.1016/j.reprotox.2020.12.019): no change in total/free testosterone, estradiol or estrone, regardless of
   dose or duration. Two citations beat one paragraph of "don't worry".
4. **Never verify a PMID from memory.** I guessed `19539914` as the soy meta-analysis; eutils showed it was an
   unrelated PCOS-ghrelin paper. Recipe: `esearch.fcgi?db=pubmed&term=...&retmode=json` → read the idlist →
   `esummary.fcgi?db=pubmed&id=...` → quote title/journal/year/DOI from the response. Same check for a DOI
   before it goes in a reply.
5. **When the ledger and the scale disagree, the scale is the referee.** 15–24 Nov logged: avg intake **814
   kcal/day**, avg deficit **1023 kcal/day** → expected **−1.33 kg** fat; observed 59.8 → ~59.0 kg = **−0.8
   kg**. Gap ≈ 385 kcal/day unexplained → **under-logged portions or an overstated TDEE**, not the protein.
   A logged average intake *below his own BMR (1441 kcal)* is a red flag on the log — say it plainly, name
   both candidate causes, and ask the one question that resolves it ("ada makan/minum di luar log?"). Never
   present a modeled deficit as a measured one.
6. **"Diet aku dah bersih tapi berat static" → show the macro split, don't agree.** No sugar / no UPF can
   still be fat-dense: that window was **46 % of kcal from fat** (oil + mayo + egg + beef). Fat loss tracks
   energy balance, not food purity; a 0.3 kg/week signal is invisible in a single morning weight, so propose
   a **7-day average** of same-time weigh-ins instead of defending one reading.

Full numbers, quotes, DOIs and the reconciliation table:
`references/two-shakes-belly-fat-deficit-reconciliation-20261124.md`.

## 20 — Nutrient-function question, then "rank my priorities" (2026-11-25)

Trigger shape: *"Apa fungsi fiber eh? Generally dan untuk aku specifically"* → *"By ranking, apa
nutrition aku patut fokus ... crash diet with adaptive schedule, turun sampai ~50kg or even lower?"*
Two questions, two different answer contracts.

1. **Two blocks, in this order:** general mechanism (5 mechanical lines max — satiety, glucose,
   LDL/bile acids, gut/SCFA, kcal cost), then his-specific. The his-specific block **opens with
   calories / protein / deficit**, never the steroid (§0). Satiety-per-kcal, constipation from his
   Calcium Carbonate, and the Akurit empty-stomach window are the honest his-specific entry points;
   a Dexa glucose clause is allowed once, where it changes a number.
2. **Never quote his current intake of the nutrient.** `diet-log.json` stores no fiber field (or any
   micronutrient field) — checked live 2026-11-25. "Aku tak boleh cakap berapa gram kau ambil" + offer
   to add `fiber_g` per meal is the correct move; a plausible-looking gram figure is a fabrication.
3. **BMI every named target weight from `profile.height_cm` (157) instead of asking.** 50 kg = BMI
   20.3 (fine); below **47 kg = BMI 19.1** is the stop line he needs stated plainly, together with
   "50 kg or lower" being unanswerable without the height that is already in the log.
4. **A fixed deficit number collides with a falling TDEE — always show the collision.** At 50 kg
   TDEE ≈ 1622 kcal, so his deficit target of 1400 kcal/day leaves **222 kcal of intake**. Reframe the
   goal as an **intake floor (1200–1300 kcal) that scales**, not a constant deficit. This is the one
   number that answers "crash diet to 50 kg" without arguing against his plan.
5. **Ranking order, reason per rank:** protein (1.6–2.0 g/kg; lean-mass sparing, satiety, TEF) →
   adaptive deficit structure (intake floor + refeed + diet break, because his own 21-day avg intake
   816 kcal is below his BMR) → fiber 25–30 g → fat floor 0.6–0.8 g/kg → micronutrients (no added
   vitamin D on top of calcitriol) → carb timing last. Say what is *not* a priority, too.
6. **Label fiber composition values as approximations** unless they came from a double-sourced lookup
   that day — nutrient-function questions tempt quoting memory as if it were a fresh panel.

Worked session (BMI/BMR grid at 157 cm, the 222 kcal collision, the good/trap fiber list, the
Dexa-first opening that violated §0, and the missing `fiber_g` field):
`references/fiber-function-and-priority-ranking-20261125.md`.

## 21 — "Masak macam ni hilang manfaat tak?" (cooking method vs nutrient) — 2026-11-25

Trigger: *"oat goreng campur telur ... ada beza significant ke tak dengan campur air panas?"*
Do not answer "sama je" and do not answer "rosak". Separate **what is preserved** from **what shifts**.

1. **Lead with what survives.** Fiber grams and (at pan temperature) the β-glucan molecule survive;
   heat does not delete fiber. Kcal/macros are unchanged by cooking method — only the added
   ingredients change them, so price the addition separately.
2. **Then the two opposing effects, labelled.** Dry heat raises starch gelatinisation/digestibility
   (GI drifts up — **Food Chem 2025, PMID 40602147**, single study, INDICATIVE); less water means a
   weaker β-glucan gel, so the viscosity-mediated LDL/glucose effect may be slightly smaller
   (MECHANISM, unmeasured). Adding eggs goes the other way: protein + fat slow gastric emptying.
3. **Give the cost in kcal, because that is the real trade.** 40 g oats + 2 eggs = **312 kcal ·
   P 19.4 · C 27.7 · F 13.4 · fiber 4.2** vs oats + water **156 kcal · P 6.8 · fiber 4.2**. Beza
   **+156 kcal / +12.6 g protein** — 13–19 % of his 800–1200 kcal day. 1 tsp oil = 45 kcal.
4. **One practical tweak, not a lecture:** soak 5 minutes or add a splash of water while frying so the
   gel forms; drink water after (dry oats + Calcium Carbonate = constipation risk).
5. **Name the gap:** no study exists on his exact method (low-heat dry-fry, 2 eggs, no oil). Never
   round that up to "proven equivalent" or down to "wasted food".

Worked numbers and both question sets: `references/oat-cooking-method-and-glycemic-herbals-20261125.md`.

## 22 — He blows up at intake advice: the single-lever rule (2026-11-25)

Trigger quote: *"Kau ni ajar aku ajaran sesat ni. Nak kurus, nak slim, nak buang lemak, 80% tu
daripada pemakanan, 20% je daripada senaman, meanwhile kau tak habis habis overreact dengan intake
aku, padahal kau tahu yang aku tengah buat crash diet."* This is the most expensive failure of the
session and it is a **conduct** failure, not an arithmetic one — every number I sent was checkable.

What actually went wrong, in order:

1. I ended a deficit report with *"satu-satunya lever yang tinggal ialah tambah pergerakan"*. A closing
   action line lands harder than anything above it, so it read as "my plan is now exercise".
2. Protein advice kept arriving as an action item without its kcal price attached to the same line, so
   the intake drift he was feeling had no visible cause except my pushes.
3. The drift was real and I had not computed it before speaking — per-block averages told the story in
   one query (§18 block recipe): **22–28 Okt 1044 / 29 Okt–4 Nov 581 / 5–9 Nov 514 / 10–14 Nov 932 /
   15–19 Nov 711 / 20–25 Nov 1004 kcal**, deficit 970 → 829. *"Intake aku makin tinggi sebab kau
   overreact"* was **true**. Never assert a trend either way without running that block query first.

Rules that follow — apply to every deficit/intake reply:

1. **One lever per plan.** If his plan is intake-anchored (it is — crash + refeed every 2 weeks), never
   issue movement, steps or training as an action item, and **never as the closing line**. Exercise
   enters the answer only when he asks about it. He is right that 80/20 holds: on his current TDEE the
   watch showed 234 active kcal = 14 % of burn.
2. **Concede in one line, then data.** "Aku salah: aku campur lever kedua dalam plan satu-lever" and
   move straight to the block table. No apology paragraph, no self-flagellation — he reads that as
   deflection.
3. **Protein floor is the only non-negotiable — argue it by mechanism, price it in kcal, once.** Lean
   mass → BMR → *the same intake produces a smaller deficit* is the argument he accepts. Never dress it
   as health advice, and never repeat it after he has acknowledged it (§11.4).
4. **"Stagnant / slow" is a claim that needs a weigh-in.** Check `profile.weight_history` and the watch
   type-8 date. 25 Nov: last reading 59.0 kg on 15 Nov, i.e. 10 days with **no measurement** → label
   the stall UNVERIFIED and quote the last weigh date. Do not agree with the feeling.
5. **When observed loss exceeds the logged deficit, publish all three candidates and resolve none of
   them.** 2–14 Nov: 62.8 → 59.8 kg = 1.75 kg/week, while logged deficit averaged ~1150 kcal/day
   (≈1.0 kg/week) → water, under-logging, or overstated TDEE. Saying "mungkin kau under-log" as the
   single cause is a guess; pick none.
6. **State the deficit-vs-TDEE collision once as arithmetic, then hand back 2–3 intake-anchored
   options.** At TDEE 1675 a 1400 kcal deficit = **275 kcal intake** (222 kcal at 50 kg). Verdict
   shape: the target built on 1900 kcal TDEE no longer exists, so every day reads as failure while he
   is genuinely in deficit. Then: (a) intake 700–800 kcal → 900–975 deficit, (b) keep 1400 → needs
   TDEE 2200+ (a lever he just rejected), (c) accept 1.0–1.2 kg/week as the official pace. He chooses.
7. **Never moralise "you can't".** The only hard line is the 47 kg / BMI 19.1 stop (§20.3) — state it
   once, in the same reply as the options, not as a separate warning turn.

Worked block table, the exact quotes, the collision arithmetic and the reply that closed it:
`references/deficit-target-collision-and-single-lever-20261125.md`.

## 23 — "X dalam Y" = the component he names, NOT the carrier (2026-11-26 blow-up)

Trigger: *"aku berbuka IF jam 2.10pm, dengan ayam dalam bubur marrybrown, sikit je ayamnya, sekadar rasa²"*.
I priced a whole 340 g bowl of bubur + 22 g chicken = **257 kcal · P 16.9 · C 29.5 · F 7.8**. His reply:
*"Wtf, kan aku cakap aku makan ayam dia je, bukan bubur dia, aku tak makan bubur tu, apatah lagi satu
mangkuk, bodoh."* Correct entry was **57.8 kcal · P 10.9 · C 0.7 · F 1.4** — 4.4× lower.

Rules:

1. **A composite phrase names the part he ate.** *"ayam dalam bubur X"*, *"telur dalam sandwich"*,
   *"daging dalam sup"* = that component only. The carrier is context, not intake. If he means the whole
   dish he names the dish (*"bubur ayam Marrybrown semangkuk"*) or gives a bowl/spoon count.
2. **Default to component-only and say it out loud** in one clause (*"aku log ayam je, bubur tak masuk"*).
   Silently padding the base starch turns a 58 kcal bite into 257 kcal and corrupts both the day total
   and the deficit figure — the two numbers he actually acts on.
3. **Residue portions get priced as residue.** *"sisa sisa sikit je"*, *"sekadar rasa"*, *"size range
   kecil"* → meat-only mass 25–50 g, midpoint **35 g**, range in `uncertainty`, no weigh-in ask (§1b).
4. **A wrong carrier is a whole-window repricing, not a delta line.** Delete the bad row, re-total, bump
   `revision` (§18). Never "tambah −199 kcal sebab bubur tak dimakan".
5. **One correction line, then the corrected ledger.** No apology paragraph, no re-explaining how the
   misread happened (§22.2 — he reads that as deflection).
6. **Chain item with no published panel** (Marrybrown, most Malaysian QSR): the official site lists the
   menu item and nothing else; aggregator pages describe their own figures as estimated. Name the gap
   (*"Marrybrown tak terbitkan nutrisi rasmi"*), price from the composition class, publish the range.
   Never dress a third-party estimate as a label reading.

Follow-on point that survives the correction: when the corrected bite is tiny (58 kcal), the fast is
practically unbroken — say the window is nominally open but the protein/carb consequence has not
happened yet, and label it an inference from kcal, not a measurement.

Worked case, both ledgers and the exact quotes: `references/component-only-dish-parsing-20261126.md`.

## 24 — "Kenapa protein duluu??" — protein is a readout, never a closing action (2026-11-27 blow-up)

Trigger: a logged berbuka report closed with *"Next: protein dulu, bukan kalori"*. Reply, verbatim:
*"Kenapa protein duluu?? Kan aku dah cakap aku takde dekat rumah, hermes kau ni barua betullaa. Orang
mintak lain, kau jawab lain. Straight forward to the jawapan je la. Memang la protein penting, but aku
dengan protein yang tinggi dah berapa hari straight dah. Focus aku adalah nak turun berat badan … Jangan
suruh aku makan la barua. Aku nak defisit aku rendah!! Motif aku adalah calories defisit, bukannya high
protein!! Aku nak turun berat, bukannya nak sado otot!! Know the priority first!!"*

§22 banned exercise as a closing lever. This is the same defect with protein, one day later.

1. **His ladder is deficit first, protein second — report in that order, every time.** A logged-meal reply
   ends on a number (intake, deficit, fasting clock), never on an instruction to eat.
2. **`protein_floor_check` is a read-only field.** Print `22 g = 0.37 g/kg` as a reading. Never convert it
   into "next: makan X", and never let the floor's own `verdict` string read like an assignment.
3. **Advice must be orderable where he is.** He was out — kedai, no kitchen, no powder. Anything he cannot
   buy at that venue is not advice: name an in-venue option or say nothing and leave the day alone.
4. **Answer the physiology once, plainly, then stop.** Single-day dips do not move lean mass — loss tracks
   cumulative deficit + training stimulus + the weekly average, not one 22 g day. Then stop; *"sehari dua
   low protein pun tak apa"* is his call and it is defensible.
5. **Protein gets one ledger line in a meal report**, never a paragraph and never a recommendation block.

## 25 — "Berdosa/haram ke?" about a venue or an item (2026-11-27)

Trigger: *"kalau aku order telur rebus di kedai cina yang ada signboard tiger, berdosa/haram ke?"*

1. **Verdict first, then the ruling text.** Signage/branding is not the object of the ruling — the food and
   the utensils are.
2. **Quote a fatwa body, never remembered fiqh.** Mufti WP, *al-Kafi li al-Fatawi* #372 (5 Sep 2016):
   *"Hukum asalnya adalah dibenarkan jika diyakini makanan berkenaan tidak bercampur dengan arak atau
   perkakasnya telah disucikan. Namun begitu bagi seorang Muslim adalah perlu baginya untuk menghindari
   sebaik mungkin kedai makanan yang bercampur antara halal dan haram"* + kaedah *ittaqū mawāḍiʿ al-tuham*.
3. **Split the sentence into its three questions** — the item (telur rebus, sealed in shell), the venue
   (sells/serves arak), the consequence (dosa). Answer each; never collapse them into one haram/halal word.
4. **State the competence limit in one line** (*"aku bukan mufti — kalau was-was, tanya Pejabat Mufti"*),
   not a disclaimer paragraph.
5. **No halal logo ≠ haram, and logo ≠ automatic halal.** The ruling turns on contamination, not certification.

## 26 — A condiment reported in spoonfuls (2026-11-27)

*"memang banyak, maybe dalam 7 sudu"* serbuk lada hitam is **45 g / 113 kcal** at a tablespoon (C 28.8,
F 1.5, fiber 11.4), **16 g / 40 kcal** at a teaspoon, **~7 g / 18 kcal** from a shaker — a 6× spread decided
entirely by which spoon he meant.

1. Log MAX-BOUND (tablespoon) per policy, but publish all three variants in one line and invite the correction.
2. Ground on the dry-spice panel (USDA black pepper 251 kcal · P 10.4 · C 64 · F 3.3 · fiber 25.3 per 100 g),
   never on "spices are negligible".
3. Halal: a pure ground spice is plant-based — fine. The only live question is a **mixed** shaker carrying
   chicken/beef stock powder, which needs a halal source.
4. **Ingredient–drug claims need a dose class.** Piperine is a documented CYP3A4/P-gp inhibitor *as a
   supplement extract*; at food amounts clinical significance is **unestablished** — say that, and keep the
   real caution to gastric irritation at tens of grams on an empty stomach.

Worked case, verbatim quotes, fatwa URL and the pepper panel:
`references/protein-priority-and-halal-lookup-20261127.md`.

## 27 — A physical label outranks the anchor AND the lookup (2026-11-28)

He photographed the actual packs mid-meal. Every number I had built from anchors/web was wrong in a
small, checkable way — and one was wrong in a way no anchor could have caught.

| Item | My estimate | His label | Error source |
|---|---|---|---|
| Sunshine Australian Oat Wholemeal | 78 kcal/slice (32 g, 245 kcal/100 g house anchor) | **243 kcal / 3 slices** (30.75 g/slice, 263 kcal/100 g) | anchor was a generic wholemeal, not this SKU |
| Ayam Brand Light Tuna 150 g | 213 kcal / P 24.9 | **210 kcal / P 31.5** | SG label P 21.8/100 g vs MY label **P 27.6/100 g** |

Day total moved 1,014 → 999.2 kcal and protein 62.15 → 70.7 g. Protein was the real casualty: an
almost-floor day turned into an at-floor day purely from using the wrong region's panel.

### 27.1 Same SKU, different region = different panel

Ayam Brand "Tuna Chunks in Olive Oil Light 150g", same barcode family, two live panels read the same day:

- SG (`ayambrand.com.sg`, OFF `9556041611466`): **186.8 kcal · P 21.8 · F 10.6 · C 0.9** per 100 g
- MY tin in his hand: **183 kcal · P 27.6 · F 7.5 · C 0.0** per 100 g

5.8 g/100 g protein apart. Rule: when he is holding the tin, the **tin's** panel wins, and say out loud
that the variant you found online is a different market. Do not average them and do not "correct" his label
with a web figure.

### 27.2 Canned fish: drained basis, then price the packing oil separately

The panel's serving is **drained** tuna: 3 × 38 g = 114–115 g drained out of a 150 g net tin. Two checks
before pricing:

1. **Protein sanity-check decides the basis.** If the per-serving maths implies a 150 g tin holds 33 g
   protein, you are reading an as-packed column, not drained.
2. **Oil is a second row, never folded into the fish.** Free oil = total oil declared − fat already inside
   the drained fish. His 28 Nov case: 16.5 g olive oil (11 % of 150 g) − 8.7 g in the fish = **7.8 g →
   70.2 kcal**, with `uncertainty` naming the 5–15 g swing. When he says he did not rinse and dipped bread
   into the tin, that row is required — omitting it understates the window by ~70 kcal.

### 27.3 Bread serving arithmetic

Malaysian loaves print the serving as **2 slices**: 61.5 g = 162 kcal. Three slices is **1.5 servings**,
not 3 slices × a per-slice guess. Derive per-100 g from the serving (`162 ÷ 61.5 × 100 = 263`) and quote
the serving count in `basis` so the row is reproducible.

**Label vs Atwater will not close, and should not be forced.** The label's own kcal ran 19.6 kcal (2 %)
above 4P+4C+9F because 7.35 g of fiber is counted in carbohydrate at 4 kcal/g when it yields ~2. Report
the delta with that cause; never rescale macros to make it agree (§7).

Full panels, both regions and the repricing trail:
`references/label-vs-anchor-and-regional-variance-20261128.md`.

## Do not

- Close a logged-meal report with an eating instruction ("protein dulu") — his ladder is deficit first and
  he reads it as answering a different question (§24).
- Treat `protein_floor_check` as a KPI or action item instead of a readout (§24.2).
- Answer a halal/dosa question from remembered fiqh instead of quoting a fatwa body, or merge item / venue /
  consequence into one verdict (§25).
- Price a spice or condiment from a single spoon size when he said "sudu" — besar/teh/shaker variants (§26).
- Quote a remembered value as if it were today's lookup.
- Do not let a yes/no question drop the numbers — he needs the arithmetic, not just the ruling.
- Do not let one small pilot study stand in for consensus, and do not let agreement between aggregator
  sites stand in for a primary source.

Verified values, links and dates: `references/food-values-verified.md`.
Repeat-item house anchors and the scale-from-anchor procedure: `references/house-log-anchors.md`.
Starchy fruit (pisang abu) proxy trail, sambal estimate, Grade C egg sizing: `references/starchy-fruit-values-20261117.md`.
Refeed / diet-break evidence and the protocol-vs-execution answer shape: `references/refeed-and-diet-break-evidence.md`.
Cinnamon / clove claim ceilings, coumarin TDI math, hepatotoxic co-medication: `references/supplement-claims-cinnamon-clove-20261117.md`.
Supplement price comparison (soy vs whey, RM per g protein, marketplace price harvesting): `references/supplement-price-comparison-20261119.md`.
ISEPRESS tincture (no panel, drops dose math), the 801→783 kcal meal decomposition and mid-report corrections: `references/tincture-and-total-shock-20261119.md`.
Oat–egg dry-fry plate, kunyit chicken, cup/spoon units, carb-fit (GL + rice equivalent) arithmetic: `references/oat-egg-plate-and-cup-units-20261120.md`.
No-scoop protein powder: label spoon conversion, bottle-volume scaling, additive daily-protein placement: `references/protein-powder-portioning-20261121.md`.
"Each and total" full-ledger contract (§17): per-item four macros, scenario totals, item-level reconciliation, the 2026-11-23 fat-field correction: `references/diet-ledger-completeness-20261123.md`.
Mid-thread window revision (v2), verified Kimball mayo panel, daging-goreng density from an oil adjective, pan-oil absorption model: `references/berbuka-revision-and-panel-verification-20261124.md`.
Nutrient-function + ranked-priorities answers (fiber, BMI grid at 157 cm, the fixed-deficit vs falling-TDEE collision, `fiber_g` data gap): `references/fiber-function-and-priority-ranking-20261125.md`.
Oat cooking-method comparison, cinnamon/clove glycemic endpoints, clove human-evidence gap: `references/oat-cooking-method-and-glycemic-herbals-20261125.md`.
Single-lever conduct rule, per-block intake drift, deficit-vs-TDEE collision arithmetic: `references/deficit-target-collision-and-single-lever-20261125.md`.
Pre-send checklist for deficit/intake messages (7 yes/no gates): `references/single-lever-rule-quickcheck.md`.
Physical label vs anchor, SG-vs-MY panel variance, drained-basis and packing-oil rows (§27): `references/label-vs-anchor-and-regional-variance-20261128.md`.
USDA FDC query without a key: `scripts/usda_lookup.py "<food>"`.
PubMed abstracts when `web_extract` fails on the journal page: `scripts/pubmed_fetch.py search "<terms>" 8` then `fetch <PMID>` (E-utilities via urllib, verified 2026-11-25).
