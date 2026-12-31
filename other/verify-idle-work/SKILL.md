---
name: verify-idle-work
description: Find and remove the work a Go port does while nothing happens - busy selects, polling tickers, extra timer wakeups and goroutines that never end. Use when a ported daemon, desktop app, editor extension or library uses CPU or battery at rest, or flushes at different times than the original.
---

# Verify Idle Work (Timers, Polling, Wakeups, Goroutines)

An event loop sleeps when it has nothing to do. A port made of goroutines sleeps only where every goroutine is blocked, and one `select` that is always ready keeps a core busy for ever. No recorded case shows it: the answers are all correct.

## When to use

- Porting a watcher, daemon, tray app, language server or anything that stays open for hours.
- The port uses CPU, wakes the machine or keeps a laptop's fan on while the original is silent.
- Batches are flushed too early, too late, or empty.

## Inspect the original

- List its timers: `setInterval`, `setTimeout`, `loop.call_later`, `Timer`. Which run always, and which are armed only when there is work?
- Find what re-arms a delay: does a new event start the wait again (debounce), or does the first event fix the time (throttle)?
- Find timers that do not keep the process alive (`unref()`, daemon threads) and what ends the others.
- Note what the original does with an empty batch: nothing, or a call with no items?
- Measure it at rest for a minute before you start, so there is a number to compare with.

## Go traps and fixes

1. **A closed channel is always ready.** `case v := <-ch` on a closed channel returns the zero value at once, every time, so a `select` in a loop spins at 100% CPU and delivers empty values. Read the second result and set the variable to `nil`: a nil channel is never ready.

```go
func mergeStreams(a, b <-chan string, emit func(string)) {
	for a != nil || b != nil {
		select {
		case v, ok := <-a:
			if !ok {
				a = nil // never ready again
				continue
			}
			emit(v)
		case v, ok := <-b:
			if !ok {
				b = nil
				continue
			}
			emit(v)
		}
	}
}
```

2. **`time.NewTicker` in place of a delay that was armed on demand.** It wakes the process at every tick, calls the flush with nothing in it, and flushes at the ticker's phase instead of a fixed time after the first item. Arm a timer when the first item arrives and leave the channel nil while nothing is waiting.

```go
func batchByDelay(in <-chan string, delay time.Duration, flush func([]string)) {
	var pending []string
	var due <-chan time.Time // nil, so never ready, while nothing is pending
	for {
		select {
		case item, ok := <-in:
			if !ok {
				if len(pending) > 0 {
					flush(pending)
				}
				return
			}
			pending = append(pending, item)
			if due == nil {
				due = time.After(delay)
			}
		case <-due:
			flush(pending)
			pending, due = nil, nil
		}
	}
}
```

3. **`select` with a `default` that does nothing is a busy loop.** `default` is for "try once and go on". To wait, leave it out; to wait with a limit, add a timer case.
4. **A goroutine started in `init` runs in every process that loads the library.** A port is loaded into the original's process, so a ticker there costs idle CPU to callers who never use it. Start it on first use and give it a way to stop.

## Prove it with go-anything

Record the results as always, then count wakeups with `testing/synctest`, where an idle hour takes no real time (Go 1.25), and look at the running program with the system's own monitor (`top`, `powermetrics`, `perf stat`):

```sh
go-anything record ./go/watcher-go --pin-clock --inputs events.jsonl
go-anything diff ./go/watcher-go
go-anything bench ./go/watcher-go
go-anything gate ./go/watcher-go
go test -race ./...
```

## Checklist

- [ ] Every channel read in a loop checks `ok`, and a closed channel is set to nil.
- [ ] Every ticker has a reason: something must happen at that rate even with no input.
- [ ] A batch is flushed the same time after its first item as in the original, and an empty batch is not flushed.
- [ ] `runtime.NumGoroutine()` returns to its starting value after the work is done.
- [ ] CPU at rest was measured on both programs for the same minute, and both numbers are written down.

## Does not cover

- Jobs at a time of day: see [port-scheduled-jobs](../port-scheduled-jobs/SKILL.md).
- Races and late results: see [verify-concurrency](../verify-concurrency/SKILL.md).
- Speed under load: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
