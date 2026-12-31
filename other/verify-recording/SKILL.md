---
name: verify-recording
description: Find out what a go-anything recording does not cover - missing boundaries, arguments that never change, functions that only threw, wrong ports it would accept - and add the inputs that close the gaps. Use after record, before trusting a green diff or gate, and whenever a bug got past them.
---

# Verify the Recording (What a Green Diff Did Not Check)

"2416/2416 cases match" says that the port agrees with the original on the inputs that ran. It does not say that those inputs reach the interesting lines. Generated inputs come from the types, so a text format, a valid order or a real customer record is something only you can supply.

## When to use

- After the first `record` of a unit, before you write or trust the port.
- When `cases` warns that a function threw on most of its inputs.
- When a bug reached production although `gate` had passed.

## Inspect the original

- List every constant it compares with (`>= 18`, `== ""`, `len > 255`) and every value just beside it.
- List the text formats it parses, and find real examples: fixtures, logs, the README, the test suite.
- List each place where it fails on purpose. Every one needs an input that gets there.
- Look for combinations that matter together: a discount and a currency, a start after an end.

## Go traps and fixes

1. **Counting cases instead of reading them.** `cases --stats` says how many calls threw and which kinds each argument had. A function that threw on 73% of its cases was mostly tested on its error paths.
2. **Leaving out the value on the limit.** A port with `>` for `>=` passes until some case sits exactly on the limit. `record` tries the constants it can read in a comparison, and `coverage` names those no case hits. A limit that comes from a table, a setting or a sum is yours to add, with its two neighbours:

```go
// InputLine is one line of a record --inputs file.
type InputLine struct {
	Fn   string `json:"fn"`
	Args []any  `json:"args"` // never nil: "args" must be an array, also for no arguments
}

// boundaryCases writes a call just under, on and just over every limit of a one-argument function.
func boundaryCases(w io.Writer, fn string, limits ...int64) error {
	enc := json.NewEncoder(w)
	for _, limit := range limits {
		for _, v := range []int64{limit - 1, limit, limit + 1} {
			if err := enc.Encode(InputLine{Fn: fn, Args: []any{v}}); err != nil {
				return err
			}
		}
	}
	return nil
}
```

3. **Reading a survivor as noise.** `mutate` plants small mistakes in a copy of the port and replays the recording. A mutant that survives is a wrong port that your recording would have accepted. Add the input that tells the two apart, or write down why they are equal.
4. **Trusting a run that tested nothing.** Read the counts first: `0 of 326 candidates tested` followed by `Stopped early: timeout reached` is not a pass, whatever the exit code. Raise `--timeout`.
5. **Adding only what the port already gets right.** Inputs written while you look at the port repeat its assumptions. Take them from the original's tests (`--from-tests`) and from real data, with personal data removed first: the recording is a file people commit.

## Prove it with go-anything

```sh
go-anything cases ./go/price-go --stats                       # what ran, what threw, which kinds
go-anything coverage ./go/price-go                            # constants no case hits, arguments that never change
go-anything coverage ./go/price-go --interval price:0:0:100   # how one argument falls inside a range
go-anything record ./go/price-go --inputs limits.jsonl --from-tests -- pytest -q
go-anything build ./go/price-go
go-anything diff ./go/price-go
go-anything mutate ./go/price-go --limit 40 --timeout 600
go-anything fuzz ./go/price-go --seed 11 --cases 500 --keep
```

Pass `--inputs` on every recording: the next one without it drops those cases. On this repository's `demo/py-textkit` that took the unit from 2427 cases to 350, and from all 59 lines of the original to 38. `mutate --hunt` also looks for the input that kills a survivor.

## Checklist

- [ ] No function is recorded only by calls that threw, unless failing is all it does.
- [ ] `coverage` lists no untested constant, or each one left has a reason.
- [ ] Every place where the original fails on purpose has a recorded case that reaches it.
- [ ] Real inputs are in the recording, and nothing in them identifies a person or opens an account.
- [ ] `mutate` tested the number of candidates you asked for, and every survivor was killed or explained.
- [ ] The files given to `--inputs` are committed next to the module, not only their result.

## Does not cover

- Fixing what the new cases find: see [fix-mismatches](../fix-mismatches/SKILL.md).
- A recording that is out of date: see [follow-the-original](../follow-the-original/SKILL.md).
- Real traffic as a source of cases: see [shadow-before-switch](../shadow-before-switch/SKILL.md).
