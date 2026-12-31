---
name: diet-food-verdicts
description: Use when asked if a food fits his diet plan.
metadata:
  hermes:
    tags: [diet, nutrition, verification, anti-fabrication]
    category: health
    related_skills: [diet-tracker, personal-state-write-integrity, health-log-state-verification]
---

# Diet Food Verdicts

Scope: **one-off food questions** — "ubi kayu bagus ke untuk diet aku?", "boleh makan X?", "X tinggi protein tak?".

Not scope: daily meal logging, macro totals, deficit reports. `diet-tracker` (user-owned) owns the
5-category daily report **once intake is logged**. This skill owns the verdict path: how to verify the
numbers, how to bind them to his live protocol, and what format a question-with-no-intake deserves.

## 1. Format — compact verdict, NOT the 5-section daily report

Running the full 5-category report for a question with no intake attached is overkill and buries the answer.
Use this shape instead (WhatsApp, ≤2000 chars, bullets, no tables):

1. Date/time anchor in MYT (e.g. `Khamis 12 Nov 2026, 14:09 MYT`), then **verdict in one line** (`tak optimum / boleh, tapi… / elak`) before any numbers.
2. Numbers per 100 g — kcal, carb, protein, fat, plus the one mineral that matters for his current meds.
3. **Why it does or doesn't fit his protocol right now** — reference the live phase, not generic health advice.
4. "Kalau nak jugak" — cap, pairing, cooking method, preparation safety.
5. Data gap + source URLs.

The verdict must be scoped to **him** (latest weight 59 kg, protein floor 70.8–94.4 g, deficit target **>1400 kcal
as a DEFICIT not an intake cap**, IF 17–19 h, current taper phase). "Kaya vitamin C, bagus untuk kesihatan" is not
an answer to a diet question.

## 2. Numbers — two independent sources, and respect the cooking form

Pull one primary composition DB plus one secondary, then reconcile:

- **Form dominates the number.** Raw / rebus / rebus+santan / goreng differ by 1.5–2×. Price the form he actually eats.
- **FNDDS "cooked" rows are US survey preparation — they include added cooking fat.** Tell: cassava "cooked"
  = fat `3.02 g` + water `54.95 g` per 100 g, vs `0.3 g` fat on plain boiled. Never present a survey
  "cooked" row as `rebus kosong`.
- **When sources disagree, publish the band and name each form.** Verified 2026-11-12: USDA FNDDS 1103070
  "Cassava, cooked" = 191 kcal / 39.6 g carb / 1.42 g protein / 3.02 g fat; Tua Saúde boiled = 125 kcal /
  30.1 g carb / 0.6 g protein / 0.3 g fat. That is a form difference, not noise. Price with the **upper**
  end (MAX-BOUND portion policy), and say the lower number is the same food boiled plain.
- **Never average two forms into a synthetic "average food".**

## 2b. Item scope before portion size — don't inflate the dish

He tells you what he **ate**, not what was on the plate. When a dish is named together with a qualifier
about one component — "ayam dalam bubur Marrybrown, sikit je ayamnya, sekadar rasa", "aku makan X je",
"sisa sisa sikit je" — the qualifier is the order of business: price **only the component he confirms
eating**. A whole-dish price is not accepted as "close enough".

**Verified failure (2026-11-26):** logged "bubur ayam Marrybrown" as a full ±340 g bowl (221 kcal,
P 10 g) when he had eaten only the chicken scraps (±35 g, 57.8 kcal, P 10.9 g). His reply, verbatim:
*"Wtf, kan aku cakap aku makan ayam dia je, bukan bubur dia, aku tak makan bubur tu, apatah lagi satu
mangkuk, bodoh"*. The MAX-BOUND policy did not cause this — it was applied to the **wrong item set**.

Rules:

1. Split the dish into eaten / not-eaten parts **first**, then apply MAX-BOUND to the eaten part only.
2. A trailing qualifier about one component (`sikit je X`, `sisa`, `X je`) narrows the item set. Never
   widen it back out to the dish name when naming the log entry.
3. If eaten-vs-leftover is genuinely ambiguous, ask one line **before** writing the log entry, not after.
4. Correction protocol: rebuild `meal_items` from scratch (delete the wrong item), recompute totals +
   the macro-vs-kcal integrity check, bump `revision` with the reason, then read the entry back.
   Patching numbers while leaving the wrong description in place is a half-fix and gets called out.
5. Chain restaurants in MY mostly publish **no** official nutrition. Check for a chain-published nutrition
   PDF *first* (§2c) — some do (verified: Boost Juice MY, 2026-11-27). Where none exists (verified:
   Marrybrown), state that as a data gap and build the estimate from component composition + the size cue
   he gave (here: `saiz kecil`), not from a plausible-looking per-bowl figure.

Worked case + exact before/after numbers: `references/component-vs-dish-20261126.md`.

## 2c. Branded / chain drinks — official per-100 ml table beats aggregators

He asks about branded items ("Boost pisang", "Starbucks X"). Do not price from third-party calorie
aggregators alone — MY franchises often publish a menu + nutrition PDF.

Verified recipe (Boost Juice MY, 2026-11-27): the drink page `boostjuicebars.com.my/drinks/<slug>/`
returns **403 to `web_extract`** but loads fine in a real browser tab; the nutrition page
`/wellbeing/nutrition-facts/` only carries a link labelled **"Menu & Nutrition information"** to the PDF
(`/wp-content/uploads/.../MY-Menu-Flyer-*.pdf`). Fetch that PDF with `curl -sL -A "Mozilla/5.0"`, convert
with `pdftotext -layout` (pymupdf not installed on this host), then read the **FACTS & FIGURES** table,
which is **per 100 ml** with size columns ORI 500 ml / MED 400 ml / KIDS 230 ml.

**Always verify column order arithmetically before quoting a row.** The table has 9 unlabelled numeric
columns; check `4×protein + 4×carb + 9×fat ≈ kcal` for two rows. Boost Banana Buzz:
`2.3×4 + 14.6×4 + 0.9×9 = 75.7` vs stated `75` → order confirmed as kJ, kcal, protein, fat, sat fat,
carb, sugar, fibre, sodium(mg). Without that check the numbers are unlabelled guesswork.

Then scale per 100 ml → the actual cup size and compare against a second source **as a locale/size
difference, never averaged**. Boost MY Banana Buzz MED 400 ml = 300 kcal / P 9.2 g; Boost AU aggregator
(macromenu) Medium = 337 kcal / P 13.1 g — different recipe + cup size, so publish both and name them.

Full table + sizes: `references/boost-juice-my-20261127.md`.

## 2d. Price — no MY franchise publishes a web price list; give a labelled band + cost per gram protein

Verified Boost MY (2026-11-27): the official menu flyer carries **nutrition only, zero RM figures**
(`grep -iE 'RM ?[0-9]' boost_my_menu.txt` → 0 hits), and the ordering layer (momos outlet cards) exposes no
readable price list. An exact official price usually **cannot** be verified here — say that plainly, then
price from **two independent aggregators** (MalayMenu, MakanMenus) and label the result `UNVERIFIED`.
If a platform blocks you (403/CAPTCHA/JS-only), that is a **data gap to state**, never a licence to invent a
plausible-looking RM figure.

What the price answer should contain:

1. **A range, not a point.** Two directories ±RM0.40–0.60 apart is the real precision (Banana Buzz
   RM13.00–13.40; Protein Supreme RM19.50–20.00).
2. **Cost per gram of protein** as the decision metric — brand drinks are bought for protein:
   `RM ÷ (P per 100 ml × cup ml / 100)`. Boost, 500 ml basis: Protein Supreme RM0.69/g, Gym Junkie RM0.94/g,
   Skinny Dip Collagen RM1.03/g, Banana Buzz RM1.17/g.
3. **Multi-day totals when he is away from home** — 3 × Protein Supreme ≈ RM60 / 1,350 kcal / P 87 g vs
   3 × Banana Buzz ≈ RM40 / 1,125 kcal / P 34.5 g. The line he acts on is "RM20 more for +52.5 g protein".
4. Two caveats, always: aggregator prices usually carry **delivery/platform markup + 6% SST** (in-store can
   differ), and the **price↔cup-size mapping is unverified** — if RM13.40 is Medium rather than ORI, cost per
   gram protein rises ~25%. State the assumption instead of hiding it.

## 2e. "Mana lagi berbaloi, X vs Y (RM n)?" — two ranked metrics, never one (2026-11-27)

Trigger: *"mana lagi berbaloi telur rebus vs ayam tandori (rm12)? Especially untuk kes aku"*. Two foods at
different price points is a **decision** question, not a nutrition question. Price it with two ranked
metrics, then one verdict per goal — never a single "berbaloi" score.

1. **Metric 1 — protein per ringgit** (`protein_g ÷ RM`). Egg @RM1 = **6.3 g/RM** (@RM0.60 = 10.5);
tandoori suku RM12 ≈ 33 g P = **2.8 g/RM**. The cheap item wins by ~2×.
2. **Metric 2 — kcal per gram protein** (`kcal ÷ protein_g`), which is what catches the fat-dense "cheap"
option: egg **12.4 kcal/g P** (5.3 g fat per egg) vs tandoori suku **8.2 kcal/g P**. Say both, ranked:
cheaper ≠ leaner, and that asymmetry *is* the answer.
3. **Price the portion he actually receives, and split the carrier.** RM12 tandoori ÷ rice or naan? +260–300
kcal flips the ranking. If he did not state the portion, label the assumption (`suku 150 g isi` =
UNVERIFIED) instead of hiding it.
4. **Bind to the live day before the verdict** (§4): at 474 kcal / P 22 g the binding constraint is protein,
not money — and the 1,400 kcal deficit target is arithmetically unreachable anyway (nutrition-evidence-lookup
§22). Volunteer that instead of pretending cost is the deciding axis.
5. **Price layer for any MY retail food** → `references/value-comparison-price-grounding-20261127.md`
(KPDN ceiling prices per grade, PriceCatcher mirror, and the content-farm figures that must be rejected).

Shape that worked: *"nak murah → telur; nak protein padat tanpa lemak → tandoori tanpa nasi; RM12 untuk 33 g
protein masih mahal"* + the cost to match that protein with eggs (5.2 eggs = **RM5.20** @RM1).

## 2f. Venue-locked menu question — picks + traps, order-now (2026-11-28)

Trigger: *"aku dkt mamak ni, mostly tinggi kalori do"*. He is seated and ordering within minutes. A
composition lecture is the wrong deliverable; he needs a ranked pick list plus the trap list, all in kcal.

1. **Verdict on what he already took** first (coconut water: fine, ~66 kcal, potassium useful), then 3–5
   **orderable** picks with kcal + protein, then one combo line with its total.
2. **Name the traps he is actually tempted by** — the mamak staples (roti canai, nasi lemak, mee/maggi
   goreng, teh tarik, Milo dinosaur), each with a kcal figure. Generic "elak goreng" is not actionable.
3. **Bind the meal-anchored med** — on an OD phase CC rides the buka meal, so this is the right turn to take
   it, not a schedule time.
4. **Never log a `kalau aku order …` question.** It is a counterfactual; answer the math, ask for the real
   order in one line, log only what he confirms swallowing.

Price card, coconut-water anchor and the worked reply: `references/mamak-venue-menu-20261128.md`.

## 3. Glycemic index — report the spread, never a single number

Cassava verified spread: `46` (boiled + salt, Kenya, T2D subjects) / `74` / `94 ± 11` (Br J Nutr).
A 2× spread is a design difference (variety, processing, subject population), not a measurement.
Say the sources disagree, then fall back to the structural fact that survives scrutiny: **carb load and
fiber per 100 g** (cassava: 30–40 g carb, 1.9 g fiber = effectively pure starch).

## 4. Context gate — read live state before advising

**Owner rule (2026-11-24): Dexa is a side effect, not the frame.** Verbatim: *"Aku cakap pasal diet la
barua. Dexa tu bawa side effect jez bukan perkara utama dalam diet."* Read the taper file, but never open a
diet verdict with the steroid, never turn low-carb / sodium / retention into the spine of the answer, and
do not repeat a caution he has already acknowledged. Lead with calories, protein and the deficit; a
steroid-related factor gets one clause, and only where it changes a number.

Before writing the verdict:

1. `~/.hermes/dexa_taper.json` → today's phase, as a tiebreaker only (see the owner rule above). If a phase
   is active, the two things that earn a line are the protein floor **1.2–1.6 g/kg** and a sodium estimate
   when the food is actually salty.
2. IF window + `diet-log.json` — what is already eaten today, and whether the food lands as the first
   meal (buka) or a later one.
3. Portion policy: **MAX-BOUND** — when the portion is unknown, price the top of the range.

A verdict that ignores the current taper phase is generic advice and will be wrong for him.

## 5. Judge the meal, not just the food

Starchy roots are near-pure carb (protein 0.6–1.4 g/100 g). The diet-correct answer is usually
**cap + protein pairing** (25–30 g) so the meal isn't carb-only during a steroid taper — not a yes/no.
State the method cost too: `goreng` adds ~150–200 kcal oil per 100 g (label it an estimate);
`santan + gula` turns a 125 kcal tuber into a dessert.

**The pairing must come from the menu he named (owner correction, 2026-11-27).** A Boost verdict that paired
the drink with eggs and his own protein shake drew *"Aku tanya pasal boost je, takyah libatkan lain, aku nak
tahu pasal boost"* — plus the context he had not stated yet: away from home, no cooking, no protein powder,
everything bought outside. When the question names one brand/venue, every recommendation must be orderable
there; use the in-brand high-protein SKU (Boost Protein Supreme) as the pairing. Outside protein is only
valid if he raised that constraint himself or asks for alternatives.

## Pitfalls

- Answering "is it healthy" instead of "is it good for MY deficit/phase".
- Declaring "chain MY publish no nutrition" before checking for a franchise menu PDF (§2c).
- Quoting a PDF nutrition row without verifying the column order arithmetically (§2c).
- Pricing a sugary smoothie as a meal: a 400–500 ml banana-milk drink is 300–375 kcal for only 9–12 g
  protein — always state the cap + 25–30 g protein pairing, and offer the in-store high-protein SKU as
  the comparison (Boost Protein Supreme: 90 kcal / P 5.8 g per 100 ml vs Banana Buzz 75 kcal / P 2.3 g).
- Pairing a branded drink with outside food when he asked about the brand only (2026-11-27: *"takyah
  libatkan lain"*) — pair from the same menu, §5.
- Quoting one RM figure for a chain drink as if official. Chain MRP is usually unverifiable — aggregator band
  + cost per gram protein + the size assumption, §2d.
- Answering "mana berbaloi X vs Y" with one metric (protein per RM) — the cheap item is usually the
  fat-dense one; two ranked metrics + one verdict per goal, §2e.
- Comparing two priced foods without splitting the carrier (rice/naan/sauce) from the item he named, §2e.3.
- Quoting a lone kcal figure or a lone GI when the sources disagree — band + form label instead.
- Treating an FNDDS "cooked" row as plain boiled (check fat g/100 g and water % for added fat).
- Running the 5-category daily report for a question with zero logged intake — dilutes the verdict.
- Pricing the **dish** when he named a **component** of it ("ayam dalam bubur" = the chicken, not the
  bubur). MAX-BOUND widens grams, never the item set. See §2b.
- Logging a conditional menu question ("kalau aku order X") as intake — answer the math, log only the
  confirmed order (§2f.4).
- Unlabelled cross-food equivalence ("100 g ubi kayu = 100 g nasi") — label it an approximation or drop it.
- Skipping preparation safety on roots: cassava must be peeled, boiled through, water discarded — never raw
  (cyanogenic glycosides).

## References

- Nutrient-function questions (*"apa fungsi fiber?"*) and ranked priority plans are owned by
  `nutrition-evidence-lookup` §20 — read the live metric field first (diet-log has no fiber field)
  and BMI any named target weight from `profile.height_cm`.
- `references/cassava-verdict-20261112.md` — full worked case: verified figures, source URLs, the format actually sent.
- `references/component-vs-dish-20261126.md` — component-vs-dish parsing failure, his verbatim correction, and the corrected ledger.
- `references/boost-juice-my-20261127.md` — Boost Juice MY official per-100 ml nutrition table, cup sizes, fetch recipe, price layer (aggregator band + cost per gram protein), and the worked Banana Buzz berbuka verdict.
- `references/value-comparison-price-grounding-20261127.md` — egg vs tandoori RM12 value ledger (two metrics), and the verified/unverified MY price layers: KPDN ceiling price per grade, PriceCatcher mirror, the RM1.37/egg content-farm trap, and "kedai boiled-egg price is unpublished".
- `references/mamak-venue-menu-20261128.md` — venue-locked mamak order: per-item kcal card (telur, ayam/ikan bakar, roti canai, nasi lemak, mee goreng, teh tarik), air kelapa 350 ml = 66 kcal / K ~875 mg anchor, the combo that landed ~500 kcal with P ~60 g, and the counterfactual-vs-logged rule.
