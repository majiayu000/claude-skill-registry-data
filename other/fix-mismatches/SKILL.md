---
name: fix-mismatches
description: Turn a red go-anything diff into a fixed port - read the grouped differences, shrink one case to its cause, fix the rule that produced it and re-check, without copying recorded answers or loosening the comparison. Use when diff, fuzz or gate reports mismatching cases.
---

# Fix Mismatches (From a Red Diff to the Cause)

A mismatch is a question about the original that you have not answered yet. One wrong rule usually shows up as hundreds of failing cases, so count the distinct differences and not the failures. With two wrong lines planted in the port of `demo/py-textkit`, `diff` reported 123 failing cases and 2 distinct differences: 119 cases of an error message, and 4 of a wrong title.

## When to use

- `diff`, `fuzz` or `gate` reports cases that do not match.
- Several attempts changed the port and the count of matching cases did not move.
- Someone suggests a tolerance, an ignored key order or a special case for one input.

## Inspect the original

- Read the source line that produced the expected value before you touch the port. The recording says what, the source says why.
- Check that the recording is fresh. When the original changed after it, the mismatch may be news from upstream and not a bug.
- Run the original on the failing input and on its neighbours: one character less, one more, the other sign.
- Check whether the original gives the same answer twice. A clock, a random number or a set order needs `--pin-clock` or a rule, not a fix.

## Go traps and fixes

1. **Fixing cases instead of groups.** `diff` groups failures by function, place and kind. Take one group, fix its cause, run `diff` again; the largest is quickest to shrink, not always the one that matters. The words in the output are the first clue:

| `diff` says | Look first at |
| --- | --- |
| `key order` | a `range` over a Go map; keep the keys in a slice |
| `missing key`, `extra key` | `omitempty`, a nil pointer, `undefined` left out by the original |
| `type` | `null` against `[]` (a nil slice), text against a number |
| `value` | a number: `3` against `3.0`, rounding, order of additions; text: the character it points at |
| `length` | a list with one item too many: an empty last field, a filter, a loop bound |
| `error class` | the wrong error came first: the original checks its arguments in an order |
| `return vs throw` | a check that is missing, or one that the original does not have |
| `arguments after the call` | the original changed it in place, the port changed a copy |

2. **Guessing from a long input.** Shrink it first. The smallest input that still differs names the cause in most cases:

```go
// shrink drops characters from a failing input for as long as it still fails.
func shrink(input string, fails func(string) bool) string {
	cur := []rune(input)
	for size := max(len(cur)/2, 1); size > 0; {
		removed := false
		for i := 0; i+size <= len(cur); {
			// Concat copies. append(cur[:i], ...) would overwrite cur while it is still needed.
			shorter := slices.Concat(cur[:i], cur[i+size:])
			if fails(string(shorter)) {
				cur, removed = shorter, true
			} else {
				i += size
			}
		}
		if !removed {
			size /= 2
		}
	}
	return string(cur)
}
```

3. **Pasting the recorded answer.** `if s == "ﬁ" { return 2 }` makes one case green and says nothing about the next ligature. `gate` looks for recorded answers in the port and refuses them, and its held-out inputs find the rest. Write the rule: if you cannot put it in one sentence without naming the input, you have not found it yet.
4. **Loosening the check.** A float tolerance, `--ignore-key-order`, a line in `known-diffs.jsonl` or in `known-failures.txt` changes what "matches" means. Only the user decides that, after seeing the group it hides.
5. **Going round in circles.** After three changes that gain nothing `diff` calls the port stalled. Stop editing, go back to the source and read the whole function, not the line.

## Prove it with go-anything

```sh
go-anything diff ./go/text-go                      # groups, largest first, each with an id
go-anything diff ./go/text-go --group 3fa1c07b --show 20
go-anything explain float-formatting
go-anything build ./go/text-go
go-anything diff ./go/text-go
go-anything fuzz ./go/text-go --keep               # neighbours of the bug you just fixed
go-anything gate ./go/text-go
```

Use `diff --redact` when the inputs are real data and the output leaves your machine.

## Checklist

- [ ] The recording is fresh and the original answers the failing input the same way twice.
- [ ] The cause is one sentence about the original, with the source line that proves it.
- [ ] The shrunk input is a test in `port/port_test.go`, next to two neighbours that must not change.
- [ ] No branch in the port names a recorded input or returns a recorded answer.
- [ ] No tolerance, ignored order or known failure was added without the user's yes.
- [ ] `go-anything diff`, `fuzz` and `gate` pass after the last change, not only the group you worked on.

## Does not cover

- The per-language list of usual causes: see [review-language-pitfalls](../review-language-pitfalls/SKILL.md).
- Mismatches because the original moved on: see [follow-the-original](../follow-the-original/SKILL.md).
- Inputs the recording never had: see [verify-recording](../verify-recording/SKILL.md).
