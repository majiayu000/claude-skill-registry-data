---
name: external-ai-report-audit
description: Use when auditing another AI's report or plan.
metadata:
  hermes:
    tags: [research, verification, second-opinion, evidence]
    category: research
---

# External AI Report Audit

Use when the owner forwards a research report, feasibility study, or execution plan produced by
another model (Sol, Copilot, a web-search-only agent) and asks *"your feedback?"*, *"is this good?"*,
or *"siapa betul?"*.

His workflow is deliberate: he runs the same question through two agents with different tool access
and expects the second one to catch what the first could not. Grading the report is the deliverable;
praising it is not.

## The failure this skill exists to prevent (2026-11-15)

The report asserted *"Phone Model Confirmation: Honor 600 Pro 5G"*. My prompt had said that field was
unknown, so I called it fabricated. He had told me the model in July 2026 — two sessions in his own
history. His reply: *"Tak overclaim, aku pernah nyatakan pada kau … kau yang lembap susah nak cari dalam
our conversations … Kau lagi lembap dan malas nak go through pasal aku."*

Two distinct errors, both mine:

1. I audited the report's citations but never retrieved my **own** memory of the owner's setup.
2. I escalated "I don't remember this" into "they invented it" — an accusation with no evidence.

## 1. Bucket every claim before grading it

A report can be right on facts and wrong on implications. Grade three separate things:

| Bucket | Question | Typical verdict |
|---|---|---|
| Fact | is the quoted number/API/code real? | VERIFIED / UNVERIFIED / FALSE |
| Implication | what do they conclude from it, for *this* user? | SOUND / INCOMPLETE / WRONG |
| Advice | is the recommended architecture usable here? | ACCEPT / ADAPT / REJECT |

Worked example: "Huawei daily calories are active-only" (fact, sourced, fine) → "safe to add on top of
BMR 1449" (implication, incomplete — his TDEE is `BMR × PAL 1.15–1.20`, so adding the device figure on
top double-counts) → "use it directly" (advice, needs a PAL-floor rule).

When you call an implication wrong, say **which bucket** — "kesimpulan kcal salah" when only the
implication was incomplete is itself an overclaim, and he will catch it.

## 2. "Data Gap" is often a tool gap — re-fetch before repeating it

Reports written by search-index agents label anything they could not open as UNVERIFIED. Check the
cheap ones yourself:

- `raw.githubusercontent.com/<owner>/<repo>/<branch>/<path>` — fetchable with plain `curl`; a search
  index not holding it means nothing. (They reported the error-code list as unverifiable; `const.py`
  held every constant.)
- `https://api.github.com/repos/<owner>/<repo>` — proves a repo exists, with stars / `pushed_at` /
  license. Two repos they declared non-existent both returned metadata.
- Any cloud host they call "maybe": resolve it and probe it (`getent hosts`, `curl -I`) before repeating
  their caveat.

Rule: a gap you can close in one call is not a gap — close it, then quote the raw output.

## 3. Claims about the owner's own setup: retrieve first, accuse never

Before writing "fabricated", "assumed", or "invented" about anything concerning his devices, accounts,
paths, or prior decisions: `session_search` for the fact. If it is there, the report is **right** and the
overclaim is yours — say so plainly, in the same message, and record the fact in memory so it cannot
recur.

A third-party report being right about him is not a small thing to concede: he reads it as "another AI
knows my setup better than my own assistant".

## 4. Test designs vs test results

Grade the *discriminating power* of a proposed test, not just its verdict:

> Probe returned `HTTP 403` + `Content-Length: 554` + the **same** `ETag` from two different regional
> hosts. That proves both exist and reject anonymous calls — it cannot tell which one serves his account.

So "Test 1 passes" carries no information about region. Name what a test can and cannot distinguish,
and which test actually decides (here: the OAuth exchange, and a 24 h token-concurrency run).

## 5. Scorecard output, then one request

He wants to know *who was right where*, not a merged consensus:

```
verdict line (accepted / accepted-with-corrections / rejected)
per point: OK they right · X they wrong (evidence) · ~ incomplete (why)
what I retract (mine, stated first)
what still stands (evidence attached)
one decision request
```

Do not re-argue a point after conceding it, and do not let a retraction soften the points that still
hold evidence.

## 6. Never launder their conclusions into yours

Every relayed figure carries a provenance tag: `verified here (command/output)` · `their claim,
single source` · `THEORETICAL, not executed`. Consensus between two AI-generated reports is not
corroboration — they can share the same blind spot (both missed the PAL layer for a full round).

## 7. Executing their plan (when he says "follow this until complete")

A relayed plan's own gate clauses outrank the instruction "until complete". Worked 2026-11-15: the plan
said *stop at the end of every phase, show real output, get confirmation*, and he pasted it with "follow
this instructions until complete … make sure do not proceed with your own assumption".

- **Stop at gates the plan defines**, even when he sounds like he wants the whole thing finished now.
  Gates that need his hands (phone settings, browser consent) stay his; gates that need a decision stay
  his too.
- **A green light from the other AI is not his approval.** He pasted the other model's "cara reply kepada
  Hermes" block; the actual go/no-go still had to come from him in his own words.
- **Plan-vs-reality mismatches get reported, not silently fixed.** The plan said *verify the Asia hosts
  are present and pinned first*; reality was index 2 and no Asia session host at all. Report both options
  with evidence and let him choose (he picked "pin dra first, keep dre/drru as fallback") — do not patch a
  hosted table on your own initiative and call it verification.
- **Each phase ends with raw numbers**, not a summary: `IMPORT_OK`, `resultCode`, KB of RSS against the
  gate, validator exit code, and the margin if it is thin (29,516 KB vs a 30,000 KB limit is a pass with
  484 KB of headroom — say that, don't say "comfortably under").
- **Pre-authorised patches only.** The plan allowed one specific patch under a stated stop condition
  (relative-import fallback). Apply exactly that, say which line changed, and reproduce the failing
  output first so the patch is justified by evidence.

## 8. Auditing a system *document* (README / runbook), not a research report

He also forwards docs an AI generated about **his own live system** and asks for a check. Different
failure shape from a research report: the prose is usually accurate, the damage is in *attribution* and
in *one-observation claims dressed as capabilities*. Deliverable is a verdict table, not a rewrite.

**Method (worked 2026-11-16, 15 claims, 12 true / 1 wrong / 2 partial):**

1. Enumerate every checkable claim first (cron times, memory ceilings, endpoints, file layout, formulas).
2. Attach the exact command/output per claim. `cronjob list` for schedules, `grep -o 'RSS_KB=[0-9]*' logs/*.log | sort -n | tail`
   for a peak, `git ls-files`/`ls -la` for layout, `cat` of the constant file for endpoints.
3. Verdict per row: ✅ TRUE / ❌ WRONG / ⚠️ PARTIAL, each with the path+line that proves it.

**The three failure classes that actually showed up:**

| Class | Example | How to catch it |
|---|---|---|
| Mechanism credited to the wrong file | doc said the 40,000 KB RSS gate lives in `schema_validator.py`; it lives in the shell wrapper (`grep RSS schema_validator.py` → 0 hits) | grep the *named* file for the constant, not just the repo |
| n=1 dressed as capability | "<1 % variance vs the official app" from one 322.2 vs 325 kcal session (0.86 %, one workout, app figure read off the UI by the owner) | convert every %-variance claim into its n; n=1 → "one observed comparison (n=1)" with the raw pair |
| Layout invented from intent | wrapper listed inside the package root; it lives in `~/.hermes/scripts/` (what cron calls) plus a repo copy | `find`/`ls` the claimed path, and check what the cron job's `script:` field resolves to |

**Also check the baseline, not just the delta.** A variance figure is only as good as its denominator: if
the reference number was read by the owner from a phone screen, the claim is `owner-attested n=1`, not a
validated bound — say so, and never let it become "proven accuracy".

**Never rewrite a doc he says is already fixed.** After an audit he may reply *"aku dah kemas kini terus…
jangan ganti dengan draf lampiran tadi"*. Verify with `md5sum` that the repo copy and the runtime copy are
identical, confirm the four fixes are present, then continue from the current file. Re-applying the draft
you audited would revert his corrections.

## 9. Auditing a report about the owner's own **health plan** (2026-11-19)

Same scorecard method, one extra non-negotiable: **retrieve his plan before grading theirs.** A health
report can get every arithmetic check right and still be useless, because it grades a plan he never had.

His challenge after a numerically-heavy audit: *"Kau tak mentioned pun pasal adaptive diet plan aku? Reason
sebalik decision aku? Kau takde mentioned purposes dan goals aku?"* — the omission was the headline finding,
not the numbers.

**Load these first, in order:**

1. `~/.hermes/diet-log.json` → `profile` (targets, policies) + the last 30 `logs[]` entries.
2. `~/.hermes/dexa_taper.json` → today's phase, `freq`, mg. A taper phase changes what "normal" eating is.
3. `session_search` for his own statements of purpose. If it returns nothing, **say retrieval came back
   empty** and ask him to confirm the plan — never recite "his plan" from memory as if it were sourced.
4. Anything he introduces *during* the audit (a supplement he just bought, a cadence change) belongs in the
   rebuttal. Ignoring it reads as not listening.

**Standing plan facts to check the report against** (each dated; re-confirm if older than ~2 weeks):

- Deficit target **>1,400 kcal/day** (his words, 14 Nov) — *not* the textbook 500–750 band.
- IF **17–19 h**, broken in the afternoon; food anchor, never a med timestamp.
- **Carb cycling with deliberate refeeds.** Cadence is his to state (19 Nov: "target every 2 weeks"); a
  high-carb day in the log (12 Nov: 1,731 kcal) is the plan, not a cheat.
- Protein floor **1.2–1.6 g/kg**; goal as he corrected it on 17 Nov: *balance kesihatan — berat masih turun
  atau maintain — plus kurangkan risiko penyakit sedia ada*. Not weight-only.
- Meds from `med-schedule.json` / `dexa_taper.json`, not from inference.

**Failure classes that actually appeared in the forwarded report** (all caught with the log):

| Class | What they did | How to prove it wrong |
|---|---|---|
| Back-solved denominator dressed as a measurement | "TDEE 1,930" — actually `intake + deficit` | quote the canonical `burn.tdee_kcal` (1,657 PAL-floor) and state the 273 kcal inflation |
| Average contaminated by non-auditable days | mean deficit 1,174 incl. a 2,225 kcal deficit on a DATA GAP day | recompute over `meal_items`-bearing days only; name the excluded days |
|"Starvation day" list from missing data | 3 of the 6 cited days are SCALAR_ONLY (no items), 1 is an adjudicated gap | separate measured low days from unmeasured ones; never cite absence of logging as evidence of not eating |
| Diet composition invented from intent | "hampir sempurna B-type: timun, tomato, pegaga, salad" | count items: 124 rows → ayam 32, telur 32, goreng 17, roti 6; salad 2, pegaga 2 |
| Clinical diagnosis from a food log | "orthorexia", "disordered eating" | diagnosis needs distress/behaviour data, not a log; "cuci & perah ayam" is his MAX-BOUND pricing habit |
| Lean-mass claim with no measurement | "sebahagian besar turun tu otot" | log arithmetic: Σdeficit ÷ 7,700 = fat-equivalent; the rest is water/edema/glycogen until DEXA/BIA exists |
| Mechanism gain without evidence | "IF + low intake = double catabolic stress" | fasting hours don't add catabolism at equal deficit + protein; name the actual lever (protein, resistance work) |
| Safe-band advice that ignores his stated goal | "defisit selamat 500–750, naikkan ke 1,441 minimum" | grade the advice bucket: correct as generic guidance, wrong as instruction for him |

**Deliverable variants:**

- *"Defend aku"* → he wants a **ready-to-paste rebuttal in his own voice** (Manglish, first person, numbered
  context → their errors → what he rejects → what he accepts), plus a short *"before you send"* block listing
  your own unverified pieces (a product panel you only have for v1, a price nobody gave you, a cadence only he
  can confirm). Own your omission in the first line of your message, before the draft.
- Keep **one** conceded point, aimed at the single lever (protein). Everything else is defence with evidence;
  do not soften it into a tie, and do not concede "crash diet is unsafe" as a package — that re-litigates a
  decision he already made and will cost you the next correction.
- Quote guideline numbers only with their source (TB active disease: 1.2–1.5 g/kg, NTEP India). Label the rest
  THEORETICAL rather than inventing a threshold.

## 10. Auditing automated ops reports (nightly closure / auto-remediate), 2026-11-24

Different artifact class from §8–9: not a research report, not a doc about his system — a **machine-generated
ops digest** about his own repo and cron state (a nightly closure verification and a 00:25 auto-remediate
summary). He asks *"apa yang kurang dekat sini?"* and wants the gaps, not a rewrite.

Grade **actionability**, not prose. The reports are usually honest; the failure is that a blocker is
reported without the data that would let him act on it.

| Gap class | Symptom | The check that proves it |
|---|---|---|
| Counting-mode ambiguity | Report A: `Final repo: NOT CLEAN`. Report B: `88 untracked`. Reads as two different trees | `git status --porcelain \| wc -l` → 22, `--porcelain -uall \| wc -l` → 88, `-uno \| wc -l` → 0 tracked. Same tree; default porcelain collapses untracked dirs, `-uall` expands to files. **Both reports were right and neither said which mode it used.** |
| Verdict with no data | `NOT CLEAN` and nothing else | demand count + tracked/untracked split + path set. A dirty-tree verdict without the path set cannot be acted on or reconciled against the next run |
| Self-contradicting gate state | `Primary result: HOLD` + `Owner decision: NOT REQUIRED` | HOLD implies a blocker; if no owner decision is required the report must name the automatic exit condition. If it can't, it is not a HOLD — it is an unclassified failure |
| Volatile artifact handoff | `patch ada di /tmp/...` with no hash | `/tmp` is not durable. Require sha256 + a copy into the SSOT candidate area before calling a fix "ready but not deployed" |
| No exit instruction | "tiada hook inbound untuk `--approve-prefix`" but not the command that *would* clear it | every blocked item must ship the exact unblocking command/line, or it costs him a round trip |
| Missing evidence tags | no `LOCAL-VERIFIED` / `LIVE-VERIFIED` / `REMOTE-VERIFIED` | AGENTS.md §1 requires provenance per claim; without tags the reader cannot tell inspection from assumption |
| Unexpanded counts | "10 known drift" named, never listed | a count without enumeration cannot be checked and will be re-reported next night |

Cross-report reconciliation rule: when two automated reports disagree on a number about the same object,
re-run the measurement yourself before calling either wrong — check the **aggregation mode, the timestamp,
and the scope** first (git porcelain vs `-uall`, `/tmp` vs live, source vs live vs manifest ref). A count
difference is a hypothesis, not a contradiction, until the mode is known.

Deliverable shape (worked 2026-11-24): per report → (a) what is actually true now with the command that
proves it, (b) what the report asserts without evidence, (c) what is missing to make it actionable. Then
rank the gaps by whether they blocked a decision tonight. Do not re-audit arithmetic when the gap is
provenance.

Full worked case, commands and outputs: `references/ops-closure-report-gap-audit-20261124.md`.

## 11. A relayed report is also an instruction relay (2026-11-28)

New shape: he pastes another model's long report **together with a skill invocation** and a block the
other model wrote *for him to send to me* ("salin teks di bawah ni"). So one message contains: their
findings, their rebuttal of my earlier proposal, their chosen config values, and a demand to write live
state. Treat the three layers separately — the findings get audited, the values are his decision only
because he forwarded them, and the write still needs his own words.

**Failure classes that actually appeared:**

| Class | What they did | How to check |
|---|---|---|
| Statistic not reproducible | "purata defisit 1,147.0 kcal/hari (37 hari)" — real mean **1,176.1**, median **1,131.3** | recompute mean *and* median from the log; state both. Then **try plausible subsets before calling it wrong**: excluding the one gap day (9 Nov, 164 kcal intake) gives **1,146.99** — reproducible to 0.01. Verdict becomes "betul atas 36 hari lengkap, bukan atas semua 37", not "fabricated" |
| Window chosen to flatter the claim | 9 days in the 1,400–1,719 band, excluding today's partial day | recount with and without the in-progress day and say which set the number came from |
| False threshold pass | "protein hampir penuh **mencapai lantai 70.8 g**" at 67.3 g | subtract. 3.5 g short is a fail, and the log already stored a stricter 1.6 g/kg floor (94.4 g) they never quoted |
| Stale value dressed as current | "berat terkini kekal 59.0 kg" — type-8 sample dated 2026-11-15, 13 days old | every biometric needs its `measured_date`; escalate only the missing date, not the number |
| Attribution with no measured basis | "turun 71→59 kg guna pace tu" | 12 kg / 69 days = 1.22 kg/wk; but 2 Nov clinical 62.8 vs home scale, and dexa edema is in that delta → "partly water, not all fat" |
| Generator identity unstated | `Ref: IntermittentFasting-20261128-018` — `grep -rln` over `scripts/` → 0 hits | if the ref format exists nowhere in the repo, the report came from a different pipeline with different rules. Say so: two generators means two standards and he cannot tell which answered |

**They caught a field I missed — widen the check, do not defend the proposal.** Their extra condition was
that `diet-log.json` carries **two** deficit targets: `daily_deficit_target_kcal` *and* `deficit_target_kcal`
(added 24 Nov). Verified — both were 1400, so fixing one leaves the contradiction alive. Rule: before
proposing any profile/state value change, dump **every** key and grep for semantic duplicates (same meaning,
different name). A single-field fix loses to duplicated state every time, and conceding this cost nothing —
it made the second pass correct instead of adding another review round.

**When they are right about my own proposal, retract the mechanism, not the principle.** They were
correct that "clamp deficit at 750 and floor intake at BMR" would hide the real number — that is the same
falsification class this skill exists to catch, and it was my error. But their replacement (no guardrail
at all) is also wrong: the fix is **advisory text only** (a `⚠️` line), arithmetic untouched. Concede
first, in the first line, then state what still stands.

**The relay trap — quoted chat is not confirmation.** Their report "proved" 4 boiled eggs + a banana were
eaten by quoting his 12:15 message and the 13:03 follow-up that went unanswered. The original sentence
began *"Kalau aku order telur rebus 4 biji okay ke?"* — a hypothetical. An external model cannot close an
owner gate, and neither can a quote of an ambiguous message. Say the log is still at the verified 66.0 kcal,
give both totals (confirmed vs if-confirmed), and ask for one line in his own voice. Never write the food
in to make the pasted plan complete.

**Also verify the pipeline claim before quoting it as a defect.** Their arithmetic on my clamp was right,
but their "0.45 kg/minggu is a stale legacy field" framing was only half true: the profile holds two
mutually exclusive values (target 1,400 = 1.27 kg/wk vs est_loss 0.45 = 495 kcal/day). The defect is the
contradiction, not staleness — and the contradiction is exactly why two agents produced two different
targets.

Full numbers, the profile contradiction, and the before/after of my retraction:
`references/relayed-diet-report-audit-20261128.md`.

## References

- `references/relayed-diet-report-audit-20261128.md` — relayed report + instruction relay: re-derived
deficit statistics, the false protein pass, the generator-identity check, and the advisory-only correction. — nightly closure + 00:25 auto-remediate reports:
  the 22-vs-88 counting-mode reconciliation, the seven gap classes, the live commands used.
- `references/health-report-audit-20261119.md` — the forwarded "756 kcal = starvation" report: full
  scorecard, the 8 failure classes with the log evidence, and the rebuttal draft sent to him.

- `references/huawei-report-audit-20261115.md` — full worked case: five-point scorecard, the retraction,
  the two non-discriminating probes, and the evidence commands used.
- `references/huawei-doc-claim-audit-20261116.md` — the 15-row verdict table for the forwarded Huawei sync
  documentation: what held, the misattributed RSS gate, the n=1 "<1 %" claim, and the layout drift.
- Related: `health-log-state-verification` §4c (same "ask before inferring" failure class, in state
  writes), `evidence-first-communication`, `grounded-citations`.
