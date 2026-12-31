---
name: port-reconnecting-clients
description: Port clients that lose their connection and come back - resuming from a cursor, dropping duplicates, noticing missed messages and reconnecting without a stampede. Use for SSE and WebSocket consumers, change feeds, log followers and sync clients whose original reconnects on its own.
---

# Port Reconnecting Clients (Resume, Duplicates and Gaps)

A connection that lasts for days is really many short ones. Between two of them messages are sent again, get lost, or arrive after a newer state is already on the screen. The original's library often hid this; in Go you write it.

## When to use

- Porting an `EventSource`, `socket.io` or `reconnecting-websocket` client, or a consumer of a change feed.
- Porting a sync client that keeps a cursor, a sequence number or a "since" time.
- Entries appear twice after a network change, or are missing until the next restart.

## Inspect the original

- What identifies a position: a sequence number, an opaque cursor, an event id, a time? Who creates it?
- When does the client save its position: before it handles a message, or after? Does it survive a restart?
- What does the server do on resume: send everything after the position, send the last message again, or start at "now"?
- How far back can it go? What does the client do when the position is too old (`410 Gone`, an error message, silence)?
- What is the waiting time between attempts, and when does it go back to the shortest one?

## Go traps and fixes

1. **Saving the position too early.** A crash between saving and handling loses the message for good. Handle first, then save, and accept that the last message comes again.
2. **Not looking at the numbers.** Where messages are numbered, each one is new, old or proof that something is missing. Treat the three apart:

```go
// ErrGap says that messages between Last and the one received never arrived.
var ErrGap = errors.New("messages missing")

// Position is the last message that was handled. Save it together with the result.
type Position struct{ Last int64 }

func (p *Position) Accept(seq int64, handle func() error) error {
	switch {
	case seq <= p.Last:
		return nil // sent again after a resume
	case seq > p.Last+1:
		return fmt.Errorf("%w: have %d, got %d", ErrGap, p.Last, seq)
	}
	if err := handle(); err != nil {
		return err // Last stays, so a resume asks for this message again
	}
	p.Last = seq
	return nil
}
```

3. **Remembering every id.** Without numbers, only ids tell a duplicate, and a set of all ids grows for ever. Keep the last few thousand, at least as many as the server can send again:

```go
// firstTime reports whether id is not among the last keep ids, and remembers it.
func firstTime(recent *[]string, id string, keep int) bool {
	if slices.Contains(*recent, id) {
		return false
	}
	*recent = append(*recent, id)
	if over := len(*recent) - keep; over > 0 {
		*recent = slices.Delete(*recent, 0, over)
	}
	return true
}
```

4. **Starting the backoff again too soon.** A server that accepts and drops the connection at once would be called in a tight loop if connecting counted as success. Go back to the short delay after the first message, not after the handshake. Spread the attempts, or all clients return in the same second after a restart.

```go
// follow keeps a stream open. stream returns when the connection ends, and how many messages it handled.
func follow(ctx context.Context, first, most time.Duration, stream func(context.Context) (int, error)) error {
	for delay := first; ; delay = min(delay*2, most) {
		handled, err := stream(ctx)
		if ctx.Err() != nil {
			return ctx.Err()
		}
		if errors.Is(err, ErrGap) {
			return err // the caller loads the full state and starts from there
		}
		if handled > 0 {
			delay = first
		}
		select {
		case <-ctx.Done():
			return ctx.Err()
		case <-time.After(delay/2 + rand.N(delay/2+1)):
		}
	}
}
```

5. **Resuming where nothing is left.** When the position is too old, load the full state, take its position and go on from there. Going on from "now" without a word leaves a hole that nobody sees.

## Prove it with go-anything

```sh
go-anything bridge . src/feed.ts
go-anything record ./go/feed-go --inputs sequences.jsonl
go-anything diff ./go/feed-go
go-anything explore ./go/feed-go                   # messages, repeats and resumes from every state it reaches
go-anything app client-check sse > plan.json       # a stream that breaks off inside an event
go-anything gate ./go/feed-go
```

Write `sequences.jsonl` as class scenarios: `1 2 3`, `1 2 2 3`, `1 2 4` and `3 1`. Then cut a real connection in a Go test: close it from the server after each message in turn, let the handler fail once, and compare the final state with that of an uninterrupted run.

## Checklist

- [ ] The final state is the same wherever the connection was cut.
- [ ] The position is saved after the message was handled, together with its result.
- [ ] A repeated message changes nothing, and a missing one is noticed.
- [ ] A position that is too old leads to a full load and not to silence.
- [ ] Attempts wait longer each time, are spread, and stop at once on cancel.

## Does not cover

- The formats themselves: see [port-server-sent-events](../port-server-sent-events/SKILL.md) and [port-websocket-streams](../port-websocket-streams/SKILL.md).
- Retrying single requests: see [port-retries](../port-retries/SKILL.md).
- Offsets of a message queue: see [port-queue-worker](../port-queue-worker/SKILL.md).
