---
name: generated-report-integrity
description: Use when a script renders reports from logged data.
---

# Generated Report Integrity

A deterministic report generator is an **evidence renderer, not a content
author**. Because its output looks authoritative (fixed format, computed
numbers, pretty sections), fabrication inside it is far more damaging than a
model hallucination — the user has been trained to trust it.

Applies to any script that turns a JSON log into a human-facing report: diet
and nutrition summaries, health status, finance dashboards, cron digests,
uptime reports, audit summaries. Also applies when the user asks to
"cross-check", "double check", or reconcile a generated report.

## The three fabrication paths

Found and removed from `scripts/diet_report.py` on 2026-11-06. Every generator
accumulates these over time; check for all four.

### 1. Hardcoded quantity masked as a computed value

```python
# BAD — substring heuristic posing as a measurement
if "cycling" in workout.lower():
    if "79" in workout or "90" in workout:
        active_burn = 500
```

The report printed `Workout Burn: ~500 kcal` while the log actually held
`~350`. Nothing in the output revealed the number was a constant. Downstream
derived values inherited it: `Net Deficit: -1,538 kcal` was a triple guess
presented as fact.

**Rule:** a quantity comes from a structured field, or is **derived from one and
prints its inputs**. Prefer an explicit `{low, mid, high, basis}` object so
uncertainty travels with the value.

Never a default, never a "representative" figure, never a fallback ladder of
thresholds.

**And never the other extreme — deleting the estimate.** This rule originally
read "if the field is absent, print the absence". The owner rejected that on the
same day it shipped:

> "aku nak kau kira kira base on size/amount/portion yang aku bagi, bukan skip
> entirely, tu lagi susah aku nak track. Itu bukan membantu, malah buat lagi
> teruk keadaan."

A magic constant and a refusal are both failures of the same duty. The user
reports qualitative reality; converting it to a number is the generator's job.

### The estimation ladder

Apply in order, stop at the first that works:

1. **Explicit recorded value** — use it verbatim.
2. **Derive from recorded inputs** — compute and print the formula plus every
   input. Example: `burn = MET x 3.5 x kg / 200 x minutes`, minus one MET for
   resting, printed as `90.4 min x MET 3.5-5 x 62.8kg; gross 348-497, tolak rest 99`.
3. **Anchor to a prior record** — a comparative phrase in the log points at data
   you already hold; resolve it before assuming (see
   `references/portion-anchoring.md`).
4. **Name the missing input as a question** — `belum boleh dikira — perlu tempoh
   workout dalam minit`, plus a `Perlu diisi:` line. Never a silent `0`.

If a reader cannot recompute the number from the printed line, the line is not
finished.

**A count phrase is a range, not a point.** `~7-10 ketul ayam dalam tomyam` is
ladder step 3 (anchor to class density) plus an explicit band: log the midpoint
(8 ketul x ~9 g edible = 72 g -> 119 kcal) and print both bounds in `basis`
(`7 ketul = 104 kcal, 10 ketul = 145 kcal`), plus what was excluded (bone,
sauce not weighed). Two failure modes to avoid: quietly taking the low end so
the day looks lean, and taking the high end so the deficit looks safe. Also
say when the same dish was already counted in an earlier window — the
over-count risk is a label, not something to bury.

### 2. Static template claiming per-day facts

```python
report.append("  - Lutein: *20mg* (Gummy suplemen)")
report.append("  - Fitonutrien: Cinnamaldehyde & Eugenol (Air rebusan rempah)")
```

These lines rendered on days the user ate neither. The script had no concept
of "today's supplements" — it had a paragraph that always printed.

**Rule:** every claim-bearing line must be data-driven. Micronutrients,
supplements, adherence, streaks, "already verified" badges — render from an
explicit field and degrade to `Tiada data direkod` when empty. Grep the
generator for string literals containing units (`mg`, `kcal`, `%`, `hours`) —
those are the tell.

### 3. Reading the wrong source of truth

```python
meds = log_data.get("meds", {})          # day log — usually empty
# ... while ~/.hermes/med-status.json held all four completed slots
```

Result: the heading `STATUS UBAT HARIAN (100% COMPLETED)` sat above
`Tiada rekod ubat`. Both halves wrong — the heading asserted completion, the
body asserted absence.

**Rule:** each domain reads its own SSOT file. Cross-domain status (meds,
supply, taper, deploy state) is never inferred from a neighbouring log. A
missing file is reported as missing, and a section heading must not claim a
result the body contradicts.

#### Re-deriving a field the log already stores canonically (2026-11-18)

A generator can read the right file and still compute the wrong number, because
it carries its own copy of the formula. `diet_report.py --mode eod` printed
`TDEE Sedentary: ~1,729 kcal` (BMR 1441 x PAL 1.20) and `Defisit ~1,011 kcal`,
while the same day's entry already held canonical blocks:

```
burn.tdee_kcal            = 1657.2   # PAL-floor: BMR + max(0.15*BMR, device_active)
burn.device_active_kcal   = 19.5
deficit_uniform.kcal      = 939.2
```

72 kcal apart, ~7% of the deficit — small enough to look like rounding, large
enough that the report and the SSOT contradict each other in public. The
PAL 1.20 fallback predates the PAL-floor rule and silently overrode it.

**Rule:** when the entry stores a derived canonical block (`burn`,
`deficit_uniform`, `protein_floor_check`), the report *reads* it. It may not
re-derive the same quantity with its own constant.

- On drift >3%, quote the stored canonical value, and name the generator's
drift in the reply once ("script still pakai PAL 1.20, canonical 939 kcal").
- Never average the two, never quietly ship the script's number because it
  arrived first.
- When auditing a burn path, grep the generator for bare lifestyle constants
  (`1.2`, `1900`, `1729`) — a fixed PAL is the standard way this drift starts.

#### The workout-day version is bigger AND points both ways (2026-11-19)

Same generator, six days later, with a real 122-minute ride in the log. The 21:30 EOD cron
(`~/.hermes/cron/output/<job>/<date>_21-30-*.md`) printed:

```
Workout: Tiada senaman direkod
Tenaga Terbakar: 0 kcal
TDEE Sedentary: ~1,729 kcal          <- BMR 1441 x 1.2
Anggaran Defisit: ~770 hingga 770 kcal
```

while the same day's entry held `burn.device_active_kcal = 609.3`,
`burn.tdee_kcal = 2050.3`, `deficit_uniform.kcal = 1091.1` and `latest.json.workouts[]` held the
ride. Two separate defects, not one:

1. **Energy section re-derives TDEE with its own constant.** `sedentary_tdee = round(bmr * 1.2)`
   (line ~510) never reads `day_log["burn"]["tdee_kcal"]`.
2. **Workout section reads a text field that no longer exists.**
   `workout = log_data.get("workout", "Tiada senaman direkod")` (lines ~480/501) — the generator's
   default string became the answer, because watch workouts live in `burn` + `latest.json.workouts[]`,
   not in a hand-written `workout` key. This is fabrication path #1 (a default posing as a finding).

**Direction of the error depends on the day type — always state which:**

| day | canonical TDEE | generator TDEE | effect on printed deficit |
|---|---|---|---|
| rest day | 1,657 (PAL-floor 216) | 1,729 (PAL 1.2 = 288) | overstates by ~72 |
| workout day | 2,050 (device 609) | 1,729 | understates by ~321 |

So a run of "almost right" rest-day reports does **not** imply the workout days are fine. The gap is
`device_active − (0.2 × BMR)`, which grows with the session; it is 4.5× larger on a workout day.

Also caught in the same output: `Anggaran Defisit: ~770 hingga 770 kcal` — a band whose low and high
collapsed to the same number. A band must be emitted only when `low < high`; otherwise print a point
value. A degenerate band looks like an estimate and carries none of the uncertainty.

**Audit recipe (3 commands, no guessing):**

1. Read the delivered artifact, not the source: `read_file ~/.hermes/cron/output/<job>/<date>_*.md`.
2. Read the canonical block: `diet-log.json → logs[<date>].burn` and `.deficit_uniform`.
3. Diff them, and quote both in the reply ("cron 770, canonical 1,091, beza 321 kcal").

Fix needs owner approval because it is production code: read `burn.tdee_kcal` first, fall back to
PAL 1.2 only when the block is absent; read workouts from `burn.device_active_kcal` +
`latest.json.workouts[]` before defaulting to "tiada senaman". Full transcript and line numbers:
`references/diet-cron-vs-canonical-burn-20261119.md`.

### 4. A substring heuristic that matches a negation (found 2026-11-07)

```python
# BAD — "no workout today" contains the sport name
if "cycling" in workout.lower():
    active_burn = 350        # printed as "Tenaga Terbakar (Workout Burn)"
```

The log said `Tiada workout/cycling hari ini (boss sahkan 16:57)` — a statement
of *absence* — and the report still awarded 350 kcal of burn, because the guard
looked for the word `cycling`, not for the activity. Any keyword heuristic will
do this the moment a human writes a negative sentence in the same field.

**Rule:** before a keyword match awards anything, test for the negation first and
return zero. Keep the negative markers in one place so a new phrasing
(`tiada workout`, `takde senaman`, `no workout`, empty string) cannot slip past:

```python
_no_activity = any(m in wl for m in ("tiada workout", "tiada senaman",
                                     "no workout", "tak workout", "takde workout")) \
               or wl.strip() in ("", "tiada", "none")
```

Assert the absence in tests: a log string containing `cycling` *and* `tiada` must
render no burn line at all, not a smaller one. The same pattern bites adherence
fields ("belum makan"), deploy state ("not deployed") and reminders ("no reply").

## Guardrail design: advisory text, never a rewritten value (owner veto 2026-11-28)

When a number looks alarming, the instinct is to cap it. Do not. **Clamping a computed figure is
fabrication path #1 with better intentions** — the reader sees a number that no longer answers the
question it claims to answer.

Worked case: a 66 kcal logged day on a 1,657 kcal TDEE produced `deficit 1,591.2`. I proposed
`deficit = min(deficit, 750)` plus an intake floor at BMR. He rejected both, correctly:

> "Kalau kau benarkan clamp max 750, skrip akan paksa potong dan sorok nombor sebenar kau … Sistem kau
> sendiri menipu rekod kau."

Both variants hide the same thing: the floor variant silently *edits the intake* by implication, the cap
variant edits the deficit. The valid design is additive:

- arithmetic is always `reported == tdee - intake`, no branch may mutate it;
- the guardrail is a rendered `⚠️` line (`Protein 67.3 g < lantai 70.8 g`, `intake < BMR`), printed next
to the true number;
- test it as a hard invariant — for any synthetic `(tdee, intake)`, assert
  `reported_deficit == tdee - intake`, and pin one fixture: `(1657.2, 66.0) -> 1591.2`, never `750`.

Same rule for thresholds. A value may only be described as reaching a target when
`value >= target`; `67.3 g` against a `70.8 g` floor is `BELUM capai (gap 3.5 g)`, and a report that
writes "mencapai lantai" there has fabricated a pass with one word.

## Config can hold two mutually exclusive truths — check before grading

A profile is not automatically self-consistent. `diet-log.json.profile` carried both
`daily_deficit_target_kcal = 1400` (1.27 kg/wk) and `est_loss_per_week_kg = 0.45` (495 kcal/day). Two
generators picked different fields and produced two different pass/fail verdicts for the same day.

**Rule:** before a report grades a day against a target, resolve the target and assert consistency:

```python
implied = round(est_loss_per_week_kg * 7700 / 7)
if abs(daily_deficit_target_kcal - implied) > 25:
    warn("profile bercanggah: target X vs est_loss implies Y")
```

Name both values and the contradiction in the reply — do not silently pick one, and do not average them.
A target that permits eating `tdee - target` below BMR on a rest day is arithmetically impossible to hit
and will be reported as a permanent deficit; say that plainly instead of grading against it.

**Also: provenance fields are part of the value.** `latest_weight_kg = 59.0` means nothing without
`measured_date` (here `2026-11-15`, 13 days stale). Every biometric line must render the date, and a
missing date renders as `(tarikh tiada)` rather than a bare number that reads as current.

## Additional invariants

- **Per-item, not lump sum.** A total built from many items must render one line
  per item — `name (~120g): ~22 kcal | P 1.1g | C 4.7g | F 0.2g` — with a basis
  line underneath saying where the portion came from (`↳ anchor: rekod 1 Nov`) or
  that it is provisional (`↳ BELUM PASTI — guna 30g sementara`). A lumped
  sentence hides every assumption, so the user cannot correct one row and ends up
distrusting the whole report. He asked for this format back explicitly.
- **Aggregates come from the same item list.** kcal and macros computed from two
  independent passes will disagree; sum both from one list.
- **Count a food once per day, not per keyword hit.** Occurrence counting inflated
  a potassium estimate to ~3,200 mg because `ayam` appeared in three meal lines;
  once-per-day gave ~2,075 mg. Print the assumed portion next to every line.
- **Attribution is part of accuracy.** Crediting a correct total to the wrong item
  is a fabrication of provenance — potassium from coconut water must not be
  reported as "timun & tomato".
- **Ratios of two guesses stay ratios.** If both inputs are estimate bands,
ship a range (`~1,038 hingga 1,577 kcal`), not a midpoint dressed as precision.
- **Surface drift, don't hide it.** Cross-check derived totals against logged
totals (`P*4 + C*4 + F*9` vs stored kcal) and print the discrepancy when it
exceeds ~3%. Silent renormalisation is a smaller version of the same sin.
- **Unresolved stays unresolved.** `sedang dibuat`, `pending`, `in progress`
must render as such — never collapse into "done".
- **No whole-record duplication across sections.** A keyword scan that pulls
meal lines into a "drinks" section repeats entire records; use a dedicated
field instead.
- **A section heading must not assert a status the body does not prove.**
- **A partial day is not a day total.** With the feeding window still open, the
  cumulative intake and the derived `Net Defisit Harian` are provisional. Either
  omit them or label them explicitly (`~240 kcal setakat ni`, `defisit belum
  valid — window buka 2:20pm`). A deficit computed off one meal out of an
  unfinished day is the same sin as a hardcoded constant: a number that looks
  measured but answers a different question.
- **Never let a "window closed / day complete" line print while the window is
  open.** Closing text is state, not boilerplate — it must be gated on the
  window-close time from the log.

## When the owner challenges an estimate (2026-11-07)

The owner does not always know the number, but he reliably knows when a number
is wrong in *direction*: "Ayam korea tu kan bertepung, bukan sepatutnya kalori
lagi tinggi ke?" That question is a signal to re-derive, not to defend.

**Two-factor re-derivation.** For any coated/processed version of a food, the
raw item changes in two opposite directions and only the net matters:

1. **Energy density per gram goes up** — batter/flour/sauce absorb frying oil
   and add sugar. Plain cooked chicken flesh ~165 kcal/100g; battered fried
   ~300 kcal/100g (260–320); Korean sweet-glazed ~320–360 kcal/100g.
2. **Mass per unit volume goes down** — airy batter is less dense. A 1-inch
   cube (16.4 cm³) of solid flesh is ~17.2g (1.05 g/cm³); the same cube of
   battered fried chicken is ~14g (0.85 g/cm³).

Net for a 1-inch cube: ~28 kcal plain flesh vs ~42 kcal battered, ~1.5x — real
but not explosive, because the piece is tiny. State both factors explicitly and
show the arithmetic; "lebih tinggi sikit je sebab ketul tu 14g" lands, a bare
revised number does not.

**After any revision, re-derive item kcal from macros.** `item.kcal` must equal
`round(P*4 + C*4 + F*9)`; when it does not, the item list and the total disagree
and the report is internally fabricated even if each row looks plausible. This
session's first revision produced 361 kcal of rows summing to 375 kcal of macros
— fixing the rows to macro-derived kcal (375) is what made the total defensible.
Then re-sum totals from the item list and re-print the ±15% band.

**Path covered:** claims like "tak dapat diukur, ini tekaan berasaskan komposisi
tipikal" for sodium should stay attached after a revision, not get dropped when
the numbers get better.

## N-day pattern analysis ("how's my eating over 2 weeks")

Aggregate from the log, never from memory, and compute with code: count of days
with data, mean/median/min/max kcal, protein g/kg against the *latest weight*,
fasting-hours mean and range, days under target, and weight delta with its dates.

Every dimension carries its own completeness flag, and the flag changes the
sign of the error:

- **Intake logged?** Unlogged food biases intake *down* — the deficit is smaller
  than reported.
- **Workouts logged?** Under-logged exercise biases burn *down* — the deficit is
  larger than reported.

State both directions and ask one completeness question rather than asserting a
verdict from partially-logged data. A 13-day run at a mean well under BMR is a
crash-diet pattern, and saying so plainly (with the protein g/kg and the
kg-per-day drop) is the deliverable — not a softened "you're doing great".

## Cross-check protocol ("revise, double check, my side vs your side")

Run read-only first; write nothing without explicit approval.

1. **Their side** — pull the user's verbatim messages for the day. On Hermes:
   `~/.hermes/state.db`, table `messages`, `WHERE role='user' AND timestamp
   BETWEEN <MYT day start> AND <MYT day end>`. This catches corrections
   already given ("actually 2 ketul, not 1") and items mentioned that never
   reached the log.
2. **System side** — dump the day's log entry: items, breakdown, sum vs stored
   total, derived aggregates, ranges, timing fields.
3. **Adjacent SSOT** — med status, chain state, reminder counts. A slot that is
   due, has fired 3 reminders, and has no confirmation is a real gap, not a
   logging detail.
4. **Generator side** — *actually run the script* and diff its output against
   the log. Reading source is not enough: path #1 above was invisible in a
   skim but obvious in output (`~500` vs `~350`).
5. **Report mismatches as a numbered list**, each with the evidence you saw.
   State the corrected range. Do not smooth anything over.

Pitfall: unconfirmed items stay out of the log. If the user asks "should I add
X?" and never confirms eating it, the correct state is "not logged" — and the
report must say so rather than quietly including it.

### Grading a day's log: evidence before the verdict (2026-11-13)

Calling a logged day "garbage" / "unreliable" is a factual claim and needs the
same evidence standard as a printed number. Two mistakes happened in one session:

- The verdict was issued from the JSON alone (one `meal_items` row ⇒ "log 9 Nov
  tu sampah"). The owner's reply was blunt: *"Apa proof kau log 9 nov sampah??"*
- After pulling the transcript, the honest finding was much narrower: the
  **activity side was solid** (watch 713 kcal, avg HR 131, net 614) while the
  **intake side was incomplete**, because an ~21:30 meal was never itemized — it
  only surfaced in the *next* day's message (*"Semalam last aku makan jam
  ~9.30pm"*). Label the whole day "garbage" and you throw away the good half.

Procedure before grading a day:

1. Pull that day's **user** messages and read them in order (query is in the
   Cross-check step above). A day can span several sessions — filter by
   `timestamp`, never by session id.
2. **Prove exhaustiveness** before claiming "no message exists": query
   `~/.hermes/profiles/*/state.db` for the same window (0 rows = single source).
3. **Classify per side**: intake / activity / meds. One side being incomplete
   says nothing about the others.
4. **Separate the two causes**: NEVER-REPORTED (no message exists at all) vs
   DROPPED (message exists, log lacks the row). Different diagnosis, different
   fix, different sentence to the user.
5. Use the **narrowest true label** — `INCOMPLETE (1 hidangan dilaporkan;
   hidangan ~21:30 tak diitemize)` — not "sampah", not "salah kira".
6. Persist the finding in the entry itself (`data_quality`, `unlogged_meal`,
   `deficit_status: OVERSTATED`, message ids) so the number cannot be quietly
   reused as a baseline weeks later.

- **A one-meal day must not print as a 24-hour total.** The 21:30 cron report
  rendered `TOTAL KALORI MASUK (24 JAM): ~164 kcal` off one meal, nobody caught
  it, and that figure then justified the next day's fasting anchor. Gate the 24h
  total on meal-count/window completeness; when short, print the question
  (`hidangan malam tiada rekod — ada lagi?`) instead of a confident total.
- **Projection is not intake.** A planned meal (`2 telur + separuh tomato = 172
  kcal, PROJEKSI`) may be shown, but must live in a clearly named projection
  field and be *deleted*, not amended, when the real report arrives. Items the
  user then says they skipped render as `0 kcal (tidak dimakan)` — never silently
  dropped, because the delta is exactly what the owner checks.
- Raw transcript, SQL, message ids and the exact labels for this case:
  `references/day-completeness-forensics-20261113.md`.

### Adjudicated gaps: attribution and data are two separate axes (2026-11-13)

Once the transcript replay closes the *attribution* question ("not an agent
error, not a dropped row"), a generic `INCOMPLETE` badge still reads as an open
accusation. The owner said so plainly: *"kenapa data 9 november masih consider as
'incomplete'? Kan tadi dah resolve guna /goal?"*

Split the status in two and state both axes in the reply:

- **Attribution — CLOSED.** N/N messages replayed, other profiles 0 rows → the
  meal was never reported, it was not lost.
- **Data — OPEN.** The meal exists (next-day quote) but with no jenis/kuantiti,
  so no kcal can be filled in without inventing it.

Then relabel the entry from the generic badge to
`DATA GAP (adjudicated <date>) — bukan ralat agen; <what is missing>` and add an
`adjudication` block `{date, method, finding, verdict}`. Two failure modes to
avoid:

1. **Do not upgrade the badge to `OK` because the investigation finished.** That
   turns an honest gap into a fabricated 24-hour total.
2. **Do not leave the generic `INCOMPLETE` badge in place** after adjudication —
   it implies an unresolved agent error and the owner will (rightly) push back.

Close it only on new owner input, and offer the two closure routes explicitly:
(a) describe the meal → log it → `OK`; (b) confirm nothing else was eaten → drop
`unlogged_meal` → `OK`. Choosing between them is the owner's call, not yours.

### Whole-record export ("keluarkan semua data, tulis dalam markdown")

When the owner asks for the full record as a file, render it from the log
programmatically — never hand-assemble it, never sample:

1. Sections: profile + policies · weight trajectory with deltas · **every** day
   item-by-item with its basis line · aggregates · data-quality register · open
   items.
2. One `### <date>` heading per entry in the log, and the header must state the
   day count and exact date range so a missing day is visible at a glance.
3. Aggregates computed from the same item rows, printed **with their bias** — a
   mean over `SCALAR_ONLY` and incomplete days is not "average intake".
4. Name which era is auditable (`SCALAR_ONLY` daily figures vs item-level days).
5. Deliver as `MEDIA:/path` with a short section index in the chat, then stop.

Working generator, dedupe pitfall and verification counts:
`references/full-record-export-20261113.md`.

### Second export run — what the first shape was missing (2026-11-19)

Same request six days later ("biodata / track diet aku since awal sampai harini, including all metrics"). Five additions made it usable:

1. **A §0 key-metrics block before the detail.** He scans numbers before prose: weight phase, BMR/TDEE,
   day count, mean intake, mean protein g/kg, mean deficit + projection, IF range. State in that block
   *which day-set* the means come from (audit-able days only) — otherwise the file repeats the
   cross-era averaging error the body warns about.
2. **Split the weight trajectory into a gain phase and a loss phase.** A naive
   `first − last = Loss X` prints **`Loss -6.8 kg`** for 53 → 59.8 kg (a steroid-driven *gain*). Emit
   "Fasa naik" (53 → 71 kg = Gain +18.0) and "Fasa turun" (71 → 59 = Loss 12.0) separately, then the net
   from baseline, and say whether the pre-steroid weight has been recovered (it has not).
3. **Read BMR/TDEE from the live calibration block, and warn when the profile disagrees.**
   `diet-log.json.profile.bmr_kcal_at_latest_weight` said 1,449 while
   `hermes-huawei-sync/data/latest.json.tdee_calibration.bmr_kcal` said 1,441 — print the live number,
   print the stale one, and label which to use. Same for TDEE: canonical PAL-floor 1,657 vs legacy
   BMR×1.20 1,739, labelled legacy.
4. **A data-quality register is not optional at 29 days.** 15 SCALAR_ONLY + 1 DATA GAP out of 29 meant
   the headline averages had to be computed twice (all days vs item-level days) and both printed.
5. **Verify magnitudes, not just counts.** `txt.count('### ') == len(logs)` is necessary but not
   sufficient — see the formatting bug below.

**Pitfall — a "tidy the decimals" helper silently corrupts values.** This generator used
`f"{v:.{nd}f}{suf}".replace(".0" + suf, suf)` to drop trailing zeros. On `19.08` the substring `.0`
matched *inside* the number, so a 19.08 h fast rendered as **`198 j`**, and `54.0 g` protein printed as
`54 g`. Nothing raised. Recipe: never post-process formatted floats with `str.replace`; if a trailing
zero must go, test `float(s) == int(float(s))` first. Then grep the rendered output for physically
impossible magnitudes (fasting > 24 h, protein > 300 g, weight outside 40–120 kg) before delivering —
the owner reads numbers and a 198-hour fast destroys the whole file's credibility.

Capture from that run (section skeleton, the five additions, verification commands):
`references/full-record-export-20261119.md`.

## Regression tests that actually catch fabrication

Assert the *absence* of the fabricated output, not just the presence of new
output:

```python
def test_burn_comes_from_log_not_hardcoded():
    out = run_report(log_with_burn_350)
    assert "~350 kcal (julat 250-400)" in out
    assert "*Tenaga Terbakar (anggaran log):* ~500 kcal" not in out

def test_micronutrients_only_from_explicit_field():
    out = run_report(log_without_micronutrients)
    assert "Tiada data direkod untuk mikronutrien" in out
    assert "Lutein" not in out and "Selenium" not in out

def test_missing_source_file_is_reported_not_invented():
    out = run_report(log, med_status_path="/nonexistent.json")
    assert "med-status.json tiada entri" in out
    assert "Slot A" not in out
```

Beware fragile negative assertions: `assert "500 kcal" not in out` fails on
`~1,500 kcal` (a BMR line). Anchor on the full rendered line instead.

Also test the boundary: a workout string containing the magic substrings
(`79`, `1:19`, `90`) with a log value of 350 must still print 350.

## Explaining the defect to a non-engineer

Jargon in a diagnosis reads as evasion. "Aku tak faham ayat kau" arrived after
a fix proposal phrased with "artefak" and "hardcode".

Order: **what is wrong in everyday words → what you will change → what number
the user will see differently.**

- Instead of "the burn heuristic is hardcoded": "ada nombor 500 ditulis terus
dalam kod, jadi dia guna 500 tak kira apa"
- Then: "aku nak suruh dia ambil nilai dari log"
- Then: "defisit jadi ~1,038-1,577 kcal, bukan -1,538 satu nombor"

## Deployment gap reminder

Fixing source is not fixing the report. After a source fix, verify the live
copy the runtime actually invokes (e.g. `~/.hermes/scripts/diet_report.py`)
and say plainly which version produced the output the user just saw. "Committed"
and "live" are different states; state both.

**Check the direction of the drift before deploying.** On 2026-11-28 the live copy was **683 lines** while
the SSOT `scripts/diet_report.py` was **617** — and the extra 66 lines were the owner-visible fixes (BMR
profile corrected to 157 cm / 27 y, `_resolved_band_burn`, nested `workout_met_band` schema). Deploying
the SSOT revision as-is would have regressed both and silently changed every TDEE in the report.

Rule: `diff -u <ssot> <live>` and classify each hunk as *intentional live fix* or *stale live residue*
before any manifest deploy. Capture the intentional hunks into source first, then deploy. A line-count or
mtime comparison alone tells you there is drift, never which side is ahead.

## Live-copy drift: verify output, don't relay it

The deployment gap is not hypothetical. On 2026-11-07 the live runtime copy
`~/.hermes/scripts/diet_report.py` still printed the hardcoded potassium,
selenium, lutein, cinnamon-drink and "window closed" lines that the source fix
had removed — plus a `-1,560 kcal` daily deficit from one meal inside an open
window. Full line list and the handling procedure:
`references/live-report-output-drift.md`.

**Rule:** a deterministic report is *evidence to be checked*, not the answer to
be pasted. Before any generated report reaches the user:

1. Run it — reading source hides this class of drift.
2. Diff each claim-bearing line against that day's log entries.
3. Rebuild unsupported sections from the log; keep the required section
   structure, drop the invented content.
4. Name the drift in the reply, once. Silent workarounds leave the live defect
   alive for the next session.

A format that is stable is exactly why this check cannot be skipped: the user
recognises the shape and reads the numbers as verified.

**The delivery path is part of the report's integrity.** On 2026-11-07 the same
report was not rendering at all: the cron job that ships it was `blocked_config`
(unpinned job inheriting an exhausted global provider), and its prompt had lost
the reporter command entirely. Checking the script alone would have missed it —
when the owner says "why didn't my 9.30pm diet cron work", diagnose the schedule
and provider axis too (see `cron-provider-model-resolution`), then re-read the
*delivered* output.

## Auditing a closure / HOLD verification report

The nightly closure summary is a generated report too, and the same rule applies:
a status word with no evidence behind it is worse than no report. On 2026-11-24
the owner asked "apa yang kurang dekat sini?" about two such reports. Reusable
findings:

1. **`Final repo: NOT CLEAN` with no numbers is unactionable.** Demand:
   `git status --porcelain` count, `git status --porcelain -uall` count,
   tracked-modified count, HEAD sha, ahead/behind vs `origin/main`.
2. **Counting mode must be stated.** Default `--porcelain` collapses an untracked
   directory to one line (22) while `-uall` expands it per file (88). Two reports
   of the same tree then look contradictory — observed exactly this, and both
   were correct. Zero tracked changes plus untracked residue is a different state
   from "dirty", so say which one it is.
3. **`Primary result: HOLD` + `Owner decision: NOT REQUIRED` is a contradiction.**
   A HOLD is blocked on something; name `blocked on X, cleared by Y`. If nothing
   can clear it, it is not a HOLD, it is an unowned failure.
4. **Delivery claims need the artifact.** `ATTEMPTED_NO_ERROR` is not delivery
   evidence; require the message text/hash, channel id, and what a receipt would
   look like.
5. **Drift claims need the declaring file and the exact clause**, plus a
   recommended action. "Live ≠ manifest, will violate §7" without naming the
   file that declares the deployed ref forces another round trip.
6. **Every finding needs priority, effort, risk and the do-nothing consequence**
   — otherwise the owner has to rank the report himself, which is the work he
   asked the report to do.

Applies to any status report rendered from logged state, not just this nightly
job: a section heading must not assert a result the body cannot support.

## Case study

- `references/diet-report-case-2026-11-06.md` — the three paths in full, the
  before/after report output, the burn-estimate design that replaced the
  heuristic, and the 13-test file layout.
- `references/portion-anchoring.md` — resolving "saiz asal" / "amount sama macam
  before" / "sederhana besar" into grams from prior records, plus the
  accuracy-vs-auditability distinction when the owner asks which version is right.
- `references/live-report-output-drift.md` — the stale lines the live copy still
  emitted on 2026-11-07, the diff-against-log procedure, and reusable
  volume-geometry portion anchors (1in cube, fried-chicken densities, ±15% band).
- `references/estimate-revision-and-pattern-audit.md` — the battered-vs-plain
  re-derivation worked example, macro-row reconciliation, and the multi-day
  pattern audit table with its per-dimension completeness flags.
- `references/day-completeness-forensics-20261113.md` — proving whether a day is
  genuinely under-reported (transcript pull, profile sweep, never-reported vs
  dropped), the label standard that replaced "sampah", and the 21:30 cron report
  that printed a one-meal day as a 24-hour total.
