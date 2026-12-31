---
name: verify-async-writes
description: Port and verify code that writes in the background - order of writes, flush and fsync, backpressure and errors that arrive after the call returned. Use when migrating loggers, journals, exporters, Node write streams or Python writer threads to Go goroutines and bufio.
---

# Verify Async Writes (Order, Flush, fsync, Backpressure, Late Errors)

A background write returns before anything is on the disk. The original's stream object kept the order, told the producer to wait, and reported a full disk later, in an event. In Go each of these is your code, and leaving one out changes nothing until the disk is full or the process is killed.

## When to use

- Porting `fs.createWriteStream`, a logging thread, an append-only journal or an exporter that writes while it computes.
- Lines arrive in a different order, the last lines are missing, or memory grows while a slow disk catches up.
- An export says it succeeded on a full disk.

## Inspect the original

- Find what the caller is told and when: on the call, on `drain`, on `finish`, on `close`? Which one does the success message wait for?
- Find the limit of what may wait in memory (`highWaterMark`, a queue size) and what the producer does when it is reached.
- Find the calls that reach the disk: a flush gives the bytes to the system, only `fsync` survives a power cut. Which does the original promise, and after how many writes?
- Find what happens to writes after the first failed one, and to a write after `end()`.
- Find what an exit does with the bytes that still wait.

## Go traps and fixes

1. **One goroutine per write has no order.** `go func() { f.Write(line) }()` lets the scheduler choose. Use one goroutine that owns the file and a channel in front of it. The channel's size is the backpressure: a full one makes the producer wait, as `drain` did.
2. **The caller reuses its buffer.** `Write(p)` must not keep `p` after it returns; the bytes would change while they wait in the queue. Copy them.
3. **The error comes after the call that caused it.** Keep the first one, give it to the next `Write` and to `Close`, and go on emptying the queue so that no producer waits for ever.

```go
type AsyncWriter struct {
	queue chan []byte
	done  chan struct{}
	mu    sync.Mutex
	err   error
}

// newAsyncWriter writes to w from one goroutine; at most waiting writes are kept in memory.
func newAsyncWriter(w io.Writer, waiting int) *AsyncWriter {
	a := &AsyncWriter{queue: make(chan []byte, waiting), done: make(chan struct{})}
	go func() {
		defer close(a.done)
		buffered := bufio.NewWriter(w)
		for p := range a.queue {
			if a.first(nil) == nil {
				_, err := buffered.Write(p)
				a.first(err)
			}
		}
		a.first(buffered.Flush())
	}()
	return a
}

// first keeps the first error and returns it.
func (a *AsyncWriter) first(err error) error {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.err == nil {
		a.err = err
	}
	return a.err
}

// Write is for one producer, which also calls Close.
func (a *AsyncWriter) Write(p []byte) (int, error) {
	if err := a.first(nil); err != nil {
		return 0, err
	}
	a.queue <- bytes.Clone(p)
	return len(p), nil
}

// Close waits for every write and returns the first error of any of them.
func (a *AsyncWriter) Close() error {
	close(a.queue)
	<-a.done
	return a.first(nil)
}
```

4. **`defer f.Close()` drops the last error.** Some file systems report a failed write only at close. Check `Flush`, then `Sync` where the original promises the disk, then `Close`, and only then print "done".
5. **`os.Exit` and `log.Fatal` skip deferred calls**, so everything that waits is lost. Close the writer first.
6. **`(*os.File).Sync` can cost more than the original's call.** On macOS Go asks the drive itself to write its cache (`F_FULLFSYNC`), which a plain `fsync` in C or Python does not do. Sync as often as the original promises, not after each line.

## Prove it with go-anything

Record the files that the original leaves, including runs where the output cannot be written (a folder in place of the file, a path without permission):

```sh
go-anything app record --fresh out --inputs write-cases.jsonl . -- node export.js
go-anything app replay . --build ./go/app/app
go-anything record ./go/journal-go --messages --inputs journal.jsonl
go-anything diff ./go/journal-go
go-anything gate ./go/journal-go
```

## Checklist

- [ ] The file holds the records in the order they were produced, under `go test -race` too.
- [ ] A failing writer makes the program exit with the original's code, never with 0.
- [ ] A slow disk makes the producer wait; memory stays below the original's limit.
- [ ] The last record is there after a normal exit, an early `return` and SIGTERM.
- [ ] `fsync` is called where the original calls it, and nowhere else.

## Does not cover

- Replacing a whole file in one step: see [verify-file-state](../verify-file-state/SKILL.md).
- Reading streams in chunks: see [port-streams](../port-streams/SKILL.md).
