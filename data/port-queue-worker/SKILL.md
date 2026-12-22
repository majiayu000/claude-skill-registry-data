---
name: port-queue-worker
description: Port message queue consumers and background job workers (Kafka, SQS, RabbitMQ, Redis) to Go while keeping retries, idempotency, dead-lettering and offset commits exact. Use when migrating asynchronous job or event processors.
---

# Port a Queue Worker (Retries, Idempotency and Offsets)

At-least-once queues redeliver messages after crashes, timeouts, or rebalances. A Go port that commits offsets too early loses work; one that drops idempotency keys double-charges or double-sends side effects.

## When to use

- Porting Celery, BullMQ, Sidekiq, Kafka, SQS, or RabbitMQ worker loops to Go.
- Fixing duplicate side effects, stuck poison messages, or lost jobs on SIGTERM shutdown.
- Recording and verifying outbound HTTP/SMTP/DB effects triggered by queued messages.

## Inspect the original

- Check acknowledgment order: does the worker commit/ack **after** handler success, or auto-commit on fetch?
- Check idempotency: where are processed message IDs stored (DB unique constraint, Redis key, in-memory set) and for how long?
- Check retry policy: max attempts, exponential backoff formula, jitter, which errors are retryable vs permanent, and dead-letter queue (DLQ) destination.
- Check shutdown semantics: does SIGTERM stop fetching new jobs and drain in-flight handlers before exiting?

## Go traps and fixes

1. **Auto-committing or committing before durability.** Never advance the consumer offset before the handler (and its DB commit/idempotency record) succeeds or the message is safely moved to the DLQ.
2. **Missing idempotency check and unbounded retries.** Track processed message IDs and cap attempts so one bad payload cannot stall a partition forever.

```go
type QueueMsg struct {
	ID      string
	Offset  int64
	Payload string
}

type Worker struct {
	MaxAttempts int
	Processed   map[string]bool
	DLQ         []QueueMsg
	Committed   int64
}

func (w *Worker) Handle(msg QueueMsg, run func(QueueMsg) error) error {
	if w.Processed[msg.ID] {
		w.Committed = msg.Offset
		return nil
	}
	var lastErr error
	for attempt := 1; attempt <= w.MaxAttempts; attempt++ {
		if err := run(msg); err == nil {
			w.Processed[msg.ID] = true
			w.Committed = msg.Offset
			return nil
		} else {
			lastErr = err
		}
	}
	w.DLQ = append(w.DLQ, msg)
	w.Committed = msg.Offset
	return lastErr
}
```

3. **Ignoring `context.Context` during backoff sleep.** Use `select` on `time.NewTimer` and `ctx.Done()` instead of `time.Sleep`, so shutdown cancels backoff waits immediately instead of hanging until SIGKILL.

## Prove it with go-anything

Capture outbound HTTP/SMTP side effects and database state per message, and pin clocks for deterministic backoff:

```sh
go-anything record ./go/worker-go --pin-clock --inputs queue-cases.jsonl
go-anything diff ./go/worker-go
go-anything app record --effects http,smtp --db-reset "sqlite3 q.db < seed.sql" --db-dump "sqlite3 q.db .dump" . -- python3 worker.py
go-anything app replay . --build ./go/app/app
go-anything gate ./go/worker-go
```

## Checklist

- [ ] Offsets/acks advance only after durable handler success or DLQ write.
- [ ] Redelivered message IDs are deduplicated and do not repeat side effects.
- [ ] Permanent failures and exhausted retries route to the DLQ instead of infinite retry loops.
- [ ] Backoff waits respect `ctx.Done()` and SIGTERM drains in-flight messages cleanly.
- [ ] `go-anything diff`, `app replay`, and `gate` pass with identical DB and outbound effects.

## Does not cover

- Multi-goroutine races and stale out-of-order results: see [verify-concurrency](../verify-concurrency/SKILL.md).
- SQL transactions and unique-key conflict handling: see [port-database-layer](../port-database-layer/SKILL.md).
- Cron and DST calendar schedules: see [port-scheduled-jobs](../port-scheduled-jobs/SKILL.md).
