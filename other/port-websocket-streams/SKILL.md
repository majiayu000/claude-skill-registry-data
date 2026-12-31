---
name: port-websocket-streams
description: Port WebSocket servers and clients to Go with the original's message order, ping and pong timing, close codes, fragment handling and behaviour towards slow readers. Use for chat, live prices, collaborative editing, device links and model APIs that stream over a socket.
---

# Port WebSocket Streams

Node hands you whole messages in order on one thread, and `socket.send` never waits. In Go you read in a loop, several goroutines want to write, and a slow client blocks whoever writes to it. Most bugs of such a port are about who may write, and what happens when writing takes long.

## When to use

- Porting a server built on `ws`, `socket.io`, `websockets`, Django Channels, ActionCable or Spring.
- Porting a client that listens to a feed for hours.
- Messages arrive out of order, connections close with 1006, or memory grows with the number of slow clients.

## Inspect the original

- Is there one message type or several, text or binary? Is each message JSON, and does it carry a number that shows its order?
- Who sends pings, how often, and after which silence does the other side give up? A proxy may close an idle connection after 60 seconds.
- Which close codes and reasons does each side send, and what does the other side do with each?
- What is the largest message, and is compression (`permessage-deflate`) agreed on?
- What happens to a client that reads slowly: does the server buffer, drop or disconnect?
- `socket.io` is a protocol of its own on top of WebSocket. Its clients cannot talk to a plain WebSocket server.

## Go traps and fixes

1. **Choosing the library last.** The standard library has none. `github.com/coder/websocket` works with contexts and refuses messages over 32 KiB until you raise the read limit. `github.com/gorilla/websocket` has no limit until you set one, and allows one concurrent reader and one concurrent writer. In both, pings and close frames are only handled while somebody reads: a connection that you only write to never notices that the other side left.
2. **Writing from many goroutines.** `go conn.Write(msg)` for each message gives up the order, and some libraries panic. Let one goroutine own the writing, behind a queue that has an end:

```go
var ErrSlowReader = errors.New("reader too slow")

// Outbox keeps the order of messages and never makes the sender wait.
type Outbox struct{ queue chan []byte }

func NewOutbox(depth int) *Outbox { return &Outbox{queue: make(chan []byte, depth)} }

// Send queues msg. On ErrSlowReader close the connection: a gap would go unnoticed.
func (o *Outbox) Send(msg []byte) error {
	select {
	case o.queue <- msg:
		return nil
	default:
		return ErrSlowReader
	}
}

// Run is the only writer of the connection. write must have a deadline of its own.
func (o *Outbox) Run(ctx context.Context, write func([]byte) error) error {
	for {
		select {
		case <-ctx.Done():
			return ctx.Err()
		case msg := <-o.queue:
			if err := write(msg); err != nil {
				return err
			}
		}
	}
}
```

3. **Taking a frame for a message.** A sender may split one message into fragments, inside a character too, and put a ping between them. The libraries join fragments. If you handle frames yourself, or test a peer that does, these are the rules:

```go
// Fragments joins data frames into messages: opcode 0 continues, 1 is text, 2 is binary.
type Fragments struct {
	Max  int
	kind byte
	buf  []byte
}

func (f *Fragments) Add(fin bool, opcode byte, payload []byte) (msg []byte, done bool, err error) {
	switch {
	case opcode >= 8:
		return nil, false, nil // ping, pong and close may come in between and are not data
	case (opcode == 0) != (f.kind != 0):
		return nil, false, errors.New("1002: continuation without a start, or a second start")
	case len(f.buf)+len(payload) > f.Max:
		return nil, false, errors.New("1009: message too big")
	case opcode != 0:
		f.kind = opcode
	}
	f.buf = append(f.buf, payload...)
	if !fin {
		return nil, false, nil
	}
	msg, kind := f.buf, f.kind
	f.buf, f.kind = nil, 0
	if kind == 1 && !utf8.Valid(msg) { // only the whole message has to be valid
		return nil, false, errors.New("1007: text is not UTF-8")
	}
	return msg, true, nil
}
```

4. **Sending a close code that is only a label.** 1005 (no code came) and 1006 (the connection broke) are made up by the receiving side and are never sent. Send 1000 for done, 1001 for a restart, 1008 for a broken rule, 1011 for a fault of your own, and 4000 to 4999 for codes of the app.
5. **Leaving the hub blind at shutdown.** `http.Server.Shutdown` does not know connections that became sockets. Keep a list, send each one 1001 and wait for a limited time.

## Prove it with go-anything

`app record` and `app replay` compare requests and answers, not sockets. Keep the message logic in functions that take a message and return messages, prove those, and test the socket with a real peer:

```sh
go-anything bridge . src/room.ts                    # the handler, without the socket
go-anything record ./go/room-go --inputs messages.jsonl
go-anything diff ./go/room-go
go-anything explore ./go/room-go                    # join, leave and send from every state it reaches
go-anything gate ./go/room-go
go test -race ./...
```

## Checklist

- [ ] One goroutine reads and one writes per connection, checked with `go test -race`.
- [ ] A client that stops reading is dropped or thinned out as in the original, and the others do not notice.
- [ ] Ping interval, silence limit and message limit are the original's, and the ping is shorter than any proxy's idle time.
- [ ] Every close code the original sends is sent in the same case, and 1005 and 1006 never are.
- [ ] A text message split inside a character arrives whole.

## Does not cover

- Coming back after a lost connection: see [port-reconnecting-clients](../port-reconnecting-clients/SKILL.md).
- One-way streams over HTTP: see [port-server-sent-events](../port-server-sent-events/SKILL.md).
- Memory of long streams in general: see [verify-stream-memory](../verify-stream-memory/SKILL.md).
