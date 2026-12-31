---
name: medication-safety-research
description: >-
  Structured research protocol for answering medication/drug safety questions.
  When user asks "is it safe to take X and Y together" or "can I take this with food",
  follow this protocol instead of relying on training data alone.
trigger:
  - User asks about drug safety, interactions, or medication compatibility
  - User asks "is it safe to take X with Y"
  - User asks about medication timing relative to food
  - User asks "take now vs wait" / "should I take it now or later" / "which is better, now or at X time"
  - User asks about delaying a dose or taking it at an irregular hour due to disrupted sleep/wake schedule
  - User asks "confirm safe for my body"
  - User says a medication has run out, is running low, or they're short on supply
  - User asks "what can I do" about a medication supply gap before their appointment
  - User reports unexplained side effects, body changes, or symptoms from medication (weight gain, moon face, acne, mood changes, muscle weakness)
  - User asks "is this normal" about a medication side effect
  - User says "I don't understand why this is happening to my body"
  - User asks for analysis of medication side effects beyond simple interactions
  - User asks whether an OTC supplement, vitamin, or symptomatic medication (e.g. paracetamol/uphamol) helps with prodromal illness ("rasa nak demam / selsema")
  - User asks whether an OTC amino acid/nootropic supplement (e.g. L-theanine) breaks intermittent fasting or interacts with chronic neurological/steroid regimen
  - User asks whether sports/gym supplements (e.g. Creatine Monohydrate) are safe alongside corticosteroids (Dexamethasone) or TB regimens
  - User asks whether PRN gastroprotection (e.g. Pantoprazole) breaks intermittent fasting (IF) or if morning steroids (Dexamethasone) can be taken fasted alongside IF
  - User asks whether commercial smoothies/juices (e.g. Boost Juice) or health-halo drinks aid weight loss or interact with steroid taper / insulin resistance
  - User asks whether eliminating deliberate carbohydrates (zero-carb, cutting rice/noodles/oats) is safe alongside systemic steroids (Dexamethasone) and intermittent fasting (IF)
  - User asks whether herbal, spiced, or botanical infusions (e.g. cinnamon / kayu manis, clove / bunga cengkih) interact with TB, corticosteroid, or antiepileptic regimens
  - User asks how much of an active compound is actually in a drink he is told to avoid (e.g. "BOH green tea berapa mg teh hijau") or "is it really harm, just asking"
  - User asks whether multiple medication slots can be taken together or simultaneously (e.g. 'boleh makan sekali ke', 'telan serentak', 'makan sekali gus')
  - User asks about prolonged fasted cardio duration (e.g. 75-90 minutes stationary cycling) under corticosteroid taper and intermittent fasting
  - User asks about optimal workout timing (e.g. fasted vs fed cycling) to prevent metabolic slowdown, muscle catabolism, or weight rebound under steroid taper and severe calorie deficit
  - User asks for weight loss trajectory analysis, diuresis flush mechanisms, or BP validation during corticosteroid taper and intermittent fasting
  - User asks about rapid weight loss vs muscle preservation, thyroid / metabolic rate management, or avoiding weight rebound during aggressive calorie deficit (<700 kcal/day) under corticosteroid taper and IF
---

# Medication Safety Research Protocol

## Phase 1: Scope Clarification (MOST CRITICAL — avoid the mistake below)

**Don't do this** — adding dimensions the user didn't ask about or assuming worst-case scenarios:
> "You want to take B + C together? That means double dexamethasone!"
> → User didn't mention doubling anything. They asked about taking C-slot meds alongside B-slot meds at breakfast.
>
> "Ubat slot A dan slot B boleh makan sekali ke sekarang?"
> → "Tak boleh telan sekali, kena jarakkan 1 jam sebab Slot A wajib perut kosong, Slot B kena ada alas."
> → WRONG: Conflates food administration with chemical compatibility. User asked about interaction between the 4 drugs. Chemically, Akurit-2, Pyridoxine, Dexa, and Letram have no direct binding/chelation. State drug-to-drug safety first. Food buffering for steroids is an administration preference that the user already manages, not a hard chemical prohibition against swallowing the pills together.

**Do this instead:**
1. Restate back exactly what drugs and what timing the user described
2. Confirm: is this a one-off or a new routine?
3. Ask ONLY about what they asked — don't add hypothetical complications
4. If MULTIPLE interpretations exist, list the ones you see and ask which one

**Formula:** "Let me confirm I understand: you want to take [drug A], [drug B], [drug C] together at [time/meal] — is that right?"

---

### 1.1 Act first when the question is checkable

If the user says they want us to check the medication/timing question, perform the source and regimen check immediately. Do not reflexively reply with “ask your doctor/pharmacist” before doing the available verification yourself. Escalate to the clinician only when the exact drug, dose, prescription instruction, contraindication, or red-flag symptoms cannot be resolved—or when the verified sources conflict with the prescriber’s instructions.

If the dose has already been taken, provide immediate harm-reduction guidance while checking: do not repeat or compensate the dose; apply the verified food/timing advice as soon as practical; and state the specific red flags requiring urgent care. Keep the unresolved part explicit instead of making a blanket “safe” claim.

## Phase 2: Source Verification (NEVER rely on training data for medical claims)

For each drug in the combination, check its interaction profile from authoritative online sources.

**Primary sources (most accessible):**
- **RxList** — `https://www.rxlist.com/<drugname>-drug.htm#interactions`
  Look for section: "What Drugs, Substances, or Supplements Interact with [Drug]?"
  Also check the formal "Drug Interactions" section in the prescribing info.
- **DailyMed** — `https://dailymed.nlm.nih.gov/dailymed/` — official FDA labels
  Search, then navigate to section 7 (DRUG INTERACTIONS)
- **MedlinePlus** — `https://medlineplus.gov/druginfo/` — consumer drug info
- **Singapore HealthHub** — `https://www.healthhub.sg/medication-devices-and-treatment/medications/<drugname>` — government health authority, regionally relevant for SE Asia/Malaysia users. Each medication page has sections: Uses, Administration (timing relative to food), Missed Dose, Precautions, Side Effects. Reviewed June 2025. Accessible without bot detection.

**Secondary (if primary blocked or insufficient):**
- Drugs.com interaction checker (may block bots)
- WebMD drug interaction checker (may block bots)

**What to check for each drug:**
1. Does the OTHER drug appear in its interaction list? (e.g., does Levetiracetam list Dexamethasone?)
2. Does the interaction list include the drug class? (e.g., "antacids" for Calcium Carbonate)
3. Are there food interactions? (e.g., "take with food", "empty stomach", "avoid grapefruit")
4. Any supplement/vitamin interactions listed?

---

## Phase 3: Cross-Check Known Pharmacology

### 3.0 Food-effect PK fact-check gate — separate Cmax, Tmax, and AUC

When a user challenges an answer that cites food, fat, gastric emptying, or a pharmacokinetic study, do not convert a controlled meal result into an individual certainty or a new fixed waiting-time rule.

1. **Verify the citation identity first.** Check PMID/DOI/title against a second index (e.g., Europe PMC). A one-digit PMID error can point to a completely different paper; report the mismatch plainly.
2. **Separate the PK endpoints.** `Cmax` is the peak concentration, `Tmax` is time to peak, and `AUC` is the exposure/amount-absorbed proxy. Never report a Cmax reduction as an equivalent percentage reduction in bioavailability unless the source actually reports that AUC/bioavailability result.
3. **Match the experiment to the user's exposure.** Record dose, meal composition, subject population, sample size, and whether the drug was taken *with* the meal or after a fasting interval. A controlled FDA high-fat meal does not establish the effect of a small quantity of oil/milk taken hours before the drug.
4. **Treat mechanism as mechanism, not a timer.** CCK release and fat-related gastric-emptying delay can support a cautious interpretation, but a claimed gram threshold or “the stomach is definitely still full after N hours” needs direct human evidence. If studies disagree by population/context, surface the contradiction and downgrade confidence.
5. **Use the product/regimen rule as the operational anchor.** For rifampicin/isoniazid, quote the current official rule (commonly at least 1 hour before or 2 hours after a meal) and distinguish it from an optional conservative buffer. Do not invent a 3-hour rule from physiology alone.
6. **Do not make unsupported PPI timing claims.** Pantoprazole changes gastric acid secretion over time; “acid is stable after 3 hours” is not a standard pharmacokinetic rule. Check the PPI label and the TB-product label separately. If the exact PPI–TB pair lacks primary evidence, mark that gap instead of claiming zero interaction.
7. **Integrate the live regimen window.** If the formal food interval is met, choose the smallest practical buffer that remains inside the prescribed window and preserves the next-slot gap. Do not push a dose outside its window or collide it with the next slot solely because of an unsupported mechanism.
8. **State the evidence boundary.** The defensible claim is usually “this timing follows the labelled fasting rule and is expected to be preferable to taking it with food,” not “your personal serum levels will be exactly the same.”

Full source excerpts and the rifampin/isoniazid example are in `references/food-effect-pk-factcheck.md`.

For each pairwise combination that doesn't appear in interaction lists:
- Check whether one drug affects the other's metabolism or transport and whether they compete for absorption or have additive effects.
- Separate **pair-specific evidence** from **class-wide product precautions**. A general instruction such as “separate calcium carbonate from other medicines” still applies as a precaution unless a current product-specific or prescriber instruction resolves it; absence of the pair from the other drug's label does not cancel it.
- A statement that a drug has low interaction potential, or a local `safe_with`/empty `unsafe_with` entry, is not proof that every unlisted pair has been studied. Check that local entry's source, date, and intended scope before treating it as clinical evidence.
- When sources conflict, show both statements and their provenance. Do not average them or silently choose the reassuring one. If the exact pair is not addressed, label the pair **UNVERIFIED / direct pair evidence not found**; “not listed” is not “no interaction.”
- Translate any general precaution into a practical plan only after checking the live prescribed schedule and dose priority. Prefer the source's stated separation interval when feasible; do not delay a time-critical/high-risk medicine solely to satisfy a theoretical interaction concern. If spacing cannot fit, use the relevant missed-dose instructions for the lower-priority dose and do not double later; escalate the exact pair to a pharmacist only where the sources or prescription leave a material conflict.

See `references/pairwise-interaction-evidence-boundary.md` for the calcium-carbonate/levetiracetam example and a verified DailyMed XML fallback.

**User-facing wording when the exact pair is not directly verified:**
> “Source A gives a general precaution to separate Drug X from other medicines. Source B says Drug Y has low interaction potential but does not specifically assess Drug X. I found no direct evidence resolving this exact pair, so I can't call it a confirmed interaction or guarantee zero interaction. The conservative option is [source-backed separation], while keeping [higher-priority prescribed dose] on schedule.”

---

## Phase 4: Present Findings

**Structure:**
1. **Verdict** (safe / likely safe / uncertain / not safe)
2. **Evidence table** — each drug, what interactions are listed, whether the other drug appears
3. **Mechanism reasoning** — why it's safe (or why to be cautious)
4. **Source citations** — specific URLs for each source checked
5. **Remaining uncertainty** — any gaps you couldn't verify

**Example verdict format:**
```
Drug X interactions listed on [Source]: [list of drugs]
  → Drug Y: NOT listed ✅

Drug Y interactions listed on [Source]: [list of drugs]
  → Drug X: NOT listed ✅
```

---

## Phase 4b: Real-World Feedback When Medication Updates Include Exercise or OTC Supplements

Trigger: the user reports a medication dose plus exercise, supplement use, meal timing, or recovery context, then asks for feedback/comments—not merely a log receipt.

Do not answer with only “noted/logged.” Give a concise, situation-specific assessment that separates:

1. **Reported facts:** preserve the user's exact times, actual active minutes versus elapsed session (including rests), activity type/intensity if stated, supplement timing/form/dose if known, and symptoms only if actually reported. Do not infer symptom-free tolerance, calories burned, exercise intensity, or supplement dose from brand/name alone.
2. **Evidence fit:** for human studies, report population, sample size, formulation/elemental dose, frequency/duration, timing, exercise protocol, and measured endpoint. Compare these with the user's actual session; label mismatches and do not turn small studies into personal proof.
3. **Bias and disagreement:** disclose funding, product provision, author-declared conflicts, and limitations. “No competing interests declared” is not proof of bias-free evidence. If studies differ, check whether they measured different populations/endpoints before calling them contradictory.
4. **Medication safety:** inspect the live prescribed schedule/status read-only. Separate pair-specific evidence from broad consumer-label precautions and official product-label scope. Do not invent a safe interval when the source gives none; do not interpret “not listed” as “no interaction.” Keep time-critical medication on schedule and do not recommend self-stopping a prescribed drug solely from a broad warning; route unresolved exact-pair/timing questions to a pharmacist/prescriber.
5. **Evidence boundary:** say what the evidence supports, what is only a population guideline, and what remains unverified for the user's condition. General exercise targets are not personal clearance, especially during neurological recovery or steroid taper. State data gaps instead of reassuring or alarmist extrapolation.
6. **State boundary:** do not duplicate a medication write because the user asks for analysis. A feedback request does not authorize a supplement log or regimen change. Keep any prior explicit intake confirmation separate from new clinical interpretation.

Use `references/real-world-exercise-and-supplement-feedback.md` for the reusable workflow and the 2024–2025 human magnesium evidence example. Re-check current sources and the exact product label before reusing numeric details.

## Phase 5: Supply Gap / Stock-Out Assessment

When the user says a medication has run out before their next appointment:

0. **CHECK EXISTING REGIMEN FIRST — before researching external options.**
   - Does the user already take another product that contains the same active ingredient?
   - Example: User's Pyridoxine ran out, but they already have Swisse B-Complex in Slot C (contains 41.1mg B6). That's an immediate bridge — no pharmacy trip needed.
   - This step is easy to miss because the instinct is to search external sources. But the answer might already be in their medicine cabinet.
   - Only proceed to external options (OTC purchase, clinic call) if the existing regimen doesn't cover it.

1. **Determine severity of gap**
   - How many days of supply are missed? (1 day vs 1 week matters)
   - Is this a "must not miss" drug (antibiotics for active infection, immunosuppressants, anti-epileptics) vs a supportive/side-effect-prevention drug (vitamins, supplements)?
   - Check the drug's half-life: drugs with long half-lives build up steady state — missing 1-2 doses is less critical than drugs with short half-lives that clear fast.

2. **Assess medical risk of gap**
   - Research the specific risk of missing this drug for the gap duration
   - For TB drugs (INH/RIF/PZA/EMB): missing doses of the CORE antibiotics is serious (risk of resistance), but missing supportive Pyridoxine for 1-2 days is low risk — peripheral neuropathy is a cumulative effect over weeks/months, not acute from 1 missed dose. Source: MSD Manual Professional Edition (TB treatment section): "Pyridoxine 25 to 50 mg orally once/day can prevent this complication" but neuropathy onset is gradual.
   - For Dexamethasone: abrupt cessation after long-term use can cause adrenal insufficiency — even 1 missed dose matters. Gap assessment differs by drug class.
   - For Levetiracetam: missing doses can trigger breakthrough seizures. Gap is higher risk.

3. **Research OTC/Practical bridging options**
   - Is this drug available over the counter? (Vitamins, minerals, some analgesics)
   - What strength/formulation is available OTC vs prescribed?
   - Can you advise a safe temporary substitute? (e.g., Vitamin B6 25mg OTC as temporary Pyridoxine replacement)
   - If OTC not available: what are the alternatives? (call clinic/hospital for emergency supply, advance appointment, nearby government clinic for bridging prescription)
   - Consider Sunday/holiday constraints — not all pharmacies are open, not all clinics operate

4. **Connect to appointment timing**
   - When is the next appointment? Can it be moved earlier?
   - Does the gap bridge safely to the appointment date?
   - Can they get a same-day refill at the appointment?

5. **Log the supply gap / skip in medication tracking immediately**
   - When the user asks a safety question about running out of a dose (e.g. "short sebiji, harini takde dose tu"), they are doing TWO things: asking for clinical assessment AND reporting a dose skip.
   - Do NOT just answer the medical question and leave the slot unhandled.
   - Record `status: "skipped"` (with backup and appropriate note) in `med-status.json` during the same turn so tracking stays in sync and reminders don't nag for a known-skipped dose.

**Example output structure:**
```
Risk Assessment: [drug] — [gap duration]
  Risk Level: Low / Moderate / High / Depends
  Evidence: [source — specific quote or finding]
  Why: [1-2 sentence clinical rationale]

Options:
  1. [Option A] — [availability + cost + effort] — [recommendation]
  2. [Option B] — [availability + cost + effort]
  3. [Option C] — [availability + cost + effort]

Recommendation: [clear practical advice]
```

**Pitfall — don't over-medicalize common supplements:** Pyridoxine, Vitamin D, Calcium, B-Complex are widely available OTC. The user can buy them at any pharmacy without prescription. Don't imply they need a doctor's visit for these. Conversely, for controlled drugs or antibiotics, DON'T recommend OTC substitutes — flag that they need a prescription and help them find the fastest legitimate path.

**Pitfall — half-life ≠ clinical significance:** A drug with a 12-hour half-life doesn't mean a missed dose is dangerous if the drug has a wide therapeutic margin (e.g., Pyridoxine). And a drug with a 24-hour half-life can be dangerous to miss if withdrawal effects are severe (e.g., high-dose corticosteroids). Look at the clinical consequences of missed doses, not just the pharmacokinetics.

## Phase 5b: Dose Timing Decision — "Take Now vs Wait"

Trigger: user asks whether to take a dose now (at an irregular hour) or wait, typically due to disrupted sleep/wake schedule (insomnia, late nights, unpredictable wake times).

### Scheduled anchor vs minimum-gap calculation

For a question like “I took A at [time]; do I need to wait another hour before B?”, first inspect the current active regimen and today's actual intake/status. Distinguish a fixed/target schedule anchor from a minimum safety interval. When the regimen explicitly defines both, calculate the earliest permitted time as `max(schedule anchor, actual prior-dose time + prescribed minimum gap)`. A minimum gap is a lower bound, not an instruction to cascade every later dose; only propagate timing where the active regimen explicitly ties that later dose to the prior actual dose.

Use the user's stated prior-dose time, the regimen's explicit interval, and current local time. Give both the exact earliest clock time and the approximate remaining wait from now; do not phrase “one hour after the prior dose” as “one hour from now.” Prefer the live timing engine's output and cross-check the arithmetic. If the engine fails or schedule sources disagree, state the specific gap rather than silently choosing a convenient value.

Resolve the drug identity against the live resolver and active schedule before logging. If the canonical resolver ID and a schedule/summary label conflict, preserve the exact outputs and disclose the mismatch; do not claim the regimen display is fully consistent or silently rewrite any source. A clearly reported intake may still be logged to its unambiguous canonical drug ID, but only after checking today's status, using a dry-run with the verbatim source text when the CLI requires it, then reading back the exact drug ID and time. Pause and clarify only if the mismatch changes which drug, dose, or slot the user means.

### 5b.0 Derive the interval from the live regimen files, not from memory or skill prose

Before answering "berapa lama kena tunggu between X and Y", read these live files (read-only), in order:

1. `~/.hermes/med-schedule.json` — the operational interval lives in `meds.<SLOT>.condition` and `rules.shift_logic` (e.g. Slot A "perut kosong (1j sebelum / 2j selepas makan)", Slot B "min 1-2j gap dari A", `shift_logic`: "Akurit hanya menetapkan minimum A→B = 1j").
2. `~/.hermes/med-interactions.json` — `drugs.<drug_id>.timing_notes` gives the per-drug administration rule (Akurit empty stomach; dexamethasone with/after food; levetiracetam with or without food, ~12h B→E).
3. `~/.hermes/dexa_taper.json` — the active phase decides today's dexa mg AND frequency. On OD phases there is no midday/afternoon dexa, so never describe TDS splits or Slot C dexa.

Answer as `earliest permitted clock time = prior ACTUAL dose time + prescribed interval`, plus the remaining wait in minutes from now — never "one hour from now". Name the mechanism honestly: a 1h gap after Akurit exists because rifampicin absorption needs an empty stomach, NOT because Akurit interacts with levetiracetam/dexamethasone (both are `safe_with` in med-interactions). When the prescribed anchors conflict — e.g. Slot B note says "E kekal target 20:00; bukan B+12j" while the interaction file says "~12 hour gap between B and E" — surface both statements and let the user choose the trade-off; do not silently pick one and do not call a compressed interval "safe" without evidence.

Worked example (late Akurit 09:50 → 10:50 floor, and the B→E 9h10m vs 12h conflict) with the exact response shape: `references/late-morning-slot-shift-and-interval-derivation.md`.

### User-facing rule for explicit one-off late intake

A clear past-tense report that names the medication(s) and gives the exact time (for example, “Dah makan X jam 9.15am”) is already source-backed confirmation of the actual intake. Resolve each name through the live resolver and active schedule, check today's status for a duplicate, and preserve the user's exact time. One completed dose is not a request to change the routine.

If the only safety-gate finding is `SCHEDULE_TIME_WINDOW` because that already-taken dose fell outside a static schedule window, and all drugs/time resolve unambiguously to one active slot with no duplicate/overdose concern or other concrete safety conflict, record the dose as a one-off using the source-backed `med_confirm.py` flow. A configured window is not, by itself, clinical evidence that the reported intake is unsafe. Do not ask the user to repeat the exact time or separately approve “proceed as one-off” after their clear past-tense confirmation. Do not change the standing schedule. Use drug-level confirmation if the user reported only part of a slot; slot-level confirmation is appropriate only when every applicable drug in that slot was explicitly reported and no conditional/inactive drug could be swept in.

**Gate-output handling:** Inspect the safety gate's structured `findings`; do not treat every `HOLD` as a stop independent of its cause. For the static-window-only case above, do not call `persist_hold()` or block the source-backed intake write solely because of that finding. Run dry-run, record the actual stated time, and read back the exact date/slot/drug IDs/time. Keep a HOLD and ask a specific clarification for genuine ambiguity, missing/unclear time, cross-slot combinations, inactive taper doses, possible duplicate/overdose, clinician-directed changes, or another concrete safety conflict. A future plan or “should I take it now?” is not an actual-intake confirmation.

If a matching static-window-only HOLD was already persisted by an earlier path, first complete and read back the source-backed medication write; then close only that matching hold if the resolution tool supports a truthful actual-intake outcome. Never alter the routine or mislabel the event as `CORRECTED` merely to close it. If the CLI rejects the truthful outcome, leave the hold explicitly open and report the tooling mismatch—do not ask the user to reconfirm the already-stated intake. See `references/late-intake-confirmation.md` for the operational flow and CLI mismatch. In user-facing replies, keep internal parser/gate metadata out unless the user asks for an audit.


### 5b.1 Establish the drug's administration rules

Research the drug's official administration guidelines from authoritative sources:

1. **Empty stomach requirement** — Does food affect absorption? By how much? (e.g., rifampicin absorption drops ~30% with food)
2. **Consistency requirement** — How critical is same-time-daily dosing?
3. **Missed dose protocol** — What does the official leaflet say? (Usually: "take as soon as you remember, next dose at usual time, don't double up")
4. **Half-life** — How long does the drug stay in therapeutic range?

**Extraction technique for HealthHub SG pages:**
HealthHub pages use anchor-based navigation tabs (Uses / Administration / Missed Dose / etc.). To extract specific sections without scrolling blindly:
```javascript
// In browser_console, extract the Administration section:
document.body.innerText.substring(
  document.body.innerText.indexOf('How should I take'),
  document.body.innerText.indexOf('How should I take') + 2000
)
// Extract the Missed Dose section:
let idx = document.body.innerText.indexOf('What should I do if I forget');
if(idx < 0) idx = document.body.innerText.indexOf('If you forget to take');
let result = document.body.innerText.substring(idx, idx + 2000);
```

### 5b.2 Build a decision table

Compare the two options (take now vs wait) across these factors:

| Factor | Take now (irregular hour) | Wait until normal time |
|--------|---------------------------|----------------------|
| Empty stomach | ✅/❌ depends on when last ate | ❌ Risk of food interference if breakfast comes first |
| Absorption | Optimal if empty stomach | Risk of reduced absorption with food |
| Schedule consistency | Shifts timing by X hours | Closer to normal timing |
| Risk of forgetting | ✅ Awake now, can take | ❌ May oversleep / wake late |
| Next dose gap | ~X hours (acceptable?) | ~X hours (acceptable?) |

### 5b.3 Considerations specific to the drug class

- **TB drugs (rifampicin/isoniazid/pyrazinamide/ethambutol):** Empty stomach is critical. A one-off 2-3 hour shift is clinically insignificant for treatment outcomes. What matters is long-term adherence. Official guidance: "If you forget, take as soon as you remember. Don't double up."
- **Corticosteroids (dexamethasone):** Timing consistency matters more due to HPA axis suppression. A single shift of a few hours is acceptable but should be avoided habitually. Abrupt cessation is dangerous — don't miss completely.
- **Anti-epileptics (levetiracetam):** Maintaining therapeutic levels is important to prevent breakthrough seizures. Missed/late doses are higher risk than for TB drugs.
- **PPIs (pantoprazole):** Best taken 30-60 min before breakfast. Taking at odd hours reduces efficacy for that day but is not dangerous.

### 5b.3b One drug named, whole slot implied — check the companion drug first (2026-12-13)

He asked: *"Boleh ke aku makan letram sekarang? Means, makan letram awal sebelum tidur (baru nak tidur). Boleh kaji tak?"*

`letram` is not a standalone decision — it is one of two required drugs in slot B (`levetiracetam_b` + `dexamethasone_1`).
In an OD taper phase (Phase 16, 3 mg) that dexa is **the only steroid dose of the day**, so taking the
anti-epileptic and going to sleep silently drops the steroid: a bigger clinical exposure than the 1.5–2 h
timing shift being asked about. Procedure before answering:

1. Resolve the named drug, then read the whole slot from `med-schedule.json` `meds[SLOT].drugs`.
2. Cross-check `dexa_taper.json` today phase `freq` — the companion drug may be the day's only dose of its class.
3. Answer the asked question, then name the companion drug, its food rule, and the concrete clock
   (dexa: *after food* per HealthHub; `take with food` is why B follows breakfast/berbuka, not an empty stomach).
4. Do not log anything off a hypothetical (“boleh ke”) — a future-plan question is not intake (Phase 5b §gate-output
   handling). Log only after he reports swallowing it.

### 5b.3c Interval asymmetry — an early dose is low-risk, a missed/stretched dose is the risk

For twice-daily levetiracetam, the seizure risk comes from levels **falling** (missed/late dose causing washout),
not from two doses landing closer together once. Verified 2026-12-13 geometry: E at 21:00 → next dose 06:25 =
**9 h 25 m**, then E again 20:00 = 13 h 30 m (or 18:30 = 12 h exactly). Answer shape that held:

- Say plainly that the compressed interval raises the peak modestly and may add transient drowsiness/irritability,
  **without a fabricated percentage** unless a source gives one.
- State the hard rule: **never take a second dose later to "cover" the skipped clock** — that is the actual overdose path.
- Give both next-dose options with the arithmetic (12 h vs the standing 20:00 anchor) and let him choose; do not
  silently pick one and do not overrule the schedule note that says "E kekal target 20:00".

Source facts used (fetched 2026-12-13, quotable): FDA Keppra label — adults ≥16 y **500 mg twice daily**; plasma
half-life **6–8 h**; steady state after 2 days; food does not change extent of absorption (Cmax −20%, Tmax +1.5 h).
HealthHub SG levetiracetam — "You can take this medication with or without food"; missed dose "take the missed dose
as soon as you remember … Do not double your dose". HealthHub SG dexamethasone — "should be taken after food to
prevent stomach upset"; insomnia/restlessness listed among common side effects (so an earlier clock time is kinder
to sleep than sliding toward late afternoon). Full quotes and the delivered reply:
`references/levetiracetam-early-dose-single-steroid-gap.md`.

### 5b.4 Present verdict clearly

Structure:
1. **Verdict** — take now / wait / depends on [condition]
2. **Evidence** — quoted guidelines from sources
3. **Decision table** — concise factors comparison
4. **Conditions** — any caveats (e.g., "take now only if 2+ hours since last ate")
5. **Next dose guidance** — what to do tomorrow (e.g., "next dose at usual time, ~26h gap is fine")

**Key principle:** The risk from a few hours' shift in a single dose is almost always lower than the risk of skipping the dose entirely. Default to recommending the dose be taken when the user can do it correctly (empty stomach, awake, able to track it) rather than waiting for an ideal schedule that may not materialize.

**Data Gap:** If the official source doesn't explicitly address dosing at irregular hours, state the gap rather than inferring. The "take as soon as you remember" rule from missed-dose protocols is the closest applicable guideline for most cases.

## Phase 5c: "Dah Makan Ke Belum?" — Missed-Dose Uncertainty / Confabulated Confirmation

Trigger: user is UNSURE whether they already took a dose ("aku tak ingat dah makan ke
belum"), or a chat confirmation may be false (ADHD confabulation — user types "dah makan"
to stop the nag, or believes they did but didn't).

**Ground-truth hierarchy (verified 2026-08-12): physical tablet/sachet count > chat log >
user memory.** For levetiracetam: 1 sachet = 2 tabs (pagi + malam). 2 remaining = morning
NOT taken regardless of what the chat log says. This user's chat confirmations can be
confabulated; never let a stated time override the count.

**Decision when unsure: TAKE the dose.** Worst case of an extra 500mg (~1h apart) =
transient drowsiness; worst case of skipping = 24-35h washout = breakthrough seizure risk.
Asymmetry favors taking. This overrides generic "never double up" advice, which assumes
you KNOW you took it.

Correction workflow (logged intake later found false): backup .bak → fix `time` + `note` →
med-safety-audit.jsonl entry (previous/corrected/basis) → `chain_calc.py --next` verify →
write only after user's explicit confirmation of real intake time.

Full framework + sources: `references/missed-dose-uncertainty-confabulation.md`.

## Phase 6: Complex Side Effect / Iatrogenic Condition Analysis

Trigger: user reports unexplained symptoms, side effects, or body changes from their medication (weight gain, moon face, acne, muscle weakness, mood changes) and asks "what is happening to me" or "is this normal."

### 6.1 Establish the iatrogenic framework

1. Identify the drug class(es) the user is on (e.g., glucocorticoids, anti-epileptics, TB therapy)
2. Research the KNOWN side-effect syndrome for that drug class from medical literature
3. Cross-reference the user's specific complaints against the known syndrome
4. Quote directly from sources to confirm — don't rely on training data alone

**Research method when medical sites are blocked:** Use Wikipedia API via curl — it reliably returns clean text and is rarely blocked:

```bash
curl -sL "https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=true&titles=ArticleTitle&format=json"
```

Then pipe through python3 to extract and find relevant sections:
```bash
... | python3 -c "import sys,json; d=json.load(sys.stdin); pages=d['query']['pages']; [print(v['extract'][:2000]) for k,v in pages.items() if 'extract' in v]"
```

See `references/wikipedia-api-medical-research.md` for detailed usage patterns (extracting specific sections, searching within articles, chaining multiple lookups).

### 6.2 Explain the mechanism — address the "contradiction"

When the user says something feels contradictory ("dose turun tapi berat naik"):
- Trace the actual physiology: cumulative exposure > current dose at high-dose ranges
- Explain WHY it's not contradictory — insulin resistance lag, water retention, appetite cycle
- Use analogies (e.g., "tutup paip sikit tapi air dalam kolam masih naik")
- Acknowledge that their confusion is VALID (the pattern looks counterintuitive) but grounded in real biology

### 6.3 Tiered intervention (most important structure)

Present in THREE tiers:

**Tier 1: High impact, can start TODAY**
- Dietary changes (sodium restriction for water weight, protein for muscle preservation, low GI for insulin resistance)
- Lifestyle adjustments within treatment limits
- Clear, specific, actionable — not generic "eat healthy"

**Tier 2: Medium impact, needs doctor clearance first**
- Exercise / physical activity (ask doctor what's safe for their condition)
- Intermittent fasting or other metabolic interventions
- Supplement considerations (if evidence-based)

**Tier 3: Medical decisions — simplified doctor questions**
- The user may be overwhelmed or embarrassed to ask complex medical questions
- Break down the questions into SIMPLE, short versions they can actually ask
- Example: Instead of "Is there a role for metformin in steroid-induced insulin resistance?" → ask "Boleh check gula dalam darah?"
- Provide 3-4 short questions max

### 6.4 Realistic timeline

Set expectations honestly:
- What CAN improve at current dose (water weight, stopping acceleration)
- What WON'T meaningfully improve until dose drops below threshold (fat loss, full metabolic recovery)
- Give phase-by-phase projections tied to their specific taper plan
- Never promise quick fix — at supraphysiological steroid doses, metabolism is pharmacologically overridden

### 6.5 Emotional handling — critical for this class

When the user is in distress (use of 😭, "berat untuk terima", self-blame):
1. **First validate** — acknowledge their distress directly. Don't jump to analysis without this step.
2. **Then fact** — "This is not abnormal, not your fault, not contradictory — here is the evidence."
3. **Then act** — tiered plan they can start immediately.
4. **Then hope** — grounded in evidence, not false optimism. "Once taper reaches X threshold, real reversal begins."

**Pitfall — don't overpromise:** "We can definitely get your weight down" while on 14mg+ dexa is misleading. Say: "We can stop the acceleration and reduce water weight now. Real fat loss starts when dose drops below ~7.5mg equivalent."

### 6.6 Aggressive Weight Loss / Deficit Challenges During High-Dose Taper

When a user proposes an aggressive rapid weight loss goal (e.g. "-5kg in 3 weeks") while on high-dose glucocorticoids (>7.5mg prednisolone equivalent / >1mg dexa):

1. **Quantify the deficit math:** Show why -5kg fat requires an extreme deficit (~1,600+ kcal/day deficit) that requires starvation-level intake, collapsing immune recovery.
2. **Flag catabolic compounding:** Supraphysiological steroids already drive muscle wasting. Severe deficit accelerates skeletal muscle breakdown rather than burning steroid-locked visceral fat.
3. **Distinguish fat loss from edema/water flush:** High steroid doses stimulate mineralocorticoid receptors (avid sodium/water retention, elevated systolic BP). Strict sodium restriction (<1500–2000mg/day) and potassium loading safely flushes 1.5–2.5 kg of fluid, reduces facial puffiness, and lowers BP.
4. **Reframe to achievable clinical metrics:**
   - Halt further weight gain (stop acceleration).
   - Flush water weight (1.5–2.5 kg edema relief).
   - Moderate deficit only (300–400 kcal below maintenance) with high protein (1.5–2.0g/kg) to defend muscle.
   - Stress-test dietary discipline using structured interviews (e.g. `/grill-me`) to remove home environmental triggers (liquid sugar, processed sodium) rather than relying on willpower against steroid-driven neurochemical cravings.

### 6.7 Supplements queried for diet or weight effects

When the question is whether a supplement affects the user's diet, appetite, or weight, answer that outcome first. Separate any calories/additives in the product from evidence that the nutrient changes weight; do not treat general nutrient physiology as proof of a fat-loss effect. Use a current systematic review/meta-analysis where possible and report effect size, heterogeneity, and subgroup boundaries. Do not convert a small statistically significant average effect into a practical personal benefit, or extrapolate evidence for a nutrient to a specific chelate/formulation without direct evidence. If medication-related weight or fluid changes are relevant, do not imply an unproven supplement reverses them. If the user is considering starting it, request the exact label to establish elemental dose/additives and assess regimen compatibility separately; a diet/weight answer is not medication clearance. See `references/supplement-weight-diet-assessment.md` for the magnesium evidence example and reporting boundaries.

---

## Pitfalls

- **Healthy-person vacuum & ungrounded toxicity overclaim**: NEVER evaluate an OTC supplement, vitamin, or dose change against textbook physiology in isolation. Always cross-reference against the user's active multi-drug regimen (e.g., enzyme inducers like Rifampicin accelerating clearance; corticosteroids antagonizing calcium absorption). Check actual therapeutic dosing ranges before warning of toxicities like hypercalcemia (e.g., 0.5 mcg Calcitriol is standard maintenance, not acute poison).
- **Generic sports hydration reflex (salt/electrolyte pitfall)**: NEVER reflexively recommend adding salt/sodium to water/hydration after cardio workouts for patients on systemic corticosteroids (Dexamethasone/Prednisolone). Dexamethasone already stimulates mineralocorticoid pathways, leading to severe renal sodium retention, water retention/edema, and elevated blood pressure. When patients on steroids sweat during workouts, prioritize plain water or potassium/magnesium balance, and avoid adding extra dietary sodium/table salt. Normal dietary intake provides ample sodium.
- **Intent projection / assumption**: Do not guess or project unstated user intent (e.g., assuming a vitamin dose increase was for a cold/virus when the user only mentioned general immunity). Address only the stated rationale without editorializing.
- **Conflating pill-to-pill interaction with food/meal requirements**: When a user asks "can I take Drug X and Drug Y together?" (e.g. Slot A + Slot B), do NOT answer with a blanket "Cannot take together" based solely on administration context (e.g., "Drug X is empty stomach, Drug Y is normally taken with breakfast"). Clearly separate (1) *Pill-to-Pill Chemical/Pharmacological Interaction* (is there chelation, absorption blocking, or direct toxicity between the drugs themselves when swallowed together?) from (2) *Administration/Food Preference* (empty stomach vs food). State pill-to-pill compatibility first, rather than imposing a food-schedule constraint as a hard prohibition against swallowing the pills together.
- **Static schedule deflection vs dietary/metabolic evaluation**: When user asks whether an OTC supplement/vitamin is suitable for their current diet, deficit, or post-workout recovery (asking for benefits, pros, and cons), DO NOT dismiss or deflect the question by merely citing static schedule days (e.g., "bukan hari jadual dia, tunggu Rabu/Sabtu"). Address the direct physiological, biochemical, and nutritional compatibility (e.g., B-vitamins as cofactors for fatty acid beta-oxidation/Krebs cycle, replenishing water-soluble vitamins during severe calorie deficit, cumulative daily upper limits like Pyridoxine UL, gastric acid tolerance after fasting) and present objective pros & cons. The user may be inquiring precisely because prior scheduled doses were skipped or fasting demands shifted.
- **Unattributed label warning (2026-12-09)**: I told him to skip BOH green tea that day and called it a *"manufacturer label warning"*. When he asked "is it really harm", no label text could be produced — the claim came from our own schedule notes. Never attribute a restriction to a product label unless the label is in hand. Distinguish three tiers out loud: **label instruction** (showable) / **regulator threshold** (cite dose + source, e.g. EFSA 800 mg EGCG/day for supplements) / **agent precaution** (cumulative load with hepatotoxic co-meds). For a brewed drink, quantify the compound first — one cup of tea is tens of mg EGCG against a supplement threshold, so "jangan minum" as a flat ban overstates the risk. See `references/green-tea-egcg-dose-and-akurit-liver-load.md`.
- **Europe PMC REST when EFSA/PubMed block**: `efsa.europa.eu` sits behind Cloudflare and `pubmed.ncbi.nlm.nih.gov` rate-limits (HTTP 429). Resolve the DOI then the abstract through the EBI REST API instead — `rest/search?query=DOI%3A%22<doi>%22&format=json` gives the PMID, then `rest/search?query=EXT_ID%3A<pmid>&resultType=core&format=json` returns `.abstractText` with the dose numbers. Verified 2026-12-09 on the EFSA green-tea opinion (PMID 32625874).
- **Scope creep**: User asks about taking meds at breakfast. Don't analyse their entire daily regimen unless they ask. Answer what was asked.
- **Training data overconfidence**: "I know from pharmacology that..." — don't. Check actual sources. Medical knowledge in training data may be outdated or incomplete.
- **Blocked sites**: Many medical sites (Drugs.com, Medscape, WebMD interaction checker) detect bots. Accept the block, try an alternative source (Wikipedia API via curl often works), and explicitly flag the gap. Don't fabricate what you would have found.
- **Single source confidence**: One source saying "no interaction" is suggestive but not definitive. Flag it as such.
- **Layout complexity**: RxList pages are long. Use browser_console to search for specific section headings (e.g., `document.body.innerText.indexOf('What Drugs, Substances')`) to jump directly to the interaction section instead of scrolling blindly.
- **Complex questions user can't ask**: Don't give the user a list of medical jargon questions they'd be too embarrassed or overwhelmed to ask the doctor. Always provide SIMPLIFIED versions they can actually verbalize.
- **Emotion before analysis**: When user is in visible distress (😭, "sedih", "berat nak terima"), do NOT start with clinical analysis. Validate first, THEN fact.
- **False hope on steroid side effects**: Weight gain from high-dose glucocorticoids doesn't reverse until dose drops below Cushingoid threshold (~7.5mg prednisolone equivalent). Be honest about this timeline — don't say "exercise more and eat less" as if that solves a pharmacological override.
- **Attribution error**: Never make the user feel their weight gain is a failure of willpower or discipline. The mechanism is pharmacological (insulin resistance, leptin resistance, metabolic shift) — state this clearly.

---

## References

- `references/cinnamon-clove-infusion-safety.md` — Clinical framework for concentrated cinnamon & clove spice infusions during fasting, insulin sensitization vs steroid resistance, coumarin DILI risk in TB therapy, and exercise pacing.
- **Glycemic effect sizes for cinnamon/clove live in `nutrition-evidence-lookup` §5** (Nutr Rev 2025 meta-analysis PMID 38917435; AJCN 2024 CGM trial PMID 38290699; clove has **zero human glycemic RCTs** — a data gap, not a negative result). When he asks "kayu manis ke cengkih yang turunkan gula", answer the glycemic numbers there and keep this skill's contribution to the **coumarin TDI vs isoniazid/rifampicin liver load** safety line (TDI 0.1 mg/kg bw/day ≈ 6 mg at 59.8 kg; 2 g cassia ≈ 4–8 mg → prefer Ceylon, cooking doses).
- `references/dexa-taper-weight-trajectory-and-diuresis.md` — Clinical framework for real-world weight trajectory, tri-factor diuresis/glycogen flush vs fat loss pacing, and BP validation during Dexamethasone taper and Intermittent Fasting.
- `references/miracle-drops-and-mineral-concentrates.md` — Framework for evaluating proprietary "miracle drops" and mineral concentrates against steroid-induced sodium retention and fasting regimens.
- `references/pill-to-pill-vs-food-administration.md` — Protocol distinguishing direct chemical/drug-to-drug interactions from meal/food administration preferences when combining slots/doses.
- `references/creatine-glucocorticoid-and-rft-distortion.md` — Evaluation of Creatine Monohydrate against Dexamethasone edema, Cushingoid fluid retention, and spurious serum creatinine distortion during TB clinic RFT monitoring.
- `references/supplement-weight-diet-assessment.md` — Framework for supplement questions about diet/weight and magnesium-specific evidence boundaries.
- `references/acute-prodrome-supplement-evaluation.md` — Framework for evaluating OTC supplements and antipyretics for acute cold/flu prodrome against chronic regimens.
- `references/interaction-source-guide.md` — which URLs to use for each drug and how to navigate each source's layout.
- `references/cvs-fasting-break-and-zero-microwave-triage.md` — Framework for zero-microwave and empty-chiller convenience store (myNEWS / 7-Eleven) nutrition triage during intermittent fasting and corticosteroid tapers.
- `references/zero-carb-restriction-steroid-regimen.md` — Clinical framework for evaluating zero-carb/very-low-carb restriction under glucocorticoids (Dexamethasone catabolism vs muscle sparing, fasted gastric vulnerability, fluid shifts).
- `references/wikipedia-api-medical-research.md` — how to use the Wikipedia API via curl for medical literature when other medical sites are blocked.
- `references/supply-gap-pyridoxine-inh.md` — case study: Pyridoxine supply gap bridging.
- `references/ppi-tb-steroid-interactions.md` — Pantoprazole interactions with TB regimen (Akurit-4) + Dexamethasone + Levetiracetam. Covers ideal timing, rifampin CYP induction vs PPI local action, and research method used when major medical sites were blocked.
- `references/late-morning-slot-shift-and-interval-derivation.md` — interval derivation from live regimen files (A→B 1h empty-stomach floor), late-morning B→E 12h-vs-20:00 contradiction, and drug-level confirm commands.
- `references/akurit4-timing-empty-stomach.md` — Akurit-4 (rifampicin/isoniazid) timing and empty stomach guidelines from Singapore HealthHub. Decision framework for "take now vs wait" scenarios when user is awake at irregular hours.
- `references/dexamethasone-interaction-profile.md` — Complete interaction profile from FDA label: what IS and IS NOT listed (calcium/antacid absent). Verified 2026-07-12. Use when researching dexamethasone interactions.
- `references/missed-dose-uncertainty-confabulation.md` — "Dah makan ke belum?" framework: physical count as ground truth, take-dose decision asymmetry, state-correction workflow for confabulated confirmations (Phase 5c).
- `references/l-theanine-fasting-and-neuro-regimen.md` — Assessment framework for L-theanine and non-protein amino acids during intermittent fasting (IF) alongside Levetiracetam and Dexamethasone.
- `references/chelated-magnesium-workout-recovery.md` — Clinical and biochemical evaluation of chelated magnesium (lysinate glycinate) for post-workout recovery, bivalent mineral absorption spacing (calcium separation), and bedtime dosing.
- `references/levetiracetam-early-dose-single-steroid-gap.md` — verified 2026-12-13 case: early letram before sleep, BID interval asymmetry, the untouched Dexa in the same slot, and the exact source quotes.
- `references/green-tea-egcg-dose-and-akurit-liver-load.md` — BOH green tea leaf/caffeine/EGCG quantities, EFSA 2018 infusion vs supplement thresholds, the unattributed-label-warning correction, and the Europe PMC DOI→PMID→abstract retrieval path.
