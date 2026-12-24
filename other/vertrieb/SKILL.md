---
name: vertrieb
description: "Use when a lead needs a quote with a discount gate."
version: 1.0.0
author: OpenAmer Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  openamer:
    tags: [sales, leads, quotes, pipeline, discount, company, approvals]
    related_skills: [company-os, secretariat, buchhaltung, e-rechnung]
prerequisites:
  commands: [python]
---

# vertrieb

## overview

Department pack #5 on the `company-os` spine: leads, quotes and a discount gate.
A quote goes into `quotes/<lead>.txt` and becomes an `ANGEBOT-<lead>` task carrying
the net price. Above 10 % discount the task is `pending_approval` even if the role
has no spending limit.

## when to use

- "Angebot schreiben", "Lead anlegen", "Pipeline", "Rabatt freigeben".
- A price concession must be visible on the board instead of in a chat.
- Not for: contracts, signatures, e-invoices (use `e-rechnung`), payment status
  (use `buchhaltung`).

## setup

A company workspace from the spine with role `vertrieb` (limit 0 = unlimited).

## installation

```bash
V=skills/productivity/vertrieb/scripts/vertrieb.py
python $V lead ./firma L1 "Kunde X GmbH" 5000
python $V quote ./firma L1 5 vertrieb
python $V quote ./firma L1 15 vertrieb     # -> pending_approval
python $V stage ./firma L1 won
python $V pipeline ./firma
```

## usage

- `lead <id> <name> <value>` writes `leads.json` (stage `lead`).
- `quote <id> <discount_pct> [role]` computes net = value * (1 - discount/100),
  writes the quote text, and creates `ANGEBOT-<id>` with `amount = net`. Discount
  above 10 % forces `pending_approval`; the role limit still applies on top.
- `stage <id> lead|quote|won|lost` moves the lead.
- `pipeline` prints every lead with stage, value, quote id and the pipeline value
  (lost leads excluded).

## verification

- `quote ... 5` -> `approved`; `quote ... 15` -> `pending_approval`.
- `SPINE approve ANGEBOT-L2 vertrieb` -> exit 3 (four-eyes), `... chef` -> 0.
- `pipeline` after one won 2000 lead -> `pipeline value: 2000.00` if it is the only
  live lead, otherwise the sum of live leads.
- `company.py audit ./firma` -> `chain OK`.

## pitfalls

- `MAX_DISCOUNT = 10.0` is the only threshold here; raising it is a policy change,
  not a config tweak.
- The quote text is a plain template without line items - a real offer belongs in
  `docx`/`xlsx`, with the task id as reference.
- Re-quoting the same lead overwrites the same `ANGEBOT-<id>` task and text, so
  history lives only in the audit ledger.
- `lost` excludes the lead from the pipeline value; `won` does not (a won deal is
  still value until it is invoiced through `buchhaltung`).

## troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `unknown lead` | lead id never created | `vertrieb.py lead ./firma <id> <name> <value>` |
| `unknown role vertrieb` | role missing on the spine | `company.py role ./firma vertrieb 0` |
| `discount must be 0..100` | percent outside range | pass e.g. 5 or 15 |
| quote stays `pending_approval` | discount > 10 % | approve from another role |

## Exit criteria

Each lead has one stage and at most one live quote; every quote above 10 % discount
is visibly `pending_approval` until another role approves it; `audit` prints
`chain OK`.
