---
name: warm-scout
description: >
  Human-paced multi-platform account warming, style scouting, comment-mining, and
  /checkit compounding loop driven through Interceptor in an isolated background
  window. Replaces prose-only warming rules with a tested deterministic gate
  (`scripts/warm_scout.py`, exit 0 allow / 1 refuse / 2 error) that enforces an
  flock-serialized mutex lock, verified account identity, exact-item owner approval
  receipts for active writes, transactional graduated daily caps, qualifying
  passive-watch floor, anti-slop/anti-promo/humanizer comment linting with concrete
  observed evidence, unsearched `feed_purity` telemetry per platform and surface,
  20-168h comment visibility canaries, and PII-stripped demand-signal handoffs into
  `content-flow` and the knowledge graph (`kg`). USE WHEN: warming a creator account
  on YouTube/Instagram/TikTok, running a scheduled warming + style-scouting tick,
  checking feed niche purity or comment canaries, extracting anonymized comment-mined
  episode ideas, or running the weekly compounding synthesis across skills, Maestro
  flows, and KG entities. NOT FOR: publishing/uploading videos or DMs (use `reel-loop`
  / `content-flow` `cf-release` with byte-bound owner approval), neutral outlier
  scraping for `reels.tsv` (use `cf-scout.sense` in a non-publishing session), or
  Moltbook/X loops (use `social-intelligence`).
license: MIT
metadata:
  author: "Broomva <carlosdavidescobar@gmail.com>"
  homepage: "https://github.com/broomva/skills/tree/main/skills/publishing/warm-scout"
  repository: "https://github.com/broomva/skills"
---

# warm-scout

Turn daily creator-account presence into a **measured, fail-closed compounding loop**
across four outputs: account trust & niche radar, visual/hook craft references,
PII-stripped audience demand signals, and `/checkit` KG entities.

Every hard rule is enforced by `scripts/warm_scout.py` (stdlib Python; exit `0` pass,
`1` refuse, `2` error) — never rely on prose memory for caps, locks, approvals,
comment quality, or privacy boundaries.

## State Directory Contract

Per-account runtime state lives **outside git** (default `~/.local/share/content-flow/warming/`):
- `policy.json` — owner-approved policy (`owner_approved_at`, `account`, `platforms`, `niche_topics`, `daily_caps_per_platform`, `min_passive_before_react`, `dwell_seconds_per_clip`).
- `state.json` — `session_count`, `rotation_index`, `phase_started_date`, `references_captured`, `checkit_filed`.
- `approvals.jsonl` — owner-attributed exact-item approval receipts (`warm-scout/action-approval@1`) binding `(account, platform, action, canonical_url, creator[, text_sha256])` before any active write (`like`, `follow`, `save`, `comment`).
- `reservations.jsonl` — transactional short-lived cap/duplicate reservations acquired atomically by `check-action` under `.state.flock` and consumed by `record --reservation-id`.
- `ledger.jsonl` — append-only structured receipts for every probe, watch, reaction, canary, and session close.
- `interceptor.lock` + `.state.flock` — `flock`-serialized, PID- and owner-checked cooperative mutex preventing races across participating ticks and callers that acquire it.
- `demand_signals.jsonl` — PII-stripped, redaction-reviewed comment-mined demand themes (strictly inside `state_dir`, never inside a git repo).

## Session Workflow (6 Deterministic Steps)

### 1. Plan & Jitter
```bash
SCRIPT=~/.agents/skills/warm-scout/scripts/warm_scout.py
python3 "$SCRIPT" plan-session          # omit --no-jitter on scheduled runs!
```
Sleep `jitter_seconds` (configured by `policy.json` `start_jitter_min`, default `120-480 s`) on scheduled ticks so platform telemetry never sees a fixed clock signature. Note `recommended_platforms`, `today_remaining`, and any `due_canaries`.

### 2. Acquire Mutex & Open Isolated Background Window
```bash
python3 "$SCRIPT" lock acquire --pid "$PPID" --session "session-<N>"
```
If exit `1` (`LOCK_HELD`), log `deferred_lock` via `record` and stop cleanly. Only the owning PID/session (or `--force` once the holder PID is dead) may release the lock.

Open an isolated background Interceptor window (NEVER focus Chrome or touch user tabs):
```bash
interceptor window new --group cf-warm "https://www.youtube.com"
```

### 3. Verify Account + Measure `feed_purity` Before Searching
For each platform in `recommended_platforms`:
1. Confirm the signed-in handle matches `policy.json` (zero login wall / CAPTCHA / action block). Record `account_verified --status ok` (or `account_skipped` and move to the next platform — never bypass a challenge).
2. **Before running any search**, sample the top 6-10 items on Home / Reels / For You and score unsearched niche purity:
```bash
python3 "$SCRIPT" record-probe --platform youtube --surface home \
  --niche-tsv accounts/<handle>/niche.tsv --items-json '[...]'
```
3. Check any `due_canaries` listed by `plan-session` (your own comments aged 20-168 h) and log `canary_check --status visible|hidden_or_missing`.

### 4. Human-Paced Consumption & Exact-Item Approved Reactions
- Spend 10-15 min total across 1-2 platforms: **>= 65-70% passive real watch** (`dwell_seconds_per_clip` 8-45 s, `status=ok`, valid canonical URL; `min_passive_before_react` count floor enforced deterministically by `check-action`) + 1-2 genuine niche searches or `niche.tsv` creator visits. Log every `watch_passive`.
- Passive watching, feed purity probing, canary checking, craft teardowns, demand mining, and `/checkit` ingestion run autonomously.
- **Active writes (`like`, `follow`, `save`, `comment`) require explicit exact-item owner approval:**
  - The owner records an exact-item approval receipt bound to `(account, platform, action, canonical_url, creator[, text_sha256])` via `approve-action --approved-by <owner>` (into `approvals.jsonl` or a dedicated `--approval-file`).
  - Before executing ANY browser write, call `check-action` — proceed **ONLY on exit `0`**, which atomically reserves the daily cap slot and returns a `reservation_id`:
```bash
python3 "$SCRIPT" check-action --platform youtube --action comment \
  --url "https://www.youtube.com/watch?v=<id>" --creator "@creator" \
  --evidence "At 0:18 the cutaway holds 1.5s on the beveled rotor pitch link" \
  --text "Holding 1.5s on the cutaway shows how the swashplate ring tilts the blade pitch cleanly."
```
  - Immediately after executing the approved action, log it with `--reservation-id <id>` (and never overwrite protected ledger keys via `--extra-json`).
- **Forbidden unconditionally (exit `1`):** `upload`, `post`, `publish`, `dm`, `message`, `edit_profile`, `edit_bio`, self-interaction, or duplicate targets.

### 5. Scout Craft, Audience Demand & `/checkit` Compounding
- **Craft teardowns:** When a clip exhibits standout pacing, hook framing, or visual craft, dissect it with `filmcraft` (`video_ingest.py` contact sheet + `ffprobe`), apply the **Scope Test** (fixed structure vs per-item treatment dimension), and append a concise teardown to `accounts/<handle>/references/inbox.md`.
- **Audience demand mining:** When peer comments reveal recurring questions, confusion, or backlash, verify redaction manually (no handles, emails, URLs, or verbatim quotes) and emit anonymized themes strictly inside `state_dir`:
```bash
python3 "$SCRIPT" emit-demand --out ~/.local/share/content-flow/warming/demand_signals.jsonl \
  --platform youtube --source-url "https://www.youtube.com/shorts/<id>" \
  --kind confusion --theme "turbofan-startup-from-dead-stop" \
  --angle "Explain the APU bleed-air pneumatic starter that spins the compressor before ignition" \
  --evidence-count 5 --redaction-reviewed
```
- **High-bar `/checkit`:** At most 1-2 per session into `~/broomva/research/entities/`. Deduplicate with `kg.py load` first, verify primary sources verbatim, and include a **Compounding Leverage Map** (skills, Maestro flows, KG entities, account strategy). Never auto-edit production code or file tickets unasked.

### 6. Mandatory Cleanup (Even on Error)
```bash
python3 "$SCRIPT" record --platform all --action session_complete --warmed-platforms "youtube,tiktok"
interceptor group close cf-warm && interceptor group list
python3 "$SCRIPT" lock release --pid "$PPID" --session "session-<N>"
```

## Weekly Compounding Synthesis
Run once per week:
```bash
python3 "$SCRIPT" report --days 7
```
Review chronological per-surface `feed_purity` deltas (`feed_purity[platform][surface]`), canary survival (`visible / checked`), passive-watch ratio, `references/inbox.md`, `demand_signals.jsonl`, and new `/checkit` entities to propose concrete upgrades via normal PR / `cf-adopt` owner review.

See [references/strategy-evidence.md](references/strategy-evidence.md) for the empirical grounding behind every rule.
