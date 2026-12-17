---
name: reconcile
description: Reconciles a bank statement to the books line by line (reference, amount, date window, batched deposits) and explains the balance difference to zero. Use when someone asks "reconcile the bank account", "why doesn't the bank match our books", "do a bank rec for November", or wants outstanding cheques, deposits in transit or items on one side only listed. Not for debits equal credits or a trial balance (use ledger-balance) or any two CSV exports compared by key (use data-diff).
license: MIT
metadata:
  pack: finance
  version: 0.7.0
  needs: python3
---

# Reconcile

Produces a bank reconciliation: every statement line paired with its book line (or a group of book lines), the lines found on one side only, amounts that differ on a shared reference, and the unexplained difference between the closing balances, which has to be 0.00.

## Done when

- `scripts/reconcile.py` ran on the user's bank file and books file, and its RESULT line is reported as it printed it.
- Every AMOUNT DIFFERS line is named with its reference, both amounts and the difference.
- Every line on one side only is listed, split into "in bank, not in books" and "in books, not in bank".
- With both closing balances given, the printed unexplained difference is reported; without them, the reply says every line had to match.
- Ambiguous matches and unreadable rows are listed as not verified, never counted as matched.

End in exactly one state: **pass** (every line matched, or both balances given and the unexplained difference is 0.00), **fail** (an amount differs on a shared reference, an unexplained difference, or unmatched lines with no balances given), **not verified** (name the ambiguous matches or unreadable rows), or **blocked** (a file is missing or empty, no date or amount column, mixed currencies, only one balance given).

Bank reconciliation is a financial control. This checks the two files and balances the user gives by arithmetic under mstack's own matching rules (window and group size in `references/defaults.json`); it does not apply any accounting standard or audit framework. It is not accounting or audit advice, and a qualified person signs off the reconciliation.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| Bank statement | a CSV export with date, amount (or money in / money out) and ideally a reference | ask for the export; end as blocked |
| Books | a CSV of the cash or bank account from the ledger, same period | ask for it; end as blocked |
| Closing balances | the statement's closing balance and the books balance on the same date | without them every line has to match; ask for them if items are expected to be outstanding |

A PDF statement or .xlsx is not read directly: export to CSV first. Two currencies in one run are blocked: convert first (`fx-check`, if installed).

## Steps

The script is `scripts/reconcile.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/reconcile.py"`.

1. **Check needs.** Find both files and read only their header rows. Look for the closing balances in the request or a note beside the files.
2. **Run the match.**
   ```
   python3 scripts/reconcile.py bank.csv books.csv [--bank-balance 4737.40 --books-balance 4910.00] [--window 3] [--out rec.csv]
   ```
   - Signs: money in is +, money out is - on both sides. Bank credit = money in; books debit = money in. If the books export has the opposite sign, add `--negate-books` and say so.
   - `--window` (days apart a match may be) and `--max-group` (lines in one batch) default to `references/defaults.json`; use the user's own policy if they state one.
   - `--out` writes a new CSV of every line with its status; it refuses to overwrite.
3. **If blocked on columns.** The script prints the columns it saw. Map them, for example `--bank-map amount="Value (USD)"`, and run again. Say which mapping was used.
4. **Report.** End state first. Then each FAIL line, the unmatched lists with what they likely are (a cheque not yet cleared, a deposit in transit, a fee or interest not yet booked), the MANY-TO-ONE matches, the ambiguous ones, and the WARN lines (stale items, possible duplicates).

## Rules

- Report the script's numbers. Do not pair lines or recompute the difference by eye.
- Never edit either file. Adjusting entries for fees or interest are the user's to post in their own books.
- An ambiguous match stays not verified. Do not pick one to make the result pass.
- A shared reference with a different amount is a finding even when the totals happen to agree.
- Unmatched items with no balances are a fail, not a judgement call: ask for the balances if they are expected.

## Not for

- Debits equal credits, trial balance to ledger → use `ledger-balance`.
- Report totals tied back to the trial balance → use `report-tie-out`.
- Any two exports compared by key, outside accounting → use `data-diff`.
- Invoice numbering, tax and totals → use `invoice-check`.

## Level

- beginner: explain deposits in transit, outstanding cheques and why fees appear on the bank side only.
- standard: as written.
- expert: the FAIL, UNMATCHED and RESULT lines only. Every check runs at every level.
