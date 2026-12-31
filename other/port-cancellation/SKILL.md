---
name: port-cancellation
description: Port timeouts, aborts and client disconnects to Go contexts - what must stop, what must still finish, how a cancel differs from a timeout and who waits for the workers. Use when porting AbortController, asyncio cancellation, CancellationToken or thread interrupts, or when handlers are cut off halfway.
---

# Port Cancellation (What Stops and What Must Finish)

In Go a request's context ends when its client disconnects, and everything that was given the context ends with it. Express, Flask and Rails handlers usually run to their end no matter who is still listening. Pass `r.Context()` everywhere, and the port charges the card but never writes the order.

## When to use

- Porting request handlers, SDK clients or jobs that have timeouts or an abort button.
- Porting `Promise.all`, `asyncio.gather`, task groups, `CancellationToken` or `AbortSignal`.
- Work is done halfway, goroutines pile up, or a shutdown cuts requests off.

## Inspect the original

- For each handler: what still happens after the client closed the connection? Try it: `curl --max-time 1`.
- For each timeout: does it stop the work, or only stop waiting for it? A thread in a Python pool cannot be cancelled.
- When one of several parallel calls fails, do the others go on? `Promise.all` rejects and lets them run.
- Which error does the caller see for a cancel and for a timeout, and which status or exit code?
- On SIGTERM: how long do running requests get, and what happens to those that need longer?

## Go traps and fixes

1. **Cancelling past the point of no return.** Split the work in two. Until the first effect that cannot be undone, use the caller's context. After it, use one that keeps the values but not the cancel, with a limit of its own.

```go
func placeOrder(ctx context.Context, charge, save func(context.Context) error) error {
	if err := charge(ctx); err != nil {
		return err
	}
	// Charged: the client leaving must not stop the write any more, only this limit may.
	keep, cancel := context.WithTimeout(context.WithoutCancel(ctx), 10*time.Second)
	defer cancel()
	return save(keep)
}
```

2. **Leaving before the workers do.** When one call fails, stop the others and wait for them, so nothing writes after the function returned. `golang.org/x/sync/errgroup` does this; the standard library version is short:

```go
// runAll runs every job, cancels the rest at the first error, and returns when all have ended.
func runAll(ctx context.Context, jobs ...func(context.Context) error) error {
	ctx, cancel := context.WithCancelCause(ctx)
	defer cancel(nil)
	var wg sync.WaitGroup
	for _, job := range jobs {
		wg.Add(1)
		go func() {
			defer wg.Done()
			if err := job(ctx); err != nil {
				cancel(err) // the first cause wins, later ones are ignored
			}
		}()
	}
	wg.Wait()
	return context.Cause(ctx)
}
```

3. **One message for two endings.** `context.Canceled` means somebody stopped it, `context.DeadlineExceeded` that time ran out. Users, logs and alerts treat them differently. Compare with `errors.Is`: the error usually arrives wrapped.

```go
// stopReason says why a call ended early: "cancel", "timeout", or "" for an ordinary error.
func stopReason(err error) string {
	switch {
	case errors.Is(err, context.Canceled):
		return "cancel"
	case errors.Is(err, context.DeadlineExceeded):
		return "timeout"
	}
	return ""
}
```

4. **Thinking that a cancel stops code.** A context only closes a channel. A loop that never looks at `ctx.Err()`, a cgo call and a blocking read without a deadline all go on. Check once per item, not once per byte.
5. **Shutting down without the long requests.** `http.Server.Shutdown` waits for running requests until its own context ends. It does not cancel them, and it does not know connections that were taken over (WebSocket): end those yourself.
6. **Dropping `cancel`.** Every `WithTimeout` and `WithCancel` holds a timer or an entry in its parent until `cancel` runs. `go vet` finds the forgotten ones.

## Prove it with go-anything

```sh
go-anything app client-check cancel > plan.json    # cancel before, during and between attempts, and a tie
go-anything app client-check cancel --original original.json --candidate go.json
go-anything app record . --http --effects http --db-reset "sh reset.sh" --db-dump "sqlite3 app.db .dump" -- python3 server.py
go-anything app replay . --build ./go/app/app
go vet ./...
go test -race ./...
```

The plan also asks for `live_tasks` and `commits` after the stop: both must be zero once the late answer would have arrived. `app replay` reads every answer to its end, so test a client that leaves early in Go: `httptest.NewServer`, a request with a short timeout, then a look at the store.

## Checklist

- [ ] For every handler it is written down what finishes after a disconnect, and it matches the original.
- [ ] No effect that cannot be undone is followed by work on a context that the client can cancel.
- [ ] A cancel and a timeout reach the caller as different errors, as in the original.
- [ ] After a cancelled call no goroutine is left and no write arrives later.
- [ ] SIGTERM lets running requests finish within the original's grace period.

## Does not cover

- Backoff and attempts: see [port-retries](../port-retries/SKILL.md).
- Child processes that outlive a cancel: see [verify-child-processes](../verify-child-processes/SKILL.md).
- Stale results and shared state: see [verify-concurrency](../verify-concurrency/SKILL.md).
