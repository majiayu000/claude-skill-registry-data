---
name: verify-concurrency
description: Catch data races, stale out-of-order results and leaked goroutines on context cancellation when porting single-threaded event loops or threaded code to Go goroutines. Use whenever a Go port introduces concurrency, shared caches or async pipelines.
---

# Verify Concurrency (Races, Stale Results and Cancellation)

Single-threaded Python/JS code never races on a shared map or overwrites newer state with an older concurrent callback's result. When you introduce goroutines in Go, prove three things: zero races under `-race`, no stale out-of-order writes, and clean exit when `context.Context` cancels.

## When to use

- Porting Node async/Promise flows, Python asyncio/threads, or Java executors to Go goroutines and channels.
- Adding worker pools, concurrent request fan-out, or shared in-memory caches in a Go port.
- Debugging intermittent test flakes, memory growth from leaked goroutines, or out-of-order state updates.

## Inspect the original

- Identify every mutable structure shared across requests or callbacks (caches, counters, registries, open connections).
- Check ordering guarantees: if request #2 finishes before request #1, does the original keep #2's result or let #1 overwrite it?
- Check cancellation and timeout semantics: when a caller disconnects or times out, must in-flight work stop immediately?
- Check bounded parallelism: does the original limit concurrent downstream calls (semaphore/pool) to avoid exhausting sockets or DB connections?

## Go traps and fixes

1. **Stale out-of-order results overwriting newer state.** Protect shared state with a `sync.Mutex` and attach a monotonically increasing sequence number so an older slow response is ignored once a newer one has committed.

```go
type LatestState struct {
	mu    sync.Mutex
	seq   uint64
	value string
}

func (s *LatestState) Apply(seq uint64, val string) bool {
	s.mu.Lock()
	defer s.mu.Unlock()
	if seq <= s.seq {
		return false
	}
	s.seq = seq
	s.value = val
	return true
}

func (s *LatestState) Value() string {
	s.mu.Lock()
	defer s.mu.Unlock()
	return s.value
}
```

2. **Goroutine leak when a caller cancels `ctx` before a worker sends its result.** An unbuffered channel send (`ch <- res`) blocks forever if the caller already returned on `<-ctx.Done()`. Buffer the result channel by 1 or select on `ctx.Done()`.

```go
func fetchWithCancel(ctx context.Context, work func(context.Context) (string, error)) (string, error) {
	type outcome struct {
		val string
		err error
	}
	ch := make(chan outcome, 1)
	go func() {
		v, err := work(ctx)
		ch <- outcome{val: v, err: err}
	}()
	select {
	case <-ctx.Done():
		return "", ctx.Err()
	case out := <-ch:
		return out.val, out.err
	}
}
```

3. **Run `go test -race` and never copy a `sync.Mutex` by value.** Always pass mutex-holding structs by pointer and call `wg.Add(1)` before spawning each goroutine.

## Prove it with go-anything

Explore stateful class transitions, fuzz concurrent edge cases, shadow live traffic, and run the full gate:

```sh
go-anything explore ./go/cache-go
go-anything fuzz ./go/cache-go --cases 500
go-anything app shadow . --build ./go/app/app --requests 100
go-anything gate ./go/cache-go
```

And run Go's race detector directly on the port module:

```sh
go test -race ./...
```

## Checklist

- [ ] `go test -race` passes across concurrent tests with zero data races.
- [ ] Out-of-order completions cannot overwrite newer state (sequence/generation guard).
- [ ] Cancelled contexts never leak goroutines (buffered size-1 channels or `select` on `ctx.Done()`).
- [ ] Worker pools bound parallelism instead of spawning unbounded goroutines per input item.
- [ ] `go-anything explore`, `fuzz`, and `gate` pass cleanly.

## Does not cover

- Queue offset commits and redelivery idempotency: see [port-queue-worker](../port-queue-worker/SKILL.md).
- Cron ticks and DST transitions: see [port-scheduled-jobs](../port-scheduled-jobs/SKILL.md).
- Subprocess cancellation and `WaitDelay`: see [verify-child-processes](../verify-child-processes/SKILL.md).
