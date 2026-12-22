---
name: verify-benchmarks
description: Measure real end-to-end speedup of a Go port including bridge overhead while avoiding dead-code elimination, microbenchmark illusions and stale results. Use before reporting speedups or deciding whether a unit is worth porting.
---

# Verify Benchmarks (Real Speedup, Not Microbenchmark Illusions)

A Go port only speeds up an application if it beats the original **through the real boundary callers use** (ctypes/koffi/HTTP/CLI), on realistic inputs, and on CPU-bound work rather than I/O wait.

## When to use

- Deciding which unit to port next using `go-anything profile`.
- Measuring whether a Go port actually improved latency or throughput via `go-anything bench`.
- Reviewing claimed speedup numbers in a PR or `report/REPORT.md`.

## Inspect the original

- Profile a real production-like workload first; never guess what is hot.
- Check whether time is spent in CPU (parsing, hashing, compression, scoring) vs waiting (network sockets, DB queries, sleeps, child processes) or already-compiled C/NumPy/Cython loops.
- Check input sizes: a 10-byte micro-input measures bridge call overhead, not algorithmic throughput.
- Check whether `bench.json` in `.go-anything/` is newer than the latest edit to `port/port.go`.

## Go traps and fixes

1. **Compiler dead-code elimination fakes infinite speedup.** If a Go `Benchmark*` discards the return value, the compiler can optimize the entire call away. Assign the result to a package-level sink variable and use `b.ReportAllocs()`.

```go
var benchSink int

func runAllocBench(b *testing.B, input string, parse func(string) int) {
	b.ReportAllocs()
	var total int
	for b.Loop() {
		total += parse(input)
	}
	benchSink = total
}
```

2. **Benchmarking only inside Go hides cgo/JSON bridge cost.** A Go function that takes 50 ns in `go test -bench` can be slower than Python if callers invoke it 100,000 times across `ctypes` + JSON instead of batching. Always verify with `go-anything bench`, which times the real wrapper end to end.
3. **Too-short measurements amplify noise.** Runs under 100 ms are dominated by startup, JIT warmup, or timer granularity. Use `--min-ms` so each function runs long enough to stabilize.

## Prove it with go-anything

Profile first, then benchmark through the bridge, then generate the report card (which refuses stale benchmark data):

```sh
go-anything profile . -- python3 workload.py
go-anything bench ./go/parser-go --min-ms 500
go-anything report ./go/parser-go
go-anything gate ./go/parser-go
```

## Checklist

- [ ] `go-anything profile` ran for >= 100 ms and showed the ported function taking > 5% CPU time.
- [ ] `go-anything bench` measured both original and Go port through the actual bridge, with `--min-ms >= 200`.
- [ ] Go `Benchmark*` functions assign results to a sink and enable `b.ReportAllocs()`.
- [ ] `go-anything report` shows a fresh speedup (not "not measured" from stale `.go-anything/bench.json`).
- [ ] The port is confirmed running (not falling back to the original) during the benchmark.

## Does not cover

- Proving the Go port ran without falling back: see [verify-fallback](../verify-fallback/SKILL.md).
- Batching tight Python loops across cgo: see [port-python-extension](../port-python-extension/SKILL.md).
- Race detection and concurrent load contention: see [verify-concurrency](../verify-concurrency/SKILL.md).
