---
name: follow-the-original
description: Keep a Go port right while the original keeps changing - notice the change, tell it apart from a port regression, record again and port only what moved. Use after pulling upstream commits, when gate calls a recording stale, or to run a drift check in CI between the port and the switch.
---

# Follow the Original (Upstream Changes and Stale Recordings)

Between the first recording and the switch, the original gets bug fixes, new flags and new defaults. A recording made before such a change still matches the port, and both are wrong. The port has to follow until the original is gone.

## When to use

- You merged or pulled commits that touch files with a port.
- `gate` or `map` says that a recording is stale or that the original changed.
- A port is finished but not switched on yet, or it is on and the original is kept as the way back.

## Inspect the original

- Read the diff of the original since the recording was made, before you look at any failing case.
- Sort each change: behaviour (port it), refactoring (record again, expect no difference), or something the port left in the original.
- Check what changed without a source change: a dependency version, the runtime's version, a time zone database, a config file.
- Check whether the docs show new examples or flags that no case records.

## Go traps and fixes

1. **Fixing the port when the original moved.** Decide which side changed first. `app drift` replays both sides against the same cases and names one of these:

| Original still matches | Port still matches | What happened | Do |
| --- | --- | --- | --- |
| yes | no | port regression | fix the port, leave the recording |
| no | yes | the original changed, the port is still old | record again, then port the change |
| no | no | both differ | record again first; what still fails is the port's own |

2. **Recording again without looking.** A new recording accepts whatever the original does now, also a bug someone merged yesterday. Compare the two recordings by input, not by line: generated and added cases move the lines.

```go
// answersByInput splits each line of a cases.jsonl into what went in and what came out.
// RawMessage keeps every digit: decoding to any would round integers above 2^53.
func answersByInput(r io.Reader) (map[string]string, error) {
	out := map[string]string{}
	for dec := json.NewDecoder(r); ; {
		var answer map[string]json.RawMessage
		if err := dec.Decode(&answer); err == io.EOF {
			return out, nil
		} else if err != nil {
			return nil, err
		}
		input := map[string]json.RawMessage{}
		for _, key := range []string{"fn", "args", "kwargs", "class", "ctor", "calls"} {
			if v, ok := answer[key]; ok {
				input[key] = v
				delete(answer, key)
			}
		}
		in, _ := json.Marshal(input) // cannot fail: both hold JSON that was just decoded
		got, _ := json.Marshal(answer)
		out[string(in)] = string(got)
	}
}

// changedAnswers returns the inputs that both recordings hold with a different answer.
func changedAnswers(before, after map[string]string) []string {
	var changed []string
	for input, answer := range before {
		if now, ok := after[input]; ok && now != answer {
			changed = append(changed, input)
		}
	}
	slices.Sort(changed)
	return changed
}
```

3. **Mixing the upstream change with your own work.** One commit for the new recording, one for the port of the change. Then a reviewer sees what upstream did and what you did about it.
4. **Checking only when someone remembers.** Run the check on a schedule and on every pull request that touches the original.

## Prove it with go-anything

```sh
go-anything map . --check                    # exits 1 when a unit's recording is outdated
git show HEAD:go/price-go/cases.jsonl > /tmp/before.jsonl
go-anything record ./go/price-go --inputs ./go/price-go/limits.jsonl
go-anything diff ./go/price-go               # what fails now is what changed upstream
go-anything gate ./go/price-go
go-anything app drift . --build ./go/app/app # whole app: both sides, plus examples nobody recorded
```

`app drift` writes `go/app-cases/drift-report.md` and exits 1 on any change, so it can fail a CI job. For one unit, `drift` asks the original every recorded input again, and so also finds a new package or runtime version that changed an answer.

## Checklist

- [ ] `go-anything map . --check` passes on the commit that ships.
- [ ] Every changed answer was read and has an upstream commit that explains it.
- [ ] The new recording is not smaller than the last one, and no case was edited by hand.
- [ ] New flags, routes and examples of the original have cases, or are listed as not ported.
- [ ] The drift check runs in CI until the original is deleted, not only until the switch.

## Does not cover

- Finding the cause of a port regression: see [fix-mismatches](../fix-mismatches/SKILL.md).
- The review before the cut-over: see [review-migration](../review-migration/SKILL.md).
