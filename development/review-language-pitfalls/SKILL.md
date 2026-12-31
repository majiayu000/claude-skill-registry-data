---
name: review-language-pitfalls
description: Check a Go port against the places where the source language and Go share a spelling but not a meaning, listed per language (Python, JavaScript/TypeScript, Ruby, PHP, Java, Kotlin, C#, C, Swift, Rust, PowerShell). Use before writing a port, when reviewing one, or when diff shows a value you cannot explain.
---

# Review Language Pitfalls (Same Spelling, Different Meaning)

Most wrong ports are not wrong algorithms. They are lines that read the same in both languages: `len(s)`, `a % b`, `round(x)`, `x << n`. Read the row of the source language before you write the port, and again when you review it.

## When to use

- Before the first line of `port/port.go`, to know which inputs will separate a right port from a plausible one.
- When you review a port that passes on ASCII, small and positive inputs only.
- When `diff` shows a value that is off by one, off by a sign or in another order.

## Inspect the original

- Mark every division, remainder, rounding, shift and number-to-text conversion.
- Mark every string length, index, slice, case change and regular expression, and find out which unit the language counts in.
- Mark every loop over a map, set or object, and every sort: does the output depend on that order?
- Mark every place where a missing value, an empty value and zero are told apart, or are not.

## Go traps and fixes

1. **Read your row.** Go: `/` and `%` truncate, integers wrap silently, `len` counts bytes, maps have no order, `math.Round` takes halves away from zero.

| Source | What reads the same and is not |
| --- | --- |
| Python | `//` and `%` floor; `round` takes halves to even; `int` never overflows; `len` counts code points; `\d` and `\w` are Unicode; a default `acc=[]` is one list shared by all calls |
| JS / TS | offsets are UTF-16 units; `<<` and `\|` work on 32 bits; `Math.round` takes halves up; `sort()` compares as text; integer-like keys come first in an object; `undefined` is not `null` |
| Ruby | `/` and `%` floor; strings can change in place; a hash keeps insertion order; `nil.to_s` is `""` |
| PHP | integer overflow becomes a float; arrays are copied on assignment and `"1"` becomes the key `1`; `==` converts (`"10" == "1e1"` is true); `strlen` counts bytes |
| Java, Kotlin | `int` is 32 bits, so port it to `int32`; shift counts wrap; offsets are UTF-16 units; dividing by zero throws where Go panics |
| C# | `Math.Round` takes halves to even; `decimal` is not a float; `ToString` and `ToUpper` follow the current culture |
| C | unsigned wraps and signed overflow is undefined; small integers widen before arithmetic; text ends at the first NUL; `qsort` is not stable |
| Swift | overflow stops the program; `count` counts grapheme clusters; dictionary order changes from run to run |
| Rust | overflow panics in debug builds and wraps in release builds; `as` clamps a float that does not fit, and Go's conversion does not |
| PowerShell | `-eq` ignores case; `[int]` rounds halves to even; a one-element result is unrolled to its element |

2. **Keep the source's rule in a small named function.** One place to read, one place to test. For JavaScript:

```go
// jsRound is Math.round: halves go up, so -2.5 gives -2. math.Round gives -3.
func jsRound(x float64) float64 {
	r := math.Floor(x)
	if x-r >= 0.5 {
		r++
	}
	if r == 0 {
		return math.Copysign(0, x) // Math.round(-0.2) is -0
	}
	return r
}

// jsShiftLeft is `x << n`, as in Java: the count wraps at 32. Go would shift every bit out.
func jsShiftLeft(x, n int32) int32 {
	return x << (uint32(n) & 31)
}

// utf16Slice is s.substring(start, end) for start <= end, counted in UTF-16 units.
func utf16Slice(s string, start, end int) string {
	units := utf16.Encode([]rune(s))
	start = min(max(start, 0), len(units))
	end = min(max(end, start), len(units))
	return string(utf16.Decode(units[start:end]))
}
```

3. **Do not port the idiom when the source used a library.** `strings.ToUpper("straße")` keeps the `ß`, Python gives `STRASSE`. Try the odd input in both before you pick a function by its name.

## Prove it with go-anything

```sh
go-anything explain                                # the topics; then one of them:
go-anything explain bytes-vs-runes
go-anything record ./go/text-go --inputs odd-inputs.jsonl
go-anything diff ./go/text-go
go-anything rules . --add "Offsets are UTF-16 units: use utf16Slice, never s[a:b]"
```

Put one line per row above into `odd-inputs.jsonl`: `-7` and `3`, `2.5` and `-2.5`, a string with `é` and `🦀`, two keys that sort differently from how they were inserted.

## Checklist

- [ ] Every division, remainder, rounding and shift was compared with the source's rule, with a negative input.
- [ ] Every offset and length counts what the source counts, tried with a character outside ASCII and one outside the BMP.
- [ ] No output depends on the order of a Go map.
- [ ] Missing, null, empty and zero stay apart where the original tells them apart.
- [ ] A correction the user made is saved with `go-anything rules`, so the next unit keeps it.

## Does not cover

- Shared slices, maps and in-place changes: see [verify-aliasing](../verify-aliasing/SKILL.md).
- Integers above 2^53 in JSON: see [verify-json-ids](../verify-json-ids/SKILL.md).
- Decimal amounts and locale formats: see [port-reports](../port-reports/SKILL.md).
