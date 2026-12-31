---
name: port-kafka-consumer
description: Port a Kafka consumer to Go with the same committed offsets, rebalance handling, poison-message policy and replay after a crash. Use when migrating kafkajs, kafka-python, confluent-kafka or Java consumers, or when a Go consumer skips or repeats messages after a restart or a deploy.
---

# Port a Kafka Consumer (Offsets, Rebalance, Poison Messages, Replays)

Kafka keeps one number per group and partition: the offset to read next. Everything a consumer promises about loss and repetition follows from when that number moves. Go makes it easy to handle messages side by side, and then the highest finished offset is no longer safe to commit.

## When to use

- Porting a consumer group, or moving one group from an old service to a Go one while messages flow.
- After a restart the first message is always handled again, or one is missing.
- Messages are lost or doubled only during deploys, when partitions move.

## Inspect the original

- Find when it commits: automatically by time, after each message, or after a batch? Before or after the effect?
- Find what its client expects in a commit: the offset of the last message, or the next one? Write one down from the broker (`kafka-consumer-groups --describe`) and compare it with the last message.
- Find what runs when a partition is taken away: does it wait for the message in work, and does it commit?
- Find the poison policy: skip, retry in place (which blocks the partition), or a dead-letter topic? What is copied there: key, headers, the original offset?
- Find `auto.offset.reset`. It decides what a group without a valid offset does, and the old group's id decides whether there is one.
- Find how keys choose a partition if it also produces: clients have different default hash functions, and a new one breaks the order per key.

## Go traps and fixes

1. **Off by one in the commit.** The committed offset is the next one to read, so the last handled one plus 1. Some clients add the 1 when you pass them a message, others take the number as it is. Test it against a broker.
2. **Committing the highest finished offset.** With several goroutines, 11 can finish while 10 is still in work. Committing 12 then loses 10 if the process dies. Commit only up to the first message that is not finished. Take the order from what was delivered, not from counting: compacted topics and transactions leave gaps.
3. **A late commit from before a rebalance.** The partition may belong to another consumer by then. Count the assignments and drop what finishes for an older one.

```go
type PartitionTracker struct {
	mu         sync.Mutex
	generation int
	waiting    []int64 // delivered and not committed yet, in delivery order
	finished   map[int64]bool
}

// Assign starts a new assignment and forgets the messages of the one before.
func (t *PartitionTracker) Assign() (generation int) {
	t.mu.Lock()
	defer t.mu.Unlock()
	t.generation++
	t.waiting, t.finished = nil, map[int64]bool{}
	return t.generation
}

func (t *PartitionTracker) Delivered(offset int64) {
	t.mu.Lock()
	defer t.mu.Unlock()
	t.waiting = append(t.waiting, offset)
}

// Finished reports the offset to commit, if this message lets the commit move.
func (t *PartitionTracker) Finished(generation int, offset int64) (commit int64, move bool) {
	t.mu.Lock()
	defer t.mu.Unlock()
	if generation != t.generation {
		return 0, false
	}
	t.finished[offset] = true
	for len(t.waiting) > 0 && t.finished[t.waiting[0]] {
		commit, move = t.waiting[0]+1, true
		delete(t.finished, t.waiting[0])
		t.waiting = t.waiting[1:]
	}
	return commit, move
}
```

4. **A slow handler loses its partition.** A consumer that does not poll again within `max.poll.interval.ms` leaves the group, and its commit fails. Keep the original's limit, and pause the partition while a long message is in work.
5. **One poison message that is never finished holds the commit for ever.** Write it to the dead-letter topic, wait for that write, then mark it finished.

## Prove it with go-anything

Port the handler as a unit, and give the whole consumer the same messages twice:

```sh
go-anything record ./go/handler-go --pin-clock --inputs messages.jsonl
go-anything fuzz ./go/handler-go --cases 300
go-anything app record --effects http --db-reset "sqlite3 q.db < seed.sql" --db-dump "sqlite3 q.db .dump" --inputs replayed.jsonl . -- python3 consume_file.py
go-anything app replay . --build ./go/app/app
go-anything gate ./go/handler-go
```

`consume_file.py` stands for a small driver that feeds messages from a file to the original's handler. The broker itself is not recorded: test the commit against a real one.

## Checklist

- [ ] After a clean stop, the group's lag is 0 and a restart handles nothing twice.
- [ ] After `kill -9` in the middle of a message, that message is handled again and none is missing.
- [ ] A deploy with two consumers commits nothing for a partition that was taken away.
- [ ] A poison message reaches the dead-letter topic with its key and headers, and the partition goes on.
- [ ] The Go service uses the old group id, or its start offset was set on purpose.

## Does not cover

- Retry counts, backoff and idempotency in general: see [port-queue-worker](../port-queue-worker/SKILL.md).
- Database transactions around a handler: see [port-database-layer](../port-database-layer/SKILL.md).
