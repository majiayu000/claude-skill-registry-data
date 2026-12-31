---
name: decide-what-to-port
description: Decide which functions, modules or services are worth moving to Go, estimate the gain before writing any code, and name the cases where a port is the wrong answer. Use when planning a migration, when someone asks for a rewrite "for speed", or before the first bridge.
---

# Decide What to Port (and When Not To)

A port costs the same whether or not it helps. How much of the run is spent in the function you picked, how many calls would cross into Go, and which libraries the function leans on settle most of the answer before any Go is written.

## When to use

- Someone asks for "a rewrite in Go" and the reason is speed, memory, start-up time or deployment size.
- `analyze` lists more units than there is time for, and you need an order and a place to stop.
- A first port came out slower than the original, and the next choice has to be better.

## Inspect the original

- Write the goal as a number: p95 latency, requests per core, peak memory, start time, image size. Without a number nobody can say that the port missed.
- Profile the real workload, not a micro-benchmark. For speed, a function under 5% of the run is not worth a port.
- Separate computing from waiting. Time spent in a database, an HTTP call, a lock or a sleep stays the same when the caller becomes Go.
- Note what already runs as machine code: NumPy, pandas, `re`, zlib, a numeric loop V8 has compiled. A port only removes the interpreter around it.
- List every import with no Go counterpart. Each one is a second port that nobody counted.
- Read the history of the files. Code that changes every week moves under the port until the switch.

## Go traps and fixes

1. **Quoting the speedup of the function as the speedup of the program.** The rest of the run stays, and every call through the wrapper pays for its arguments and its result. Put the profile and one timed crossing into this before you promise anything:

```go
// PortEstimate holds what a profile of the original and one timed crossing tell you.
type PortEstimate struct {
	Total    time.Duration // the whole workload, waiting included
	Hot      time.Duration // inclusive time of the function you would port
	Calls    int           // how often a caller would cross into Go
	Crossing time.Duration // one call through the wrapper with its real arguments
	Factor   float64       // how much faster the body is in Go; 1 until you have measured it
}

// After predicts the run with the function in Go.
func (e PortEstimate) After() time.Duration {
	body := time.Duration(float64(e.Hot) / e.Factor)
	return e.Total - e.Hot + time.Duration(e.Calls)*e.Crossing + body
}

// Ceiling is the best speedup of the whole run, as if the body took no time at all.
func (e PortEstimate) Ceiling() float64 {
	left := e.Total - e.Hot + time.Duration(e.Calls)*e.Crossing
	return float64(e.Total) / float64(left)
}
```

2. **Cutting at the innermost function.** Two million calls at 4 µs each add 8 s, whatever the body does. Cut at the loop that makes the calls: port the caller as well, or bridge the function with `--batch` so that one crossing carries all the items.
3. **Porting what the original could fix in an hour.** A quadratic loop, a query per row or a regular expression compiled inside a loop is slow in Go too. Fix it in the original first, then profile again: the reason for the port may be gone.
4. **Not saying no.** Leave the code where it is when:
   - the goal is speed and the ceiling is under about 1.3,
   - it is UI code, or glue around a service or a native library,
   - nobody can run the original, so there is nothing to check a port against,
   - it is research code that people edit by hand between runs,
   - no one who will own the result reads Go.

## Prove it with go-anything

```sh
go-anything profile . -- python3 bench.py          # hot functions, waiting time, what is already compiled
go-anything analyze . --whole-app -o plan.md       # units in order, their risks, dependencies, decisions
go-anything deps .                                 # the Go side of every npm or PyPI dependency
go-anything bench ./go/score-go --explain          # after the first port: crossing included, per function
```

Ask the user to approve the plan and the first unit, and take a small one first: its `bench` gives you a measured crossing and a measured factor for the next estimate. The `worth-it` command measures the ceiling of a workload and answers the same question.

## Checklist

- [ ] The goal is one number, measured on the original with the real workload.
- [ ] The chosen function holds enough of the run: `Ceiling()` is above the goal, crossings counted.
- [ ] Waiting time and code that is already compiled are not counted as gain.
- [ ] Every dependency has a Go counterpart, or its cost is in the plan.
- [ ] What stays in the original is written down with its reason.
- [ ] After the first unit, `go-anything bench` replaced the guesses in the estimate.

## Does not cover

- Measuring without fooling yourself: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
- Batching a hot Python function across the bridge: see [port-python-extension](../port-python-extension/SKILL.md).
- Moving traffic once the port is ready: see [shadow-before-switch](../shadow-before-switch/SKILL.md).
