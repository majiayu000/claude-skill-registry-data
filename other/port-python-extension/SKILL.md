---
name: port-python-extension
description: Port a hot Python module or C/Cython extension behind a Go cgo shared library loaded via ctypes using go-anything bridge. Use when speeding up CPU-bound Python units while keeping existing Python callers unchanged.
---

# Port a Python Extension or Hot Module to Go

`go-anything bridge --lang python` generates a Go cgo shared library (`-buildmode=c-shared`) and a `ctypes` wrapper so existing Python callers keep the same function names, defaults, and exceptions. Profile first so you port real CPU work, not wait time or per-item FFI overhead.

## When to use

- Replacing a hot Python compute module, parser, or Cython extension with a Go shared library.
- Batching tight Python loops across the cgo boundary so FFI overhead does not erase Go's speedup.
- Preserving Python exception types, `None`, negative zero, NaN, and mutated list/dict arguments.

## Inspect the original

- Profile a real workload first to confirm the target consumes significant CPU time (not sleep, sockets, or already-compiled NumPy/Cython loops).
- Inspect every public function signature: positional/keyword defaults, `*args`/`**kwargs`, return types, and custom exception classes.
- Check whether any function mutates caller-owned lists or dicts in place.
- Check numeric edge cases: Python `int` has arbitrary precision, `//` is floor division (different from Go's `/` for negatives), and `%` takes the sign of the divisor.

## Go traps and fixes

1. **Floor division and modulo on negative integers differ between Python and Go.** Go truncates toward zero (`-7 / 3 == -2`, `-7 % 3 == -1`), while Python floors toward `-Inf` (`-7 // 3 == -3`, `-7 % 3 == 2`).

```go
func pyFloorDivMod(a, b int64) (q, r int64, err error) {
	if b == 0 {
		return 0, 0, errors.New("ZeroDivisionError: integer division or modulo by zero")
	}
	q = a / b
	r = a % b
	if r != 0 && (r < 0) != (b < 0) {
		q--
		r += b
	}
	return q, r, nil
}
```

2. **Crossing the cgo boundary inside a tight loop kills speedup.** Calling a small Go function 100,000 times from Python pays ctypes + JSON marshaling 100,000 times. Use `--batch func:param` in `bridge` or process slices in one Go call.

```go
func scoreBatch(items []string, fn func(string) float64) []float64 {
	out := make([]float64, len(items))
	for i, s := range items {
		out[i] = fn(s)
	}
	return out
}
```

3. **Python `float` NaN and `-0.0` equality.** In Go `math.NaN() != math.NaN()`; check `math.IsNaN` explicitly and preserve `-0.0` via `math.Signbit` when the original distinguishes them.

## Prove it with go-anything

```sh
go-anything profile --lang python . -- python3 bench.py
go-anything bridge --lang python --batch score:item . pkg/scoring.py
go-anything record ./go/scoring-go --from-tests -- pytest
go-anything build ./go/scoring-go
go-anything diff ./go/scoring-go
go-anything bench ./go/scoring-go
go-anything gate ./go/scoring-go
```

## Checklist

- [ ] `go-anything profile --lang python` confirms the unit is CPU-bound (>5% of a run >= 100 ms).
- [ ] Negative integer division (`//`, `%`), `None`, `NaN`, and in-place mutations match Python.
- [ ] Hot loops are batched so callers do not pay per-item FFI overhead.
- [ ] `go-anything diff` and `go-anything gate` pass with zero mismatches.
- [ ] `go-anything bench` measures a real speedup including the ctypes bridge.

## Does not cover

- Detecting silent fallback when the shared library fails to load: see [verify-fallback](../verify-fallback/SKILL.md).
- Designing trustworthy benchmark harnesses: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
- Large integers overflowing `int64` over JSON: see [verify-json-ids](../verify-json-ids/SKILL.md).
