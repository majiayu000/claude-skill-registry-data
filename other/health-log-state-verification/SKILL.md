---
name: health-log-state-verification
description: Use before logging med intake or answering fasting-time questions.
---

# Health Log State Verification

Verification layer that sits ON TOP of the user-owned `med-tracker` and `diet-tracker` skills.
Those two own the detection patterns, CLI workflow, and report formats — do not duplicate them here.
This skill owns one question: **is the value I am about to write or report actually consistent with live state?**

## Core rule

Static heuristics are the LAST fallback, never the authority:

| Tier | Source | Authority |
|---|---|---|
| 1 | Live phase/state files (`dexa_taper.json` phase for today, `med-status.json`, `diet-log.json`) | authoritative |
| 2 | `med-schedule.json` `meds[slot].drugs` (which drug_ids a slot really holds) | authoritative for membership, STALE for dosage |
| 3 | `med_resolve.py` time bands, report templates, static dosage strings | heuristic only |

When tier 3 disagrees with tier 1, log per tier 1 and say in the reply that you overrode the heuristic.

## 1. Dexamethasone: taper phase beats the time band (verified 2026-11-08)

`med_resolve.py dexa --time HH:MM` maps by fixed bands assuming TDS: before 10:30 → `dexamethasone_1` (B), 10:30–14:30 → `dexamethasone_2` (C), after 16:00 → `dexamethasone_3` (D).

**Verified failure:** 2026-11-08 11:10, phase 14 (2026-11-04 → 2026-11-17) = *5mg OD morning only*. Resolver returned `dexamethasone_2` / slot C, which has zero dose that day; correct log was `dexamethasone_1` in slot B. Logging the resolver's answer would have written a phantom midday dose and left slot B dexa pending → reminder spam.

Procedure before ANY dexa confirm:
1. Read today's phase from `~/.hermes/dexa_taper.json` → `phases` where `start <= today <= end`; take `freq` + `dose_morning/midday/afternoon`.
2. Apply `active_slots_by_freq[freq]` (OD = A,B,E · BD = A,B,C,E,F · TDS = A–E · STOP = A,E) and `slot_dexa_mapping` (B=morning, C=midday, D=afternoon TDS-only, F=afternoon BD-only 14:00).
3. Confirm the drug_id that `med-schedule.json` `meds[slot].drugs` actually contains (B → `dexamethasone_1`, C → `dexamethasone_2`, D → `dexamethasone_3`, F → `dexamethasone_f`).
4. Log drug-level with `--at` + `--source-text`, then read back.

Never log slot C/D/F dexa on an OD or STOP phase. `med-schedule.json` static dosages (e.g. C shows "4mg") are stale by design — the taper file is the dose authority.

### When the taper table and the owner disagree, surface it — never silently pick one (2026-11-18)

Phase 15 starts 2026-11-18: `freq: OD`, `dose_morning: 4`, `total_mg: 4`. The previous
day's entry carried the owner's correction *"18 Nov hari terakhir 5mg"*, and slot B was
already logged that morning as 5 mg. Two sources, 25% apart, neither a typo:

- Do **not** patch `dexa_taper.json` from a chat claim. A table edit moves the dose for
the whole 14-day phase; that is a doctor-directed change, not a logging fix.
- Do **not** re-assert either number as the day's dose. Ask one line (*"dexa hari ni
  4 mg atau 5 mg?"*) and leave the conflict in the entry's `pending` so it survives the
  session — a resolved-looking log is worse than an open question.
- The **write** was never in doubt, only the **label**: on an OD phase slot B owns the
  morning dose regardless of mg, so log the intake and carry the disputed dose in prose.
- Same shape for any scheduler-vs-owner conflict (schedule window vs stated time, supply
  count vs physical count): the physical artifact and the owner's words outrank the table
  for *what happened*; the table outranks them for *what is prescribed*. Say which axis
  you used.

### Inactive slots still print as `—` in `chain_calc.py --display`

On an OD phase the display read
`A ✅ 08:30 → B ✅ 09:40 → C ✅ 15:30 → F — → D — → E ✅ 20:50` — which looks like two
missed doses. Check the JSON `chain_calc.py` emits, `slots[SLOT].active` (`D` and `F` =
`false`, `status: inactive`). `--display` is a chain picture, not a completeness
verdict — never report an inactive slot as pending, never chase it with a reminder.

Case detail (taper conflict wording, display-vs-JSON evidence, hook pre-log at 20:50,
day close figures): `references/dexa-od-transition-20261118.md`.

### A recap read shows D and F as `NO ENTRY`, and C with no dexa — on an OD phase that IS the correct state (2026-11-27)

A mechanical pass of `med-status.json` for a day recap prints `A completed · B completed · C completed ·
D NO ENTRY · E NO ENTRY · F NO ENTRY`, and slot C's row carries only `calcium` + `calcitriol` (17:41).
Nothing is missing. Phase 15 (18 Nov–1 Dec) is `freq: OD`, and `active_slots_by_freq['OD'] = A,B,E` — D and
F hold no drug at all, and C's membership on this phase is CC only.

Procedure before a recap calls any slot missing:

1. Read today's phase from `dexa_taper.json`, then `active_slots_by_freq[freq]` — an inactive slot has no
   entry **by design**; don't ask for it, don't flag it, don't chase a reminder for it.
2. Confirm slot membership with `med_resolve.py cc` (compound → `calcium` + `calcitriol`), never with a guess
   that "C should also have dexa".
3. During a daytime recap the only legitimately pending slot is **E** (levetiracetam ~20:00); report it as
   *"belum, due ~20:00"*, never as *"tertinggal"*.
4. Quote the recap **from the JSON you read** (`data['meds'][SLOT][date]` per drug), not from the phase table
   — the table says what should exist, the JSON says what was written.

**OD/STOP deactivation is dexa-specific — it does not deactivate CC.** Slot C still carries `calcium` + `calcitriol`, and CC legitimately rides the buka meal on an OD phase. Verified 2026-11-12 (phase 14, OD, 5mg morning): `med_resolve.py cc --time 14:15` → compound `cc` = calcium 500mg + calcitriol 1 tablet, slot C; `med_confirm.py C --compound cc --at 14:15 --source-text "dah makan cc jam 2.15pm tadi"` → both drugs `taken 14:15`, `overall: completed`, `supply: {calcium: null, calcitriol: null}` (null supply is normal, not a failed write). Do **not** refuse, defer or re-slot a CC confirmation because `active_slots_by_freq['OD']` reads `A,B,E` — that map is about dexa dosing, not slot membership. The `dah makan` + `cc` wording also satisfies `COMPLETION_RE` + `_source_mentions_drug` on the compound path, so no fallback split into per-drug calls is needed.

**The wrong-invocation tell (verified 2026-11-23).** Reaching for the drug-level path on a CC report —
`med_confirm.py C calcium --at 14:40 --source-text "Dah makan cc jam 2.40pm"` — returns
`REJECTED: source-backed CONFIRM_INTAKE required`. That is not a wording defect in his message:
`_source_mentions_drug` looks for `calcium`/`calcitriol` in the source text and `cc` contains neither.
Do **not** ask him to rephrase, and do not paste component names into `--source-text` to force a pass
(same fabrication class as §2's paraphrase rule). Re-issue as `--compound cc`, and expect
`idempotent: true` when the gateway hook already wrote both drugs at that minute (2026-11-23: hook logged
`calcium` + `calcitriol` 14:40 before the session's call; supply read `null`, so no decrement happened).

### A CC stated as a list item fails `COMPLETION_RE` (verified 2026-11-14)

The owner sometimes reports the whole buka meal as a numbered list and buries the dose inside it
(*"Dah berbuka ~2.20pm dengan: … 5. Makan cc jam 2.50pm …"*). The drug token resolves fine —
`_source_mentions_drug` is satisfied — but the compound path also demands `COMPLETION_RE`, and the
list clause has no `dah/sudah` attached to `makan`:

```
med_confirm.py C --compound cc --at 14:50 --source-text "Makan cc jam 2.50pm" --dry-run
→ {"ok": false, "error": "REJECTED: source-backed intake completion wording required"}
```

Rule: **report the gap, ask one line, do not manufacture a pass.**

- Do NOT splice the list's opening clause onto the CC line (`"Dah berbuka ~2.20pm … Makan cc jam 2.50pm"`)
  or substitute `"dah makan cc jam 2.50pm"` as `--source-text`. The `Dah` in his message attaches to
  *berbuka*, not to the dose — feeding it to the gate is fabricating evidence, the same failure class as
  paraphrasing a rejected confirm.
- Do NOT silently drop the dose either. Record it in the meal log as a 0 kcal row with `basis` naming
  the verbatim claim and the pending gate, so the day's record shows the dose happened.
- Ask for the minimum: *reply "dah makan cc 2.50pm"*. Then write it verbatim with `--compound cc --at 14:50`.

### Two extra tells the resolver leaves behind

- **`"dosage": "0mg"` in the resolver output means the slot does not exist in today's phase.** Correct drug_ids always resolve to a nonzero phase dose. Treat `0mg` as a hard reject of the returned slot, not a cosmetic quirk — it is the cheapest signal that the time band guessed wrong. (Recurred 2026-11-10: `med_resolve.py dexa --time 10:58` → `dexamethasone_2` / slot C / `0mg` on phase 14 OD.)
- **The user's own slot word outranks the clock band.** `dexa pagi` = morning dose = `dexamethasone_1` regardless of what time the message arrives. The band's 10:30 cutoff is only for a bare `dexa` with no period word. Logging `dexa pagi` at 10:58 into C is a phantom-dose write even though 10:58 technically falls inside the C band. Same for `tengahari` → C, `petang` → D/F — but still cross-check `freq` in the taper file, since OD/STOP phases have no midday/afternoon dose at all.
- **A stated clock time is not a period word — it does not rescue the band.** Verified 2026-11-17 11:00, phase 14 still OD (5 mg morning): *"Dah makan letram dan dexa 11am"* carries no `pagi/tengahari`, so the band ran — `med_resolve.py dexa --time 11:00` → `dexamethasone_2` / slot C / `"dosage": "0mg"`. Third recurrence of the same tell (11-08, 11-10, 11-17). The taper file decided: slot B, `dexamethasone_1`, 5 mg. Always read `dexa_taper.json` `freq` **before** calling the resolver on dexa, and say in the reply which authority overrode which.
- **`med-tracker`'s drug table is stale on Akurit.** It maps `akurit / akurit-4` → `akurit_4`; the live resolver returns `akurit_2`, 4 tablet, slot A on every call (2026-11-17 included). Akurit-4 is retired — never display it. Trust `med_resolve.py`, and don't patch `med-tracker` (user-owned).

### Multi-drug messages

One message can carry several doses at different times (e.g. "pagi 6.40 akurit + pyridoxine … 10.58 baru lepas makan letram dan dexa pagi"). Log each drug-level with its own `--at` and a `--source-text` quote from the relevant clause — never one slot-level call, and never the whole message pasted as source for a dose it doesn't describe. Full sequence, with raw output: `references/multi-dose-logging-20261110.md`.

**Same slot, two different times (verified 2026-11-12).** Slot membership is not one-dose-per-slot: B holds both `dexamethasone_1` and `levetiracetam_b`. "dexa jam 8.32am, letram jam 8.40am" therefore needs **two drug-level writes in the same slot**, not one slot-level call — `confirm_slot()` stamps every drug in the slot with a single time and would flatten 08:32/08:40 into one value (med-tracker Bug #5, user-owned reference).

Expected intermediate shape: the first write returns `overall: "partial"` with only that one drug in `drugs`. That is correct state, **not** a failed write — do not "complete" it with a slot-level `--at`, and do not re-issue the first drug. Only after the second drug-level write should `overall` read `completed`. Raw outputs: `references/same-slot-split-times-20261112.md`.

## 2. Every drug-level write requires `--source-text` (dry-run AND real)

`med_confirm.py --dry-run B dexamethasone_1 --at 11:10` returns `REJECTED: source-backed CONFIRM_INTAKE required`.
The real write rejects identically — verified 2026-11-11: `med_confirm.py B levetiracetam_b --at 09:30` → `{"ok": false, "error": "REJECTED: source-backed CONFIRM_INTAKE required"}`; the same call with `--source-text "Dah telan letram dan dexa pagi jam 9.30am"` succeeded. `med-tracker`'s "How to Log — Drug-Level" example (`... B dexamethasone_1 --at 08:16`, no source flag) predates the gate and is stale — do not follow it verbatim.

The gate (`_source_mentions_drug`) is lenient on wording: it resolves each token against the slot, so `letram` → `levetiracetam_b` and `dexa pagi` → `dexamethasone_1` pass with no completion words. Only the compound path additionally demands `COMPLETION_RE` plus `cc`.
Add `--source-text "<user's exact words>"` and the preview prints: `[DRY-RUN] Would mark <drug> in slot <X>: pending -> taken at HH:MM`.
Use the dry-run on the first drug-level confirm of the day in a multi-drug slot, then confirm for real.

### 2a. One time, several drugs in the same slot → slot-level `--at` is valid (verified 2026-11-24)

When he names **two drugs of one slot at one clock time** (*"Dah makan akurit dan pyridoxine jam 7.35am"*,
slot A), the slot-level path is correct and cheaper than two drug-level writes — provided `--source-text`
is present, which runs the same gate:

```
med_confirm.py A --at 07:35 --source-text "Dah makan akurit dan pyridoxine jam 7.35am"
→ ok:true, overall:"completed", akurit_2 taken 07:35, pyridoxine taken 07:35, EXIT=0
```

Discriminators, so this does not become a licence for the Bug #5 flattening:

- **Same slot + same stated time → slot-level OK.** Different slots, or different times inside one slot
  (§ "Same slot, two different times") → one drug-level write per drug, every time.
- **`--source-text` is mandatory**; the no-source slot-level example in `med-tracker` is stale, and without
  the flag the write stamps every drug in the slot with zero verification.
- Read back `med-status.json` at `data['meds'][SLOT]['YYYY-MM-DD']` per drug (§ read-back checklist 0) —
  `overall: completed` from the CLI is not the proof, the two explicit drug rows with times are.
- Late-but-legit window (A window 06:00–07:30, dose 07:35) needs no re-derivation and no HOLD hunt — the
  gate accepted it, log at his time and move on.
- Two drug-level writes also work here (`A akurit_2` then `A pyridoxine`, both `--at 09:20 --source-text`
  → `partial` then `completed`, verified 2026-11-26 at 09:20 against the A window 06:00–07:30) — but the
  slot-level call is one write instead of two and gives the same state. Prefer slot-level for
  same-slot/same-time; keep drug-level for anything the slot call would flatten.

## 2b. Prior-day doses can't be backdated — report the gap, don't absorb it

`med_confirm.py` is date-implicit: every write lands on `date.today()`. There is no `--date` flag. So when the user reports a dose from yesterday ("semalam letram malam 8.20pm"):

- Do **not** log it — writing yesterday's evening dose into today's slot E is a false record and will block today's real reminder.
- Do **not** silently drop it either. Check `med-status.json` `meds[slot][previous_date]`; if absent, say plainly "semalam tak ada record" and state that the script can't backdate, so it lives in chat only.
- Still use the reported time for gap arithmetic (tool-computed, e.g. `20:20 → 10:58 = 14j 38m`) — the dose happened even if the SSOT row is missing.
- Offer the manual write; a hand-edit of `med-status.json` is the owner's call, not an autonomous one.

## 2d. A dose already logged that you did not write — prove provenance, don't claim it (verified 2026-11-15)

He writes *"Aku dah makan cc jam 3.50pm"* at 16:01; `med_confirm.py --check C` already returns
`calcium` + `calcitriol` taken 15:50, and `--dry-run --compound cc --at 15:50` answers
`{"ok": true, "idempotent": true}` with no "Would mark" line. The writer was the `med-auto-confirm`
gateway hook (fires on `agent:start`), not this session.

- Prove it: `~/.hermes/logs/med-auto-confirm-audit.log` →
  `[2026-11-15 16:01:13] CONFIRM compound=cc slot=C time=15:50 msg='…'`. That line is the only record —
  `med-status.json` stores status + time only, never the source text.
- Cheapest first tell: `stat -c %y ~/.hermes/med-status.json`. A mtime seconds before your own `--status`
  call — i.e. at message arrival — means the hook wrote it, not an earlier session of yours. Verified
  2026-11-17 (07:27:09 message, 07:27:16 mtime).
- **Cheaper still: the dry-run transition string.** `[DRY-RUN] Would mark akurit_2 in slot A: taken -> taken
  at 06:20` means the value is already there — a genuine write prints `pending -> taken`. On the drug-level
  path there is no `idempotent: true` field (that is `--compound` only), so the before→after arrow is the only
  signal (2026-11-27, slot A hook pre-log at 06:20 for both drugs). Confirm via `--status`/audit log, then
  stop; never run the real write "to be sure".
- **In a message with several clock times, the hook stamps the FIRST one** (verified 2026-11-18).
  *"Aku dah berbuka pukul 3pm dengan: 1… 7. Dah makan cc jam 3.30pm"* → audit line
  `CONFIRM compound=cc slot=C time=15:00`; the berbuka time won, the CC time lost. So "the hook already
  wrote it" is **not** the same as "the hook wrote it correctly". Before reporting a hook-written med,
  check the stamped time against the time phrase in the **same clause** as the drug token — not against
  the earliest time in the message. On a mismatch, quote both and correct (see
  `personal-state-write-integrity` §3 for the `--update` path and the reset caveat).
  Corollary for buka messages: a berbuka timestamp is food evidence, never a dose time.
- In a **multi-drug slot the hook writes one `CONFIRM` line per drug**, not one per slot:
  `[2026-11-17 07:27:15] CONFIRM slot=A drug=pyridoxine time=07:15` then
  `[2026-11-17 07:27:16] CONFIRM slot=A drug=akurit_2 time=07:15`. Quote both lines, or the read-back looks
  like a partial write.
- Say in the reply that the hook wrote it and how you verified. `idempotent: true` means the dry-run
  correctly refused a duplicate write; do **not** run the real write "just to be sure".
- If neither the audit log nor a hook line exists, treat the entry as unexplained state: report it, do
  not adopt it as your own confirmation.
- The hook **can HOLD instead of writing**, and a HOLD is not a confirm. Verified 2026-11-17: the 11:15
  message (*"Dah makan letram dan dexa 11am"*) logged
  `[2026-11-17 11:15:23] HOLD safety-gate hold_id=… findings=[CROSS_SLOT_COMBINATION, SCHEDULE_TIME_WINDOW
  (B 07:30–08:30, observed 11:00), TAPER_INACTIVE_SLOT (expected ['B'], observed 'C'), SCHEDULE_TIME_WINDOW
  (C 11:30–12:30, observed 11:00)]` and state stayed `pending` — the session then had to log drug-level
  itself (`B levetiracetam_b`, then `B dexamethasone_1`, both `--at 11:00 --source-text`). So grep the audit
  log for `CONFIRM` **and** `HOLD` before deciding the hook handled it: `CONFIRM` = written, `HOLD` = nothing
  written and the findings name which slot/time the gate disputed (they are hints, not the clinical truth —
  the taper file still decides which slot owns the dose).
- **Read the findings list, not just the word HOLD** (2026-11-22). A HOLD whose findings are *only*
  `SCHEDULE_TIME_WINDOW` is a **late-but-legit dose**, not a wrong drug: *"Dah makan letram dan dexa pagi jam
  9.55am"* at 10:02 → HOLD `SCHEDULE_TIME_WINDOW (B 07:30–08:30, observed 09:55)` ×2, state stayed `pending`,
  while `med_resolve.py letram --time 09:55` → `levetiracetam_b`/B and `med_resolve.py dexa --time 09:55` →
  `dexamethasone_1`/B/`4mg`/`"dosage_source": "dexa_taper.json"` both agreed with what he said. Recovery was
  just two drug-level writes at his own time — no slot re-derivation, no hunting for a "real" slot. When the
  findings also carry `TAPER_INACTIVE_SLOT` / `CROSS_SLOT_COMBINATION` (11-17 case), that IS a slot dispute
  and the taper file decides before you write. `dosage_source: dexa_taper.json` in the resolver output means
  the band landed on a live slot; `"dosage": "0mg"` or no dose means it did not.
- `med_confirm.py` has no `--help` (prints `Unknown option: --help`). Grep its `sys.argv` block for the real
  flags: `--compound`, `--at`, `--source-text`, `--dry-run`, `--status`, `--check`, `--update`.
- **`CHAIN-WARN … contradicts chain` in the audit log is expected on an OD phase when CC rides the buka
  meal** (verified 2026-11-26). *"Dah makan cc 4.27pm"* → audit carried
  `[2026-11-26 16:30:22] CHAIN-WARN slot=C time=16:27 C time 16:27 contradicts chain (expected 12:00)`
  immediately followed by `CONFIRM compound=cc slot=C time=16:27`. The `expected 12:00` is the static TDS
  lunch slot; on OD, C is CC-only and its real anchor is berbuka (`if_berbuka`), so 16:27 is correct. Report
  it as "jadual static TDS vs fasa OD", never as an outlier dose, and never re-time it to 12:00.

### 2d-b. The hook can confirm a PLAN as a dose — audit before you trust any hook row (2026-11-22)

Worse than a wrong time: *"Letram jap lagi aku update balik"* was written as
`CONFIRM slot=E drug=levetiracetam_e time=20:08` because the hook is **message-scoped** — it took the drug
from one clause, the only clock time (`8.08pm`, the protein drink) from another, and its completion word
from a third (`belanja family aku **makan**`). `jap lagi` was not in `QUESTION_RE` (which knew `japgi`, not
`jap lagi`), and `belum`/bare `nanti` were absent too.

- **Reader rule:** never infer "he took it" from a hook `CONFIRM` line alone. Check the drug token and the
  time are in the **same clause**, and that the clause is past-tense. If the sentence postpones the dose
  (`jap lagi`, `nanti`, `belum`, `nak ambil`), the row is a phantom regardless of how clean it looks.
- **Correction path:** `--update` is wrong for this class (it rewrites the time and *keeps* the fake dose).
  Use `--reset <SLOT> <drug_id>` → `--check` shows `pending` → `chain_calc.py --update <SLOT>` → `--next`
  shows `should_fire: true`. Check `med-supply.json` first: with a tracked count, reset-then-reconfirm
  double-decrements; with `null`/untracked it is a no-op.
- **Report it, don't smooth it:** quote the audit line, the root cause, the reset output, and the reminder
  consequence (the reminder WILL fire because the dose is genuinely pending).
- **A fix on disk is not a live fix.** `gateway/hooks.py` loads handlers once at startup
  (`discover_and_load`), so a patched `handler.py` is inert until the gateway restarts. Say so; do not
  restart the gateway from inside the gateway.
- Same class, other shapes to watch for: a food clause supplying the completion word, a `cc` mention that
  is chatter (`nanti aku update cc`), a quoted reminder line being read as a confirm.

Guard now in code (two-tier, clause-scoped, with the behaviour matrix, test results and the
pre-existing-test-failure proof): `references/hook-future-intent-phantom-20261122.md`.

## 3. IF / fasting duration — anchor on evidence, don't assume

- Anchor = last **confirmed** intake in `diet-log.json` (`last_intake_time` / last `meal_items` timestamp). Not wake time, not "usual dinner time".
- Check for a superseding statement before answering: a later "taknak makan dah / too late" message beats a stale `"window masih terbuka"` log field (2026-11-07 case: 16:21 anchor held because the user refused food at 22:00).
- Compute elapsed with a tool against a stated clock time; label the anchor explicitly (`sejak 7 Nov ~16:21 → 19j 15m`), not a bare number.
- If today has no log entry, say "tiada entri hari ini" — never invent an unlogged meal or assume both windows happened.
- When intake that day was far below target, report under-eating separately from fast length. Long fast on a 375 kcal base is under-eating, not IF progress.
- **On a Dexa day, a huge deficit is not the headline — the protein floor is** (2026-11-18). 469 kcal with
  protein 36.8 g against a 59 kg floor of 70.8–94.4 g (1.2–1.6 g/kg) was reported as *"defisit 1188 kcal,
  tapi protein jauh bawah floor dan hari ini hari Dexa 5 mg → risiko catabolism otot"*, with the deficit
  demoted to context and the next action set to +35–55 g protein. Same rule as `diet-tracker`'s "goal is
  maximum deficit, not hitting 1400 kcal": the number that changes behaviour is the protein gap, not the
  burn. Compute the gap with code and state both bounds.

  **But do not let Dexa *frame* a diet answer (owner correction, 2026-11-24).** He pushed back hard:
  *"Takyah kesah pasal dexa sangat la … aku cakap pasal diet la … Dexa tu bawa side effect je, bukan perkara
  utama dalam diet"*. The protein-floor rule above is a risk flag *inside* a diet answer, not a lens over
  every meal. Keep food answers on calories, macros, protein, deficit and sodium; surface Dexa at most once,
  and only when it changes a concrete action (protein gap, salt load, water-weight noise). Never open with it,
  never repeat it across turns, and if he asks about food, answer about food.
- **Berbuka-time resolution lives in `prayer-times-and-fasting-windows`** — JAKIM zone times, Ramadan-vs-IF disambiguation, and the 17/18/19 h offset table. Do not re-derive prayer times here; do keep the anchor rule (this section) authoritative for what counts as evidence.

## 3b. "Is this day's entry complete?" is a claim, not a vibe (2026-11-13)

Before telling the owner a day's log is incomplete/unreliable (or reusing its
deficit as a baseline), run the transcript check first:

1. Pull that day's **user** messages from `~/.hermes/state.db` by timestamp window
   (a day can span sessions) and read them in order; sweep
   `profiles/*/state.db` too before saying "no message exists".
2. Split the verdict per side — **intake / activity / meds**. A day can have an
   incomplete intake side and a rock-solid activity side (device kcal + avg HR);
   calling the whole day garbage throws away the half you can still use.
3. Separate NEVER-REPORTED (no message) from DROPPED (message exists, row missing).
   The first is a data-entry gap, the second is a write defect — different fixes.
4. Persist the finding on the entry (`data_quality`, `unlogged_meal`,
   `deficit_status: OVERSTATED`) so the number cannot be re-copied later.

Verified case: 9 Nov had 1 logged meal / 164 kcal; the missing ~21:30 meal was
only provable from the NEXT day's message (*"Semalam last aku makan jam
~9.30pm"*). Labelling the day "sampah" without that pull earned a justified
*"Apa proof kau?"*. Full SQL, message ids, label table:
`generated-report-integrity` → `references/day-completeness-forensics-20261113.md`.

## 2e. `med-schedule.json` `extras[]` (PRN) have no slot — never route them through `med_confirm.py`

Verified 2026-11-17, magnesium lysinate glycinate taken with the night letram:

```
med_resolve.py magnesium --time 20:15
→ {"ok": true, "drug_id": "magnesium_lysinate", "slot": "", "dosage": "1 tablet"}
med_confirm.py E magnesium_lysinate --at 20:15 --source-text "…" --dry-run
→ ERROR: 'magnesium_lysinate' not found in slot E.  Valid drug IDs for slot E: levetiracetam_e
```

- **`slot: ""` in the resolver output is the tell.** The drug lives in `med-schedule.json` → `extras[]`
  with `"type": "PRN"` (pantoprazole 40 mg, magnesium_lysinate 1 tablet). No slot, no reminder, no
  chain effect — so a missing entry in `chain_calc.py --display` is correct behaviour, not a gap.
- The schedule's own note is the destination authority: *"Log ke diet-log.json -> supplements[]"*.
- Write a 0 kcal row `{drug_id, name, dose, time, note}` under that day's `supplements[]`, then read back
  and prove **intake did not move** (17 Nov: `totals.kcal` stayed 745.2 and `deficit_uniform` stayed 1130.8).
- Do **not** force it into the nearest slot, do not invent a slot for it, and do not report it as a missed
  dose. Same class as the §4 supplement-row rule: the row exists to show the supplement happened, never to
  change the day's intake.

## 2c. Levetiracetam E is schedule-fixed, so a late B shrinks the gap

`med-schedule.json` slot B note: "E kekal target malam 20:00; bukan B+12j calculation." The chain display therefore emits `E ~20:00` no matter what B was — `chain_calc.py --display` is reporting the schedule, not a computed 12h interval.

Consequence to state, not smooth over: B taken late (e.g. 10:58 vs the 07:30–08:30 window) leaves only 9j 02m to a 20:00 E. Report the arithmetic and let the owner decide whether to shift E; do not silently present `E ~20:00` as if the spacing were fine, and do not move E on your own.

C and D, by contrast, **are** chain-derived — the engine re-anchors them to the actual B time with the fixed 4h gaps. Verified 2026-11-11: B logged 09:30 (window 07:30–08:30), `chain_calc.py --next` returned `next_slot: C, next_ready_time: 13:30` and the chain string `C ~13:30` while E stayed `~20:00`. State the shift explicitly (it explains why no C reminder lands at 12:00) and give the B→E gap from code (09:30 → 20:00 = 10j 30m) rather than mentally.

**OD-phase exception: `C` ready time is berbuka-derived, so it can print EARLIER than `B` (verified 2026-11-26).**

`chain_calc.py --display` returned
`A ✅ 09:20 → B ~10:20 → C ~10:00 → F — → D — → E ~20:00` — C before B looks like an engine bug or a stale
value. It is neither. On an OD phase `calculate_ready_time('C')` short-circuits: when
`dexa_taper_lookup.get_dexa_dose('C')` is 0 it returns `if_berbuka.berbuka_target_hhmm()` — the berbuka
**heads-up** time (target − 2h lead), not a dose gap.

Diagnostic before calling it wrong:

```
python3 -c "from dexa_taper_lookup import get_dexa_dose; [print(s, get_dexa_dose(s)) for s in 'A B C D F'.split()]"
→ A None · B 4 · C 0 · D 0 · F 0        # OD phase: C is CC-only, D/F inactive
python3 if_berbuka.py --json            # target 12:00 (17h from 19:00 anchor), heads_up 10:00, lead_h 2.0
```

Report it as two facts, not one chain: C is the **CC-plus-berbuka alert** at the heads-up time, and B/Dexa is
still the next *dose*. Never "fix" the display, never re-sort it chronologically, and never tell him C is
due before B. Full outputs: `references/chain-c-time-od-phase-20261126.md`.

**Second instance, early-morning anchor (2026-11-28).** `A ✅ 08:03 → B ~09:03 → C ~08:20 → F — → D — →
E ~20:00`. `if_berbuka.py --json` explained it: basis `2026-11-27 17:20` → 17 h target `10:20`, `lead_h 2.0`
→ `heads_up 08:20`, so `C ~08:20` was already "ready" at 08:07 with the dose B still an hour away. Note the
trap this creates in a *reply*: the display will happily show C first in time order while nothing is due —
lead with the next **dose** (B), mention C only as the berbuka/CC alert. Raw outputs:
`references/chain-c-berbuka-heads-up-20261128.md`.

## 4. `diet-log.json` has no append CLI — write it by hand, then prove it parses (2026-11-14)

`python3 scripts/diet_report.py --help` exposes only `--date / --path / --med-status / --mode {eod,compact}
/ --json`. There is no `log`/`add` subcommand, so meal entries are an edit of `~/.hermes/diet-log.json`.
That makes it a state write, and it gets the same discipline as a med write:

1. Back up to `/tmp/diet-log.backup-<YYYYMMDD-HHMM>.json` first.
2. `assert 'YYYY-MM-DD' not in d['logs']` before writing — a re-run must never silently overwrite a
   logged meal.
3. Mirror the previous day's key set. The top-level shape drifts (newer days add `timing_resolution`,
   `coconut_water_note`, `fasting_next_window_start`); missing optional keys are fine, invented ones are not.
4. One `meal_items` row per food: `{window, item, grams, kcal, protein_g, carbs_g, fat_g, basis}`.
   `basis` carries the estimate label, the anchor used, and any unresolved product question — that is
   what keeps a future session from "upgrading" an estimate to a fact. Supplements are 0 kcal rows whose
   `basis` names the med, so a still-gated dose stays visible in the day instead of vanishing.
5. Totals summed with a tool, 1 dp; `estimated_*` mirrors `totals`.

5b. **Device-side numbers written mid-day are PRELIMINARY.** When the entry is built before the 22:30 MYT
   finalize sync, write `burn.preliminary: true` and `deficit_uniform.preliminary: true`, each carrying the
   `auto_synced_at` of the pull actually used (2026-11-17: device active 26.4 kcal @ 15:04 → TDEE 1657.2,
   deficit 1226). Never present a mid-day device figure as the day's final burn, and never rebuild an older
   day's deficit from a `preliminary: true` block without re-reading `data/YYYY-MM-DD.json`.

5b-i. **`--sync-diet-log` refuses to create a day — run it, then write `burn` yourself (verified 2026-11-26).**
   `sync_huawei.py --sync-diet-log` printed *"diet-log sync skipped — nothing to update; no diet-log entry for
   2026-11-26 (owner has not logged today yet)"* while still writing `data/2026-11-26.json`. So the first meal
   of a day leaves no burn block unless you add one: read `metrics.active_kcal.value` + `steps` from that
   file, compute `TDEE = 1441 + max(216.15, active)` yourself, and stamp `source` + `auto_synced_at` from the
   file's `fetched_at`. A missing `burn` block after a successful sync is expected, not a broken sync.

5c. **Keep a `macro_kcal_check` block** when item kcal came from house anchors rather than macros. The two
   bases disagree by a few percent (2026-11-17: 431.2 anchor kcal vs 457.6 from 4P+4C+9F) — record both and
   the delta instead of rescaling macros to close the gap.

5c-i. **Reconcile per ITEM before publishing a day total (2026-11-23).** A broken row hides inside a small
   day-level delta. The chicken row read `229 kcal · P 35.9 · C 4.0 · F 12.0` — 4P+4C+9F = 268 kcal, 39 kcal
   off — because kcal came from the breast+kuah density while `fat_g` was filled from another table. Fix the
   row in place (fat 12.0 → 8.0), keep the superseded value in `basis`, and say it in the reply ("fat aku
   betulkan, silap aku"). Any item whose macro-implied kcal is >15 kcal from its stated kcal is a defect, not
   rounding. Reporting contract for "each and total": `nutrition-evidence-lookup` §17.
5d. **An unidentifiable product named only as drops/splash is a labelled 0 kcal row, not a refusal and
   not a guess.** Verified 2026-11-18: *"Secawan besar air masak dititis 5 titis isepress"* — `isepress`
   had zero hits in `diet-log.json`, `supplements[]` and the session DB. Correct handling: 250 g water 0
   kcal, the 5 drops carried at 0 kcal with `basis` saying *"produk tiada rekod — dianggap negligible,
   BELUM DISAHKAN"*, a `supplements[]` row for it, and the open question listed in `pending`. Do not price
   an unknown additive from "drops are usually negligible" silently, and do not drop the line either — the
   owner sees whether you kept his item.

   **This product is now identified: ISEPRESS.** Owner-confirmed 2026-11-24 — *"iSEPRESSS tu titisan air"* —
   after he had already explained it on 2026-11-19. It is a drop essence (air zamzam, Hunza crystal salt,
   pine-cypress extract, dates, saffron, gum arabic), no public nutrition panel, **<2 kcal at 7 drops → carry
   the row at 0 kcal**. Never ask what it is again, never price it as oil/sauce, and never let the "unidentified
   drops" branch of this rule fire on it a third time.

6. Never invent per-item clock times, and **never derive the day anchor from a message timestamp** unless he
   stated the time himself. If you must write before he answers, the value starts with `PROVISIONAL` plus
   `anchor_provenance` — see §4c, which supersedes the older "write the report time" shortcut.
7. Read back with `json.load` (print totals + item count) **and** run
   `diet_report.py --date <day> --mode compact`. If the reporter prints the intake line, the entry parses;
   a successful hand-edit alone is not proof the reporter can consume it.
8. The reporter's entry count is **not** the row count — it tracks `len(meals)`, the human line list.
   Observed 2026-11-22 (two data points, correlation not a code read): 21 Nov had `meals` = 1 / `meal_items`
   = 5 and the compact report printed `1 entri`; after a two-line Window 2 back-fill, `meals` = 3 /
   `meal_items` = 8 and it printed `3 entri`, same totals both runs. So keep one `meals[]` line per food group
   **alongside** the item rows (his human list has to match the rows), use `len(meal_items)` as the count
   authority, and the reporter only as a parse check — never "fix" the log to match the printed number, and do
   not tell him a write failed because the counts differ.

Entry skeleton, verified 10-row example, raw reporter output:
`references/diet-log-entry-write-20261114.md`.

## 4e. Back-filling a later window into an existing day (verified 2026-11-22)

Rule 2 above (`assert 'YYYY-MM-DD' not in d['logs']`) is for **new-day** writes. A retrospective report
(*"Semalam: window 2 jam ~9.30pm aku last makan …"*) arrives while that day's entry already exists and may even
carry `status: … Window 2 belum` — the date assert would refuse a legitimate back-fill. Do this instead:

1. Backup, then assert the **window**: `assert 'Window 2' not in ' '.join(e['meals'])`.
2. Append one `meals[]` human line per food group **and** one `meal_items` row per food (with `time`,
   `basis`, `uncertainty`). Never rewrite the existing window's rows — snapshot them and print them in the
   read-back to prove they did not move (21 Nov: the 5 Window 1 rows were byte-identical after the write).
3. Recompute with code, 1 dp: `totals`, `estimated_*`, `macro_kcal_check`, `deficit_uniform`,
   `protein_floor_check`. Deficits come off the **existing** `burn.tdee_kcal` — do not re-sync the watch for a
   back-fill, and do not touch `burn`.
4. `burn` counts as final when `burn.auto_synced_at` is past the 22:30 MYT finalize; then rebuild
   `deficit_uniform` with **no** `preliminary` flag (21 Nov: synced `22:30:41`, rebuilt clean). If the block is
   `preliminary: true`, re-read `data/YYYY-MM-DD.json` before rebuilding instead.
5. `last_intake_time` from his words only (§4c) — *"aku last makan ~9.30pm"* qualifies, a message timestamp
   never does. Also update `eating_window_today` (tool-computed span), `fasting_next_window_start`, `status`,
   `data_quality`; every unresolved portion question goes in `pending` **and** on the row's `uncertainty`, so
   it survives the session instead of living only in chat.
6. Prove: `json.load` → `len(meal_items)`, `totals`, `deficit`, unchanged old rows; then
   `diet_report.py --date <day> --mode compact` parses. Report the deficit **change**, not just the new row
   (*"turun dari 1215.2 ke 736.5 sebab window 2 masuk"*) — he asked for stats, so the delta is the deliverable.

Case detail, raw before/after numbers and the pricing of the new items:
`references/window2-backfill-20261122.md`.

## 4f. Uncountable day + late-arriving photo: log a band, reprice in place (2026-11-22)

Same day, different defect class. He was out with friends: *"harini aku uncountable, susah nak set dan buat
kira kira as more 'tepat' than before"*, three windows planned, and *"gambar aku attach ni"* for the chicken.

1. **He says he attached a photo but no image reached you → check the disk, then say so.**
   `find ~/.hermes -newermt '<today> 00:00' -type f \( -iname '*.jpg' -o -iname '*.png' \)` returned
   nothing; no `[The user sent an image~ …]` block was in the message either. Correct move: state plainly
   that the image did not arrive, price the item as a **wide labelled range**, put the photo in `pending`,
   and ask for it once. Do **not** convert his adjectives ("saiz sangat besar") into a confident portion and
   present the row as resolved.
2. **When the image does arrive, reprice the existing row — never append a second one.** Vision answered the
   question the adjectives could not: *one whole leg quarter (drumstick + thigh), skin-on, ~15–18 cm on a
   20–23 cm plate, shallow kuah pool, no rice* → kills the "half chicken" and "boneless breast" scenarios.
   Rewrite `grams`, `kcal`, macros, `basis` (cite the image ref) and `uncertainty`; keep the superseded value
   named in prose (*"turun dari anggaran awal 506 kcal sebab gambar sahkan paha bertulang"*), recompute
   totals/deficit, re-run the compact report. A second row double-counts; deleting the first erases why the
   number moved.
3. **Report a band, not a false point.** With three uncountable items the honest answer is a range: state
   both ends (*intake 740–1250 kcal → deficit ~400–920*) and say the point figure is the midpoint of
   labelled estimates. Keep `status: OPEN - 2/3 window logged`, `pending` for the unlogged window, and
   `deficit_uniform.preliminary: true` until the day closes.
4. **Missing clock ≠ invented clock.** A window reported with no time gets
   `time: "PENDING (jam tidak dinyatakan)"` and `last_intake_time` stays PENDING (§4c) — tomorrow's berbuka
   arithmetic then has to say the anchor is unavailable instead of numbering it.
5. **On a Dexa day, pair the band with `sodium_note` + `potassium_note`**, not with "eat less": kuah percik
   + fish sambal pushed sodium up unquantified while potassium sat ~1.1–1.4 g, so the next-window advice was
   a potassium source (tomato/banana/potato). The day's protein verdict (111.6 g vs 94.4 g floor) stayed the
   headline, per §3.

Raw rows, the two pricing passes and the vision read: `references/uncountable-day-photo-reprice-20261122.md`.

## 4g. A label he already sent is in the log — grep before asking (user correction 2026-11-23)

He named an item (`air protein`, which the log stores as `HK SPI v2 soy protein isolate`) and the reflex was
to ask for brand + nutrition panel. He had already photographed that panel days earlier:
**"aku dah pernah hantar gambar protein tu dkt kau kan bodoh."**

Before asking for any product's label, serving size, scoop weight or macro panel:

1. `grep -in '<product token>' ~/.hermes/diet-log.json` — `meal_items[].basis` strings carry the panel
   **and its provenance date** (`LABEL PANEL (foto 21 Nov): per 40 g = 148 kcal / P34.64`, i.e. 370 kcal /
   86.6 P per 100 g), and repeated scoop rows carry the scoop→gram scale (`7 sudu rata ≈ 45 g` → 6.43 g/sudu).
2. Reuse that basis verbatim in the new row and quote the photo date in the reply, so he can see it was
   recalled from record, not re-asked.
3. Ask only for the genuinely new variable — here the count (`±8 sudu besar rata` → 51.4 g → 190 kcal /
   44.5 g P), never the panel again.

Same failure class as §4c: an unknown he already answered once must not be re-requested. A look-up miss is
cheap; making him send the same photo twice is the kind of correction that sticks.

## 4h. `profile` target fields: `deficit_target_kcal` is the target, `target_daily_intake_kcal` is legacy bait (owner correction 2026-11-24)

`diet-log.json → profile` carries numbers that look interchangeable and are not:

| Field | Meaning | Authority |
|---|---|---|
| `deficit_target_kcal` (+ `deficit_target_basis`) | target **deficit** per day | authoritative |
| `daily_deficit_target_kcal` | same target, second field — **edit both or neither** | authoritative |
| `target_daily_intake_kcal` | **LEGACY** intake field, set `null` on 2026-11-24 | ignore |
| `estimated_tdee_kcal` | stale plan number | ignore |
| `est_loss_per_week_kg` | must equal `deficit×7/7700`; mismatch = profile defect | consistency check only |

**Value history (owner decisions, do not re-derive):** 1,400 kcal/day from 14 & 24 Nov → **1,100 kcal/day from
28 Nov 2026**, with `est_loss_per_week_kg` moved 0.45 → **1.0** so the arithmetic agrees (1100×7/7700 = 1.0).
Before that fix the profile held two mutually exclusive numbers (1,400 = 1.27 kg/wk vs 0.45 = 495 kcal/day) and
two different agents quoted two different targets — the contradiction, not staleness, was the defect. If a
future report cites yet another target, re-read the file before grading it.

The basis string says it outright: *"Ini TARGET DEFISIT, bukan target intake 1400 kcal. Field lama
`target_daily_intake_kcal=1400` kekal sebagai jejak lama sahaja."* I read the legacy field anyway and spent a
whole answer handing him "baki kalori ke 1200" and *"profile kau tulis target intake 1400"* → *"Mana ada target
intake aku 1400 bodohhh … Patut la berat aku tak ubah."*

Rules:

1. Read `deficit_target_basis` **before** quoting any cap, budget or "baki". If it says deficit, never turn it
   into an intake ceiling — a 1400 deficit at TDEE 1657 implies intake 257 kcal, which is nonsense the owner
   will (rightly) call out.
2. When quoting a deficit, always name its two ingredients: `TDEE <x> (BMR 1441 + max(PAL 216, device active
   <y>)) − intake <z> = deficit`. A deficit is **model minus log**, never a measured burn.
3. Weight trend is the arbiter of whether that deficit is real, and only over ≥7 days / ≥5 weigh-ins
   (`wearable-data-integration` → `weight_trend.py`). Two or three readings are water noise.
4. If the owner's stated goal and the file disagree, the owner wins — but fix the file's basis text in the same
   turn and read it back, so the next session cannot re-inherit the wrong number.
5. **A duplicate target field is a write hazard, not a mirror.** 2026-11-28: `daily_deficit_target_kcal` and
   `deficit_target_kcal` both held 1,400. Changing one and reporting "profile reconciled" leaves the old value
   live for whatever code reads the other key. Write every target field in one atomic edit, then print each
   field back plus the derived kg/wk.
6. **Never clamp or floor the reported deficit.** A proposal to report `min(deficit, 750)` and floor intake at
   BMR was rejected by the owner as falsifying his record — correctly. Guardrails are **advisory text only**
   (a `⚠️` line when protein is under the floor), the number stays `TDEE − intake`. When you want to soften a
   number in a report, you are in the wrong branch; add a warning line instead.
7. **Every weight print carries its measurement date.** `latest_weight_kg 59.0` came from a `2026-11-15`
   type-8 sample; prose called it "berat terkini" 13 days later. Render `59.0 kg (timbang 2026-11-15)`, and when
   the date is absent say `tarikh tiada` rather than printing a bare number.
8. **Both protein floors or the verdict is wrong.** Report the 1.2 g/kg floor *and* the 1.6 g/kg optimum; a
   value below the floor is `BELUM capai (gap X g)` — never "mencapai lantai". 2026-11-28: 67.3 g against a
   70.8 g floor was reported as reached in the same breath.

## 4i. "X dalam Y" names the component he ate — never price the dish (user correction 2026-11-26)

He wrote *"ayam dalam bubur marrybrown, sikit je ayamnya, sekadar rasa²"*. I logged a whole bowl of bubur plus
the chicken — 257 kcal / P 16.9 — and got *"Wtf, kan aku cakap aku makan ayam dia je, bukan bubur dia, aku tak
makan bubur tu, apatah lagi satu mangkuk, bodoh"*.

- **`X dalam Y` = the component X.** Y is what the dish came in, not what he swallowed. `sikit / sisa / sekadar
  rasa` doubles down: small quantity of X, no Y at all.
- **A food name in the sentence is not proof it was eaten.** The verb and its object decide: `makan ayam dia
  je` = chicken only. Do not expand a mention into a portion.
- **Cost of guessing high:** 199 kcal and ~6 g protein invented in one row, a wrong protein-floor verdict, and
  a defect he has to catch. Guessing low then asking is free; guessing high is a fabrication class.
- **Correct row:** component only, `basis` naming the exclusion verbatim (*"ayam sahaja, bubur TIDAK
  dimakan"*), `uncertainty` built from his size words (`kecil`, `sisa sikit` → grams range, not a point).
- If the dish itself is genuinely in question (did he eat the porridge too?), ask one line — never default to
  the full dish because it is the safer-looking number.

## 4c. `last_intake_time` is only ever the owner's own words (user correction 2026-11-15)

**Failure:** on 14 Nov the day's closing message (*"that's all for today"*) arrived at 20:07 and I wrote
`last_intake_time = "~20:07 (masa mesej; boss: ...)"`. He had never said when he stopped eating. Next
afternoon he corrected it: *"Semalam waktu last makan kau salah log … Semalam waktu last aku makan adalah
~7.50pm … That's not good. Should be kau tanyakan dulu dan confirmkan."* Every fasting window built on
20:07 was wrong, and the SSOT carried an invented anchor for a day.

Rules:

1. The anchor may only come from a sentence where **he states the meal time**. If the last message of the
day is just "that's all for today" / "dah habis", the anchor is **UNKNOWN** — ask one line that same day
("last makan pukul berapa?"), even at 23:00. Asking late is recoverable; inventing is not.
2. Do not launder the inference in prose. Writing `(masa mesej)` inside the string does not make it
   evidence — it still reads back as a time and gets cited as one next session.
3. If you must close the day before he answers: value starts with `PROVISIONAL`, entry gains
   `anchor_provenance: "inferred_from_message_time"`, and the next turn asks for confirmation. A
   `PROVISIONAL` string that survives into the next day is a defect, not a record.
4. Correcting a past day — backup first (`/tmp/diet-log.backup-<YYYYMMDD-HHMM>.json`), overwrite the field
   with his words, and keep the old value in a `correction_<YYYYMMDD>` object:

```json
"correction_20261115": {
  "field": "last_intake_time",
  "from": "~20:07 (masa mesej; boss: ...)",
  "to": "~19:50",
  "source": "user verbatim 15 Nov 13:25: 'semalam waktu last aku makan adalah ~7.50pm'",
  "defect": "agent recorded the message timestamp as intake time without asking/confirming"
}
```

   Never delete the wrong value — the correction record is what stops a future session re-inferring it.
5. Prove the correction: read back `json.load` → field + item count + `totals` **unchanged**, then
   `diet_report.py --date <day> --mode compact`. An anchor fix rewrites the anchor, not the meal; if
   totals move, you edited the wrong thing.
6. Then recompute the 17/18/19 h windows off the corrected anchor and say the times changed *because the
   anchor changed* — don't silently re-answer with new numbers.

## 4j. A conditional meal question is not a confirmation (2026-11-28)

He wrote: *"Kalau aku order telur rebus 4 biji okay ke? Tak makan yang lain, hanya air kelapa tadi, then now
(12.15pm) telur rebus 4 biji plus ais kosong. Then maybe around 2pm aku makan sebiji pisang. Hows the math?"*
That is a **hypothetical pricing request with a drift into future tense** (`then now … then maybe`), not a report
of food eaten. The day's log stayed at the verified coconut water, the follow-up question went unanswered, and
that was the correct state.

- An external model later rebuilt the meal as fact by quoting that sentence and presenting it as confirmation.
  Quoted chat does not close an owner gate, and neither does a relayed block written *for him to paste*.
- If a day's report and the log disagree on intake, the log wins until he says otherwise **in his own words**.
  Show both totals (verified vs if-confirmed) and ask one line; do not complete the log to make the pasted plan
  add up.
- When he does confirm, write it as a revision, not an overwrite: append the rows, bump `revision`, recompute
  `totals` / `estimated_*` / `macro_kcal_check` / `deficit_uniform` / `protein_floor_check` with code, and stamp
  per-row `confirmed_by: "owner <date> <time> MYT"` plus the quoted confirmation. That field is what stops a
  future session from re-litigating whether the meal was assumed.
- Expect small rounding deltas between your computed total and his stated one (28 Nov: 28.55 g protein computed,
  28.4 g quoted). Report the computed figure and name the delta; do not nudge a row to match his arithmetic.

## 4d. Holding Slot C (CC) reminders while the fast is still open (2026-11-15)

**Superseded for the normal OD-phase case (2026-11-20).** Once the midday Dexa is tapered off, the owner-locked
resolution is not suppression — it is converting the Slot C reminder into the IF berbuka alert
(17 h floor from the food anchor, header `‼️ Waktu Berbuka IF & CC ‼️`). Full spec and the three files that
must agree: `prayer-times-and-fasting-windows` §3d. Use `slot_overrides` / `suppress_until` only for an
*ad-hoc* hold in a TDS/BD phase, and never with a clock hour you invented — proposing "suppress until 19:00"
drew *"bila masa aku berbuka jam 19:00?"*.

CC rides a meal. When he says the fast is not broken yet (*"ni aku belum berbuka lagi"*) but the chain has
C ready, the reminder is noise at best and an intake prompt with no food at worst.

Mechanism that actually works: `chain-state.json` → `slot_overrides[today][SLOT] =
{"suppress_until": "HH:MM", "reason": "..."}`. `chain_calc.py` consults it inside the `should_fire` loop
(line ~714), so delivery stops until that clock time. `--next` still reports the slot as `next_slot` —
that is metadata, not a fire signal; do not read it as "will deliver".

Traps found the same day:

- `chain-state.json` carries a `suppressed_slots` key that **no code reads**
  (`grep -rn suppressed_slots ~/.hermes/scripts` → 0 hits). Setting it suppresses nothing — use
  `slot_overrides`.
- Cooldown can mask a missing override for up to 60 min (`last_reminder_times`), so "nothing fired" is not
  proof. Prove the override by comparing `calculate_chain()` with and without it.
- A C reminder generated within the last hour still sits in `reminder_counts`; say it went out rather than
  implying the slot was silent.
- Set `suppress_until` inside his own 17–19 h band, and log CC only after he confirms berbuka
  (`--compound cc`). Do not pre-log CC because the clock says it is due.

## 4b. Reminder text: `chain_llm.py <SLOT>` is the delivery path — not `--template` / `--summary` (verified 2026-11-15)

Four renderers answer four different questions. Conflating them produced a false alarm: I told the owner the
engine was "inconsistent" and that a Slot C reminder might instruct a phantom Dexa #2 on an OD phase. The
delivery path was clean; only legacy display tools were stale.

| Command | Question it answers | Authority |
|---|---|---|
| `chain_calc.py --next` | should a reminder fire, for which slot, at what time | authoritative |
| `chain_llm.py <SLOT>` | the exact text `chain_monitor.sh` delivers | authoritative |
| `chain_calc.py --template <SLOT>` | legacy static template | STALE — lists the slot's full drug set, ignores the taper |
| `chain_calc.py --summary` | human briefing | STALE labels (see rule 3) |

`chain_monitor.sh` flow: `--next` → housekeeping (day-boundary reset + clear resolved slots) → if
`should_fire` → `SLOT` → `chain_llm.py "$SLOT"` → increment count → echo text. Empty stdout = silent delivery.

Verified 2026-11-15, phase OD 5 mg, `get_required_drug_ids('C', schedule)` → `['calcium','calcitriol']`:

- `chain_calc.py --template C` → *"☀️ Lunch time! Dexa #2 + Calcium + Calcitriol…"* ← stale; would imply a second 5 mg
- `chain_llm.py C` → *"Calcium Carbonate 500mg dan Calcitriol 1 tablet belum due lagi — boleh ambil lepas 13:35"* ← correct
- `chain_calc.py --summary` → *"C — Deactivated (OD phase)"* (raw `freq` check at line ~1159) while `--next` still returned `next_slot: C`

Rules:
1. Before quoting, warning about, or escalating **any** reminder risk, run `chain_llm.py <SLOT>` — that is the only text the owner will see. Escalating `--template` output as a clinical risk is an overclaim.
2. `get_required_drug_ids(slot, schedule)` is the date-aware authority for what a slot holds today. Check it before asserting a slot is empty or deactivated — OD/STOP phases deactivate **dexa only**, CC still rides C.
3. `--summary` hardcodes stale drug names: it printed **"Akurit-4"** for slot A while `med-schedule.json` and `med_resolve.py` both return **Akurit-2**. Never relay `--summary` drug names to the owner; quote `med_resolve.py`.
4. Arg parsing is hand-rolled: `--template --slot C` → `Invalid slot: --SLOT` (slot is positional: `--template C`); `--help` → `Unknown arg: --help`. Read `main()` instead of guessing flags.
5. A C-slot reminder whose slot is active only for CC must be described as a CC reminder — never as a missing dexa dose.

Raw outputs, the `chain_monitor.sh` excerpt, and the exact grep lines: `references/chain-output-paths-20261115.md`.

## Read-back checklist (before replying)

0. **Read the JSON at the right depth.** `med-status.json` is `data['meds'][SLOT]['YYYY-MM-DD']` (slot before date). Asking for `data['YYYY-MM-DD']` returns `{}` — which looks identical to "no entry logged" and invites a duplicate write. Never conclude a slot is unlogged from a top-level date lookup; use `med_confirm.py --status` / `--check <slot>`, or descend `['meds'][slot][date]`. (Recurred 2026-11-12 after being noted once — treat the empty dict as a wrong-path tell, not as missing state.)
 **And never `json.dumps` the whole file** (cost on 2026-11-28: `med-status.json` is ~146 KB, the dump came
 back truncated at 96k chars and proved nothing). Index straight to `d['meds'][SLOT]['YYYY-MM-DD']` per slot,
 or use `med_confirm.py --check <slot>` — the file is a history, not a status document.
1. `med_confirm.py --check <slot>` — per-drug times, `overall`. Parse the JSON `status`/`time`; the process
   exit code is **not** the verdict — a `--check` reporting `status: taken` came back with exit 1 on a
   `partial` slot (2026-11-27, slot B).
2. `med_confirm.py --status` — all slots, catches collateral writes.
3. `chain_calc.py --display` — what the reminder engine now believes.

4. **A chain you did not compute is a fabricated chain (self-caught 2026-11-24).** After logging A 07:35 the
   reply quoted *"B ~08:35 → C ~12:40 → D ~16:40 → E 20:00"* — every one of those times came from schedule
   prose (`min 1-2j gap dari A`, `4j gap`) and memory, not from `chain_calc.py`. Same for `C ~12:40` after the
   08:40 B write. If you quote a chain, run `chain_calc.py --display` (or `--next` for the next slot's
   `next_ready_time`) first; if you cannot, label the times as an estimate from the gap rules and say so.
   The chain engine re-anchors C/D off the actual B time — your arithmetic is not its answer.
5. `med-schedule.json` top-level keys are `version, last_updated, note, meds, extras, rules, diet_notes` —
   slots live under **`meds`**, not `slots`. A `s.get('slots', s)` probe silently returns junk (`meds: [null…]`)
   and looks like a corrupt file. Read `d['meds']` before concluding anything about the schedule.
6. **If the hook pre-logged one message this session, grep the audit log for the next one too.** After slot A
   was hook-confirmed at 06:23 (2026-11-27), the 09:31 letram message was self-logged and the audit log was
   never grepped for it — so HOLD-vs-no-line stayed unknown. Run
   `grep -a '<date>' ~/.hermes/logs/med-auto-confirm-audit.log` for `CONFIRM` and `HOLD` before replying; an
   unexamined hook is an assumption, not provenance.
7. **`chain_calc.py` arg/JSON shape (cost a KeyError detour, 2026-11-28).** A bare `chain_calc.py` invocation
   prints the state JSON — there is no `--json` flag (`Unknown arg: --json`), and `--help` is unsupported too.
   The top-level key is **`slots`**, not `slot_states` (`'slot_states'` → `KeyError`). Working probe:
   `python3 chain_calc.py | python3 -c "import json,sys; d=json.load(sys.stdin); [print(s, d['slots'][s]['status'], d['slots'][s]['ready_time'], d['slots'][s]['active']) for s in 'ABCDEF']"`.
   Exit code is 1 while any slot is still `pending` — that is state, not a failure.

If the reply names a slot, dose, or drug, those three must agree. Dry-run preview is not proof of a write.

## Related

- `med-tracker` (user-owned) — master med workflow, detection patterns, reminder architecture.
- `diet-tracker` (user-owned) — meal logging, macros, 5-category report format.
- `references/dexa-phase-vs-time-band-20261108.md` — verified case, raw outputs, JSON keys.
- `references/multi-dose-logging-20261110.md` — second OD-phase recurrence (`0mg` tell), 4-dose message logged drug-level, prior-day gap handling.
- `references/late-slot-hook-prelog-20261111.md` — hook pre-log at the user's own stated time, drug-level write rejected without `--source-text`, late-B chain shift (C 13:30 / E 20:00) with raw outputs.
- `references/same-slot-split-times-20261112.md` — slot B carrying two drugs at two different times: `overall: partial` after the first write (expected), read-back shape tell (`{}` from the date key).
- `references/slot-level-same-time-confirm-20261124.md` — one time for two drugs of the same slot via slot-level `--at` + `--source-text` (A: Akurit-2 + Pyridoxine), ambiguous `letram` resolved by clock, and the unchained chain times quoted without `chain_calc.py`.
- `references/chain-c-time-od-phase-20261126.md` — OD-phase `C ~10:00` printing before `B ~10:20`: `get_dexa_dose` per slot, `if_berbuka.py --json` (target 12:00, heads_up 10:00), and the two-drug slot-A confirm that preceded it.
- `references/chain-c-berbuka-heads-up-20261128.md` — second instance with a 17:20 anchor: `C ~08:20` from `heads_up`, `chain_calc.py` JSON shape (`slots`, no `--json`), and the partial→completed two-drug slot-A write.
- `references/hook-prelog-partial-slot-20261127.md` — slot A hook pre-log with the `taken -> taken` dry-run tell, slot B drug-level write leaving `overall: partial` (dexa companion asked one line), and the `--check` exit-code trap.
- `references/cc-compound-and-slot-e-confirm-20261113.md` — compound CC confirmed on an OD phase via `--compound cc`, and `--source-text "Aku makan letram 8.15pm"` (owner's own shorthand) accepted for slot E drug-level.
- `references/diet-log-entry-write-20261114.md` — `diet_report.py` has no append subcommand: key set, 0 kcal supplement rows, PROVISIONAL anchor rule, parse proof.
- `references/window2-backfill-20261122.md` — retrospective Window 2 added to an already-written day: window-level assert, untouched Window 1 rows, deficit rebuild off a finalized burn, reporter counting `meals[]`.
- `references/hook-future-intent-phantom-20261122.md` — hook wrote a postponed dose ("Letram jap lagi") as a take: audit line, root cause, `--reset` correction, the two-tier future-intent guard and its restart caveat.
- `references/uncountable-day-photo-reprice-20261122.md` — 3-window social day: missing attachment handled honestly, photo-driven reprice in place (506 → 490 kcal), band reporting, PENDING clock, Dexa sodium/potassium notes.
- `references/dexa-od-transition-20261118.md` — first BD→OD day: phase 15 table, owner-vs-taper 4 mg/5 mg conflict handling, inactive slots printing as `—`, hook pre-log provenance at 20:50.
- `references/chain-output-paths-20261115.md` — `--next` vs `--template` vs `--summary` vs `chain_llm.py` on an OD phase: which one delivers, the stale "Akurit-4" label, `chain_monitor.sh` flow, CLI quirks.
- `personal-state-write-integrity` → `references/multi-drug-confirm-invocation-20261117.md` — a second drug id in one `med_confirm.py` call is silently dropped; one call per drug, `partial` then `completed`.
- `references/diet-target-and-weight-trend-20261124.md` — `deficit_target_kcal` vs the legacy `target_daily_intake_kcal`, the 11-day deficit reconciliation, and why "weight static" was an unmeasured claim (`body_weight_measured_date` 20261115).
