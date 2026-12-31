---
name: verify-stream-memory
description: Check that a Go port of a long-running stream, export, upload or parser stays within a fixed amount of memory - bounded buffers and queues, line limits, no small slice that pins a large one - and prove it with a heap profile. Use when input can be larger than memory or runs for days.
---

# Verify Stream Memory (Flat, Not Just Small)

A port that reads everything first passes every test on a test file. What counts for a stream is not how much memory it takes but whether that depends on the length of the input. Run it on an input ten times as long: the peak should not move.

## When to use

- Porting exports, uploads, log processing, proxies or token streams that the original handles in chunks.
- Memory grows for hours, or the process is killed on the largest customer only.
- A generator, a Node stream or an iterator became `io.ReadAll`, a slice, or a channel without a limit.

## Inspect the original

- Where is the limit: `highWaterMark`, a chunk size, `LIMIT` in a cursor, a maximum line length?
- What happens when the reader is slower than the writer: does the writer wait, does data get dropped, or does memory grow?
- What is kept for the whole run: seen ids, totals per key, an error list? Does it have a bound?
- What does the original use at its peak on the largest real input? Measure it; that number is the budget.

## Go traps and fixes

1. **A queue without an end.** A slice as a queue, or a goroutine per item, moves the whole input into memory when the consumer is slow. A channel with a capacity makes the reader wait. Count what is in flight, so a test can check it:

```go
// LiveBytes counts what is in flight and remembers the highest count.
type LiveBytes struct{ now, peak atomic.Int64 }

func (l *LiveBytes) Add(n int64) {
	now := l.now.Add(n)
	for peak := l.peak.Load(); now > peak && !l.peak.CompareAndSwap(peak, now); {
		peak = l.peak.Load()
	}
}

// pump reads chunks ahead of handle, but never holds more than queue+2 of them.
func pump(ctx context.Context, r io.Reader, size, queue int, live *LiveBytes, handle func([]byte) error) error {
	ctx, cancel := context.WithCancel(ctx)
	defer cancel()
	chunks, readErr := make(chan []byte, queue), make(chan error, 1)
	go func() {
		defer close(chunks)
		for {
			buf := make([]byte, size)
			live.Add(int64(size))
			n, err := io.ReadFull(r, buf)
			select {
			case chunks <- buf[:n]:
			case <-ctx.Done():
				err = ctx.Err()
			}
			if err != nil {
				readErr <- err
				return
			}
		}
	}()
	for chunk := range chunks {
		if len(chunk) > 0 {
			if err := handle(chunk); err != nil {
				return err
			}
		}
		live.Add(-int64(size))
	}
	if err := <-readErr; err != io.EOF && err != io.ErrUnexpectedEOF {
		return err
	}
	return nil
}
```

2. **A small string that holds a large buffer.** `line[:8]` keeps the whole megabyte behind `line` alive. Copy what you store with `strings.Clone` or `bytes.Clone`.

```go
// orderIDs keeps the first eight bytes of every line, and nothing else of it.
func orderIDs(lines iter.Seq[string]) []string {
	var ids []string
	for line := range lines {
		ids = append(ids, strings.Clone(line[:min(8, len(line))]))
	}
	return ids
}
```

3. **`bufio.Scanner` stops, and the loop looks finished.** At a line over 64 KiB `Scan` returns false, as it does at the end of the file. Set the limit with `Buffer`, and always check `Err()` after the loop: `bufio.ErrTooLong` is a truncated import, not the end.
4. **Pools and maps that only grow.** A buffer that once held 50 MB goes back into a `sync.Pool` with 50 MB; do not return large ones. A map does not shrink after `delete`: rotate the seen ids by age or by count.
5. **Reading the wrong number.** Memory seen by the operating system includes what the collector has not returned yet. Judge by the live heap: a heap profile, or `runtime.ReadMemStats` after `runtime.GC()`. `GOMEMLIMIT` makes a leak slower, not smaller.

## Prove it with go-anything

```sh
go-anything app client-check memory > plan.json    # 64, 1024 and 8192 chunks within one budget
go-anything app client-check memory --original original.json --candidate go.json
go-anything diff ./go/export-go
go-anything gate ./go/export-go
go test -run TestExport -memprofile mem.out ./port
go tool pprof -sample_index=inuse_space -top mem.out
```

`diff` and `gate` compare answers, not memory. The evidence is two profiles, one on an input and one on the same input ten times over, with the same `inuse_space`. In a service, take them from `net/http/pprof` an hour apart and compare with `go tool pprof -base first.out second.out`.

## Checklist

- [ ] The peak on a tenfold input is the same, within the size of the buffers.
- [ ] Every channel, queue, cache and set of seen ids has a limit, and it is known what happens at the limit.
- [ ] A slow consumer makes the producer wait, or drops data exactly where the original does.
- [ ] Every `Scanner` loop is followed by a check of `Err()`, tried with a line over the limit.
- [ ] Nothing that is stored is a slice of a buffer that was read.

## Does not cover

- Decoding text across chunks: see [port-streams](../port-streams/SKILL.md).
- Slices that share memory and overwrite each other: see [verify-aliasing](../verify-aliasing/SKILL.md).
- Speed and allocations per call: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
