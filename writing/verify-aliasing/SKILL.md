---
name: verify-aliasing
description: Find slices, maps and buffers that two parts of a Go port share by accident, copies where the original shared on purpose, and C memory that is used after it was freed. Use when a port keeps, returns or changes lists, objects or buffers, or when a value changes after the call that produced it.
---

# Verify Aliasing (Who Owns This Memory?)

Python, JavaScript and Ruby share every list and object, and copy only when the code says so. Go copies structs and shares the arrays behind slices, and `append` does either one depending on spare capacity. A port can therefore be wrong in both directions: it changes something the original left alone, or it changes a copy where the caller expected its own list to change.

## When to use

- The original sorts, splices, appends to or edits an argument, and callers rely on it.
- A class returns or stores a list, map or buffer that someone else can still change.
- Results are right when checked at once and wrong when checked at the end of the run.

## Inspect the original

- For every argument: is it changed in place (`list.sort()`, `arr.splice`, `d.update`, `+=` on a Python list)? Does a caller read it afterwards?
- For every stored value: does the constructor keep the caller's list, or a copy (`list(x)`, `[...x]`, `dup`)?
- For every returned value: is it internal state? Two calls that return the same list are one list in the original.
- For recursion and backtracking: where is the current path copied into the results?
- For native code: who frees the memory, and until when may it be read?

## Go traps and fixes

1. **`append` to a part of a slice overwrites the rest of it.** `head := all[:2]` still has the capacity of `all`, so `append(head, x)` writes over `all[2]`. Cap the slice with a third index, or copy it, before you append, store or return it.
2. **`for _, item := range items` changes a copy.** The loop over objects that worked in the original changes nothing in Go. Index into the slice.
3. **Handing out internal state, or keeping the caller's.** Copy on the way in and on the way out where the original copies. `slices.Clone` and `maps.Clone` copy one level: inner slices are still shared.

```go
type CartLine struct {
	SKU   string
	Cents int64
	Tags  []string
}

// withGift returns lines plus one more. The third index leaves no spare capacity,
// so append must copy instead of writing over what follows in the caller's array.
func withGift(lines []CartLine, gift CartLine) []CartLine {
	return append(lines[:len(lines):len(lines)], gift)
}

// discount changes the caller's lines, as the original does with its objects.
func discount(lines []CartLine, percent int64) {
	for i := range lines {
		lines[i].Cents -= lines[i].Cents * percent / 100
	}
}

// snapshot shares nothing with lines, not even the tags.
func snapshot(lines []CartLine) []CartLine {
	out := slices.Clone(lines)
	for i := range out {
		out[i].Tags = slices.Clone(out[i].Tags)
	}
	return out
}
```

4. **A view of C memory outlives the memory.** `unsafe.Slice` over a C pointer copies nothing: after `free`, or when the library reuses its buffer, the Go slice shows something else. Copy inside the call (`C.GoBytes` does), and never let C keep a Go pointer. This belongs in a bridge you write by hand: `gate` refuses cgo and `unsafe` in `port/`.

```go
// copyFromC copies n bytes that C owns. Call it before the library may free or reuse them.
func copyFromC(p *byte, n int) []byte {
	return bytes.Clone(unsafe.Slice(p, n))
}
```

5. **A default argument that remembers.** `def add(x, acc=[])` keeps one list for the life of the process. If callers depend on it, the port needs a package variable with a lock; if they do not, ask before you port the bug.

## Prove it with go-anything

`record` saves the arguments after the call when they changed, so an in-place change is compared like a result. Take the parameter by pointer in `port.go`, run `refresh`, and the change is written back into the caller's object. For state inside a class, record scenarios that look at an earlier result again after a later call:

```sh
go-anything record ./go/cart-go --inputs scenarios.jsonl
go-anything refresh ./go/cart-go
go-anything diff ./go/cart-go
go-anything explore ./go/cart-go
go-anything explain slice-aliasing
go test -race ./...
```

## Checklist

- [ ] Every argument the original changes in place is changed for the caller, and no other argument is.
- [ ] No `append` runs on a sub-slice without a capped third index or a copy.
- [ ] Constructors and getters copy exactly where the original copies, inner slices and maps included.
- [ ] Results saved from a loop or a recursion are copied at the moment they are saved.
- [ ] Bytes from C are copied before the call that owns them returns.

## Does not cover

- Races on memory that is shared on purpose: see [verify-concurrency](../verify-concurrency/SKILL.md).
- Buffers kept alive by a small slice of them: see [verify-stream-memory](../verify-stream-memory/SKILL.md).
