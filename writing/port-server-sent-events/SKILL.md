---
name: port-server-sent-events
description: Port server-sent event endpoints and clients to Go with the framing, ids, retry hints, flushing and disconnect behaviour of the original. Use for text/event-stream routes, token streams of model APIs, live progress feeds and any client that parses such a stream.
---

# Port Server-Sent Events

The format is small: lines, a blank line, four field names. The bugs are around it. A line end falls between two reads, a middleware hides the flusher, a server timeout ends the stream after thirty seconds, or a half event is delivered when the connection drops.

## When to use

- Porting a `text/event-stream` route from Express, Flask, FastAPI, Rails or Spring.
- Porting a client that reads tokens or progress events from such a stream.
- Events arrive in bursts, twice, cut in half, or stop after a fixed time.

## Inspect the original

- Save the raw bytes: `curl -N` into a file. Which fields does it send, in which order, and does it end lines with LF or CRLF?
- Does it send comments (`: ping`) as a heartbeat? How often, and which proxy needs them?
- Does it send `id:`, and does a new connection with `Last-Event-ID` continue or start again?
- How does the stream end: a last event such as `[DONE]`, a closed connection, or never?
- What happens to the work behind the stream when the client leaves?

## Go traps and fixes

1. **Writing without flushing, or flushing through a type assertion.** `net/http` buffers. `w.(http.Flusher)` fails as soon as a middleware wraps the writer; `http.ResponseController` finds the flusher through `Unwrap`. It can also move the write deadline, so that the server's `WriteTimeout` ends a stuck client and not the stream.
2. **Newlines in the data.** Every line of the data needs its own `data:` prefix. A line end inside an id or an event name would add fields of its own: refuse it.

```go
// writeSSE sends one event and flushes it.
func writeSSE(w http.ResponseWriter, id, event, data string) error {
	if strings.ContainsAny(id+event, "\r\n") {
		return errors.New("line break in an SSE id or event name")
	}
	data = strings.NewReplacer("\r\n", "\n", "\r", "\n").Replace(data)
	msg := "data: " + strings.ReplaceAll(data, "\n", "\ndata: ") + "\n\n"
	if event != "" {
		msg = "event: " + event + "\n" + msg
	}
	if id != "" {
		msg = "id: " + id + "\n" + msg
	}
	rc := http.NewResponseController(w)
	_ = rc.SetWriteDeadline(time.Now().Add(15 * time.Second)) // not every writer supports one
	if _, err := io.WriteString(w, msg); err != nil {
		return err
	}
	return rc.Flush()
}
```

3. **Parsing chunks, or parsing with `bufio.Scanner`.** A line may end in LF, CRLF or a lone CR, and a chunk may end anywhere. An event counts only when its blank line has arrived: what is left at the end of the stream is dropped, not delivered.

```go
type SSEEvent struct{ Type, Data, ID string }

// readSSE calls emit for each complete event and fails when one grows past maxEvent bytes.
func readSSE(r io.Reader, maxEvent int, emit func(SSEEvent) error) error {
	br := bufio.NewReader(r)
	if bom, _ := br.Peek(3); string(bom) == "\ufeff" {
		_, _ = br.Discard(3)
	}
	var line, data []byte
	var typ, id string
	for afterCR := false; ; {
		c, err := br.ReadByte()
		if err == io.EOF {
			return nil // what has no blank line yet is dropped
		} else if err != nil {
			return err
		}
		secondHalf := c == '\n' && afterCR
		afterCR = c == '\r'
		switch {
		case secondHalf: // of CRLF
		case c != '\n' && c != '\r':
			if line = append(line, c); len(line)+len(data) > maxEvent {
				return errors.New("SSE event too large")
			}
		case len(line) == 0:
			if len(data) > 0 { // every data line left a \n, so a bare "data:" counts
				if err := emit(SSEEvent{Type: cmp.Or(typ, "message"), Data: string(data[:len(data)-1]), ID: id}); err != nil {
					return err
				}
			}
			data, typ = data[:0], ""
		default:
			name, value, _ := strings.Cut(string(line), ":")
			value, line = strings.TrimPrefix(value, " "), line[:0] // one space, not all of them
			switch name {
			case "data":
				data = append(append(data, value...), '\n')
			case "event":
				typ = value
			case "id":
				id = value // stays set for the events after this one
			}
		}
	}
}
```

4. **Nobody reconnects for you.** A browser's `EventSource` waits (as long as a `retry: 3000` line says, in milliseconds), reconnects and sends `Last-Event-ID`. A Go client does none of it, and `readSSE` skips `retry`: see [port-reconnecting-clients](../port-reconnecting-clients/SKILL.md).
5. **Working on after the client left.** Watch `r.Context().Done()` between events and stop what feeds the stream, unless the original finishes that work.

## Prove it with go-anything

```sh
go-anything app client-check sse > plan.json       # two streams, cut at every byte
go-anything app client-check sse --original original.json --candidate go.json
go-anything app record . --http --inputs streams.jsonl -- node server.js
go-anything app replay . --build ./go/app/app
```

`app replay` compares the finished body, not when each event arrived. Test the flush itself: read the first event while the handler is still waiting to send the second.

## Checklist

- [ ] The first event reaches a client before the second one exists, through the real middleware.
- [ ] CRLF, lone CR, a byte order mark, comments and an empty `data:` give the original's events at every cut.
- [ ] A stream that breaks off does not deliver its last, unfinished event.
- [ ] `Content-Type: text/event-stream` and `Cache-Control: no-cache` are sent, and compression does not hold events back.
- [ ] The stream outlives `WriteTimeout`, and a client that stopped reading does not.

## Does not cover

- UTF-8 and chunks in other formats: see [port-streams](../port-streams/SKILL.md).
- Two-way message streams: see [port-websocket-streams](../port-websocket-streams/SKILL.md).
