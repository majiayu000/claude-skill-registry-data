---
name: clawock-earnings-review
description: Event-driven, primary-source earnings review for US and HK equities powered by the clawock CLI (v0.5.3). Builds memory/earnings/<TICKER>/<period>.json and delegates source grading (A/B/C), cash conversion, FCF, dilution, promise roll-forward, dual-source provenance gating, and thesis-evidence emission to clawock earnings and clawock thesis drift. Never places trades and never edits thesis state automatically.
---

# Clawock Earnings Review (`v0.5.3`)

An event-driven primary-source earnings review workflow. Run it when an issuer reports results, when a management commitment comes due, or before a thesis review requiring audited numbers.

The authoritative output is **`memory/earnings/<TICKER>/<period>.json`**; any Markdown summary you present afterwards is strictly a rendering of the validated JSON and `clawock earnings review` output.

---

## 1. Prerequisites

```bash
python -m pip install clawock
clawock --version                      # expect: clawock 0.5.3
clawock earnings --help                # inspect subcommands: validate, review, promises, thesis-evidence
```

---

## 2. Ownership split: what Python computes vs what the agent owns

| Owned by `clawock earnings` (deterministic Python) | Owned by the agent |
|---|---|
| Source grade `A / B / C` and whether footnote claims are allowed | Reading the primary filing and paraphrasing key disclosures |
| Cash conversion, FCF, working-capital gaps, dilution, SBC share, margins | Selecting which segments, risks, and footnotes matter |
| Guidance beat / inline / miss calculations | Recording management commitments and measurable targets |
| Promise ledger roll-forward (`met / partial / missed / not_due / unverifiable`) | Locating the primary document proving the outcome |
| Dual-source provenance release gate | Judging whether the reported period alters the thesis |

**Rule:** Never compute or assert derived quality metrics in prose — run `clawock earnings review` and quote its verified output.

---

## 3. Five-step workflow

### Step 1 — Collect first-party documents (source hierarchy is non-negotiable)
- **US equities**: SEC EDGAR filing (`10-K`, `10-Q`, `8-K`) or issuer IR release first, verified against structured XBRL via:
  ```bash
  clawock filings <TICKER> --filings 10-K,10-Q,8-K --financials --json
  ```
- **HK equities**: HKEX results announcement or issuer IR report first, verified against structured financial tables via:
  ```bash
  clawock fundamentals <5-DIGIT-CODE> --indicators
  clawock fundamentals <5-DIGIT-CODE> --statements income
  ```
- Third-party summaries may only fill gaps and automatically lower the source grade.

Record each document once in `documents[]` with `source_class`, a stable `locator`, `retrieved_at`, and `covers_period`. Store concise paraphrases and locators — never paste lengthy copyrighted transcripts.

Mechanical source grades:
- **Grade A**: covering primary document + structured dataset (footnote claims enabled).
- **Grade B**: structured dataset without a covering primary document (footnote claims **disabled**).
- **Grade C**: third-party sources only (footnote claims **disabled**).

A low grade describes source completeness, not company quality.

### Step 2 — Build a consistent comparable history
- Include at least **4 comparable quarters** (or 4 half-years, or 3 annual periods).
- `basis` (GAAP vs non-GAAP), `currency`, and `unit` must be identical across every comparable period — mid-series switches fail validation.
- `revenue`, `net_income`, and `ocf` are mandatory per period; omit unavailable secondary fields explicitly as `unavailable` with a reason rather than fabricating zeros.

### Step 3 — Roll forward management promises & capital allocation
Carry forward every promise from the prior period's ledger (promises may never be silently dropped; `met`, `partial`, and `missed` are terminal):

```bash
clawock earnings promises \
  memory/earnings/<TICKER>/<previous>.json \
  memory/earnings/<TICKER>/<current>.json
```

- An overdue promise with no reported result becomes `missed` if this reporting period covers its due date, or `unverifiable` if the due date passed with no covering report yet.
- Record buybacks, dividends, M&A, debt/leverage shifts, divestitures, and new-business capex in `capital_allocation[]`.

### Step 4 — Dual-source provenance & release gate
Every published numeric metric requires two independent sources in `provenance` (single-sourced figures or out-of-tolerance discrepancies fail the release gate):

```bash
clawock earnings validate memory/earnings/<TICKER>/<period>.json
clawock earnings review   memory/earnings/<TICKER>/<period>.json
```

`review` outputs the source grade, provenance verdict, quality metrics, and `anomaly_flags`. A non-zero exit means the artifact is **not releasable** — fix the artifact rather than writing around the failure.

### Step 5 — Hand evidence to the thesis registry (not a trade verdict)
```bash
clawock earnings thesis-evidence memory/earnings/<TICKER>/<period>.json
```

This emits `evidence[]` rows and `dimension_suggestions` without mutating any thesis. To update a thesis, append the emitted rows into a new version of `memory/theses/<thesis-id>.json` and run:

```bash
clawock thesis drift old-thesis.json new-thesis.json
```

The thesis registry checks evidence freshness independently and rejects dimension changes backed by stale evidence.

---

## 4. Hard limits

- **No composite "master score"**: a red-line governance or accounting integrity flag is never averaged away by strong top-line growth.
- **No automatic trade**: sizing and actions remain strictly under the decision (`clawock run publish` / `clawock record`) and risk contracts.
- **Headlines are not filings**: price reactions and media summaries cannot override primary financial statements.
- **Missing documents lower the grade**: never invent a missing metric to keep Grade A.
