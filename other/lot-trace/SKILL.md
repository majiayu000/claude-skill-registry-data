---
name: lot-trace
description: Traces every lot back to supplier lots and forward to customers through receipt, production and shipment CSVs, and lists broken links, lots with no origin or no destination, cycles, lots shipped before they arrived and lots used beyond what came in. Use when someone asks "which customers got lot 4471", "where did this batch come from", "can we trace every lot for a recall", or before a mock recall or traceability audit. Not for stock counts against movements (use inventory-reconcile) or checking shipment addresses, HS codes and Incoterms (use shipment-data-check).
license: MIT
metadata:
  pack: supply
  version: 0.7.0
  needs: python3
---

# Lot trace

Produces, for a set of receipt, production and shipment records, each lot's chain back to supplier lots and on to customers, and every place where that chain breaks.

## Done when

- `scripts/lot_trace.py` ran on all the record files the user gave, and its RESULT line is reported as it printed it.
- Each broken link names the lot and the file and row it came from.
- Lots with no origin and lots with no destination are listed by lot number, not summarised.
- For a recall question about one lot, the supplier lots behind it and the customers it reached are given from the script's trace, not worked out by hand.
- Rows with an unreadable date or quantity, or a blank quantity where the file has a qty column, are listed as not verified, not counted as fine.

End in exactly one state: **pass** (every lot in scope traces back to a supplier lot and forward with no break), **fail** (a broken link, a lot with no origin, a cycle, a lot out before it came in, a lot used beyond what came in, or a dead end when an on-hand file is given), **not verified** (name the rows and what could not be read), or **blocked** (no receipts file, columns the script cannot map, an unknown lot).

The script checks that the records link up. It does not check them against a traceability rule set such as FDA FSMA section 204 (Food Traceability Rule) or EU Regulation 178/2002 article 18, and it does not know which key data elements those require. It is not legal or regulatory advice; for a real recall or an audit, the person responsible for quality or regulatory affairs signs off.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| Receipts | a CSV with lot, supplier and supplier lot per row | without it nothing traces back; ask for the goods-in export; end as blocked |
| Production and shipments | CSVs with output lot and input lot, and lot and customer | without them the trace stops at receiving; the script warns and says so |
| Stock on hand (optional) | a CSV of lots still in stock | without it, lots with no destination are listed as warnings only |

A spreadsheet (.xlsx) is not read directly: export each sheet to CSV first.

## Steps

The script is `scripts/lot_trace.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/lot_trace.py"`.

1. **Check needs.** Find the record files. Read only their header rows. A folder holding `receipts*.csv`, `production*.csv`, `shipments*.csv` and `on_hand*.csv` is picked up by name.
2. **Run the trace.**
   ```
   python3 scripts/lot_trace.py <folder> [--on-hand stock.csv] [--lot LOT] [--out trace.json]
   python3 scripts/lot_trace.py --receipts r.csv --production p.csv --shipments s.csv
   ```
   - `--lot` prints one lot's chain (back to supplier lots, on to customers) and checks only the lots in it. Use it for "who got lot X" and "where did lot X come from".
   - `--out` writes every lot's chain to a new JSON file for the recall file; it refuses a name that exists.
   - `--tolerance` allows a small over-use from rounding or scale error; the default is 0. Say if it was changed.
3. **If blocked on columns.** The script prints the columns it saw. Map them, for example `--map lot="Batch #" --map customer="Sold to"`, and run again. Say which mapping was used. Accepted names are in `references/trace-fields.json`.
4. **Report.** End state first. Then each FAIL line with its lot and row, the NOT VERIFIED rows, the warnings (no destination, two origins, missing files) and, for a one-lot question, the trace lines as printed.

## Rules

- Report the script's chains. Do not join lots by eye or infer a link the records do not show.
- Never edit the records. A missing supplier lot or customer is for the user to fill in at the source.
- A lot with no origin stays a finding even if the user remembers where it came from; ask them to record it.
- Lots with no destination are information when there is no on-hand file; say they may be in stock.
- Do not say the records meet a regulation. Say which links are present and which are not.

## Not for

- Stock on hand against receipts, shipments and adjustments → use `inventory-reconcile`.
- Address, weight, HS code, Incoterm and date checks on shipment files → use `shipment-data-check`.
- Supplier on-time performance → use `lead-time-report`.
- Plain column rules on any CSV (unique, not null) → use `data-check`.
- Deciding whether to recall, or writing the notice to customers.

## Level

- beginner: explain one step back and one step forward, and why a missing supplier lot widens a recall.
- standard: as written.
- expert: the FAIL, NOT VERIFIED and trace lines and the RESULT line. Every check runs at every level.
