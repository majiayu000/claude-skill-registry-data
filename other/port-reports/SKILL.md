---
name: port-reports
description: Port invoices, statements, CSV exports and summary tables to Go so that totals, rounding, digit grouping, column order and locale formats stay the same to the last cent and byte. Use when code adds up money or percentages, or prints numbers for people or spreadsheets.
---

# Port Reports and Money Totals

A report is wrong when one cent is wrong, and nobody trusts the next one. The arithmetic is easy to port; what differs is where the original rounds, which way it takes a half, and what the locale does to the digits.

## When to use

- Porting invoices, payouts, tax or fee calculations, statements, CSV exports, dashboards or printed tables.
- Replacing Python `Decimal`, Java `BigDecimal`, PHP `number_format`, `Intl.NumberFormat` or a template filter.
- A total differs by one cent, or only negative and very small amounts look different.

## Inspect the original

- Find the type: binary float, decimal type or integer cents. If it is a float, the port must repeat the same additions in the same order.
- Find every rounding step and its mode. Per line and then summed is not the same as summed and then rounded.
- Find how halves go: `Decimal.quantize` takes them to even by default, `BigDecimal` with `HALF_UP` and PHP `round` go away from zero.
- Find the locale: from a setting, the user, or the machine the job runs on? Spaces in formatted numbers may be U+00A0 or U+202F.
- Check order and shape: the order of groups and ties, columns, empty groups, the final newline, a byte order mark for Excel.

## Go traps and fixes

1. **Money in `float64`.** Go has no decimal type in its standard library. Keep integer minor units (`int64`) and name the rounding rule; use `math/big.Rat` when rates have many digits. `big.Rat.FloatString` takes halves away from zero, so it only fits an original that does the same.

```go
// divRound divides and rounds halves away from zero, or to even when halfEven is set. d must be positive.
func divRound(n, d int64, halfEven bool) int64 {
	q, r := n/d, n%d
	up := int64(1)
	if n < 0 {
		r, up = -r, -1
	}
	// r > d-r is 2*r > d without the overflow.
	if r > d-r || r == d-r && (!halfEven || q%2 != 0) {
		q += up
	}
	return q
}
```

2. **Formatting with `/` and `%`.** `fmt.Sprintf("%d.%02d", c/100, c%100)` prints `0.-5` for minus five cents. Take the sign off first, then group the digits:

```go
// formatCents prints 123456 as "1,234.56" (group ",", point ".") or "1.234,56" (group ".", point ",").
func formatCents(cents int64, group, point string) string {
	sign, abs := "", uint64(cents)
	if cents < 0 {
		sign, abs = "-", -abs // two's complement, right for math.MinInt64 too
	}
	whole := strconv.FormatUint(abs/100, 10)
	var b strings.Builder
	for i, digit := range whole {
		if i > 0 && (len(whole)-i)%3 == 0 {
			b.WriteString(group)
		}
		b.WriteRune(digit)
	}
	return fmt.Sprintf("%s%s%s%02d", sign, b.String(), point, abs%100)
}
```

3. **Assuming one grouping rule.** Indian English writes `12,34,567`, Spanish leaves `1234` alone, and French puts U+202F between groups. Record the locales you serve and copy their output; do not derive it from the English one.
4. **`encoding/csv` is not Python's `csv`.** Go ends rows with `\n`, Python's default writer with `\r\n`: set `UseCRLF`. The two also quote different fields, a leading space for one. Compare bytes, not parsed rows.
5. **Totals built by ranging over a map.** Rows come out in another order on every run, and a float total changes in its last digit with them. Keep the order of the groups in a slice.
6. **`-0.00`.** A small negative float formats as `-0.00` in Go and Python, and as `0.00` in PHP 8. Decide it from the recording.

## Prove it with go-anything

```sh
go-anything record ./go/invoice-go --inputs amounts.jsonl --pin-clock
go-anything diff ./go/invoice-go
go-anything app record . --inputs reports.jsonl --no-traps -- python3 report.py
go-anything app replay . --build ./go/app/app
go-anything gate ./go/invoice-go
```

Put halves in both directions into `amounts.jsonl` (`0.125`, `2.345`, `-2.345`), one cent, zero, an amount with two group separators, and a split that does not come out even. Do not use `--float-tolerance` on money: it hides exactly the cent you are looking for.

## Checklist

- [ ] Amounts are integers or exact rationals from input to output; no `float64` in between unless the original has one.
- [ ] Every rounding step is where the original has it, with the same rule for halves, tried with negative amounts.
- [ ] Parts add up to the printed total in the same cases as in the original, and not in more.
- [ ] Digit grouping, sign, currency position and the kind of space match for every locale you serve.
- [ ] Column order, row order, quoting, line ends and the byte order mark match byte for byte.

## Does not cover

- Large integers in JSON: see [verify-json-ids](../verify-json-ids/SKILL.md).
- Reports that run on a calendar: see [port-scheduled-jobs](../port-scheduled-jobs/SKILL.md).
- Queries behind the report, their order and their nulls: see [port-database-layer](../port-database-layer/SKILL.md).
