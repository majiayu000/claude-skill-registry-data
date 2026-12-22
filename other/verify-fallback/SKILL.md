---
name: verify-fallback
description: Prove that the Go port actually executed instead of silently falling back to the original runtime via enable fallback, front-door proxying or environment overrides. Use before claiming a port is live, faster or ready for lift.
---

# Verify Fallback (Did the Go Port Really Run?)

An enabled port or front door defaults to falling back to the original when a shared library cannot load or a route is not wired. That safety net keeps production alive, but it also means green tests can pass while 100% of calls still run in the original runtime.

## When to use

- After running `go-anything enable` or `go-anything app wire` to confirm the Go code actually executed.
- When benchmarks show suspiciously identical timings (1.0x) between original and port.
- Before running `go-anything app lift`, when fallback rate must be 0% and `obligations fallbacks` must be empty.

## Inspect the original

- Check environment variables that force fallback: `GO_ANYTHING_MODE=old`, `GO_ANYTHING_MODE=shadow`, or `GO_ANYTHING_UNIT_<NAME>=original`.
- Check the generated wrapper (`python/<name>/__init__.py` or `index.cjs`) and `go/app` front-door router for fallback paths and shared-library paths (`build/*.so`, `build/*.dylib`).
- Check `go/obligations-fallbacks.jsonl` for requests or subcommands that the front door still handed back to the original.
- Check whether a missing native library, wrong architecture (`arm64` vs `amd64`), or stale build caused silent fallback.

## Go traps and fixes

1. **Silent fallback hides load errors unless `GO_ANYTHING_MODE=new` is tested.** Under default mode, a broken shared library falls back to the original and tests still pass. Always run your test suite once with `GO_ANYTHING_MODE=new` so any load failure aborts loudly.
2. **Untracked fallback counters in custom wrappers or front-door proxies.** Count Go-handled vs fallback-handled calls explicitly and fail verification when fallback is non-zero.

```go
type DispatchStats struct {
	PortCalls     atomic.Int64
	FallbackCalls atomic.Int64
}

func (s *DispatchStats) Dispatch(usePort bool, portFn, origFn func() error) error {
	if usePort {
		s.PortCalls.Add(1)
		return portFn()
	}
	s.FallbackCalls.Add(1)
	return origFn()
}

func (s *DispatchStats) FallbackRate() float64 {
	p := s.PortCalls.Load()
	f := s.FallbackCalls.Load()
	if p+f == 0 {
		return 0
	}
	return float64(f) / float64(p+f)
}
```

## Prove it with go-anything

Check unit diffs, shadow counters, front-door replay fallback rate, and the fallback journal:

```sh
go-anything diff ./go/parser-go
go-anything gate ./go/parser-go
go-anything report ./go/parser-go
go-anything app replay . --build ./go/app/app --json
go-anything obligations fallbacks --repo . --write
go-anything obligations --check .
```

Then run the host test suite with `GO_ANYTHING_MODE=new` in the environment to force an error if the Go shared library fails to load:

```sh
GO_ANYTHING_MODE=new pytest
```

## Checklist

- [ ] Host tests pass with `GO_ANYTHING_MODE=new` (no silent fallback on library load failure).
- [ ] No leftover `GO_ANYTHING_MODE=old` or `GO_ANYTHING_UNIT_<NAME>=original` overrides are active.
- [ ] `go-anything app replay --json` reports `0` fallbacks after wiring all commands/routes.
- [ ] `go-anything obligations fallbacks` reports zero uncovered fallback entries and `obligations --check` exits 0.
- [ ] `go-anything report` shows the port enabled with 0% fallback rate.

## Does not cover

- Measuring honest speedup once Go is confirmed running: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
- Full pre-merge migration audit: see [review-migration](../review-migration/SKILL.md).
