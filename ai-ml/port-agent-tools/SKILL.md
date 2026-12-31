---
name: port-agent-tools
description: Port the tool layer of an AI agent to Go - assembling streamed tool arguments, asking for approval, running calls and retrying without repeating an effect. Use when migrating agent loops, MCP clients or servers, or function-calling code whose tools write files, send messages or spend money.
---

# Port Agent Tools (Effects, Approval, Retries, Streamed Arguments)

A model's tool call arrives in pieces, may be run beside others, and is retried by whoever sees a timeout. Each step can repeat or change an effect: a file deleted twice, a message sent again, an approval given for one path and used for another.

## When to use

- Porting an agent loop, an MCP server or client, or a wrapper around function calls.
- A tool ran twice after a network error, ran with arguments that were cut short, or ran something else than the user approved.

## Inspect the original

- Split its tools in two lists: those that only read, and those with an effect outside the process. Only the first may be retried freely or run side by side.
- Find what identifies a call: the provider's call id, or the name and arguments? Two calls with the same arguments can both be meant.
- Find what an approval covers: this call, this tool for the session, or a pattern? What is stored, and for how long?
- Find when the arguments are parsed: after the stream ended, or as soon as they look complete? Then find the order in which results go back to the model, and what it is told about a refusal, a timeout and a failure.

## Go traps and fixes

1. **Running a call as soon as its arguments parse.** The pieces of several calls arrive mixed, told apart only by index, and `12` is valid JSON on its way to `123`. Join by index, wait for the end of the stream, then parse. A stream that broke off runs nothing.

```go
type ToolDelta struct {
	Index          int
	ID, Name, Args string
}

type ToolCall struct {
	ID, Name string
	Args     json.RawMessage
}

func assembleToolCalls(deltas []ToolDelta, finished bool) ([]ToolCall, error) {
	if !finished {
		return nil, errors.New("the stream ended early: no tool call is complete")
	}
	var calls []ToolCall
	for _, d := range deltas {
		switch {
		case d.Index < 0 || d.Index > len(calls):
			return nil, fmt.Errorf("tool call %d came before call %d", d.Index, len(calls))
		case d.Index == len(calls):
			calls = append(calls, ToolCall{})
		}
		c := &calls[d.Index]
		c.ID, c.Name = c.ID+d.ID, c.Name+d.Name
		c.Args = append(c.Args, d.Args...)
	}
	for i := range calls {
		if len(calls[i].Args) == 0 {
			calls[i].Args = json.RawMessage("{}") // a tool without parameters
		}
		if !json.Valid(calls[i].Args) {
			return nil, fmt.Errorf("the arguments of %s are not valid JSON", calls[i].Name)
		}
	}
	return calls, nil
}
```

2. **A retry after a timeout repeats the effect.** A timeout says that no answer came, not that nothing happened. Write down "started" before the effect, keyed by the call's id, and answer a second try from the record. When the outcome is unknown, ask or look; do not run it again.

```go
var errOutcomeUnknown = errors.New("started before, outcome unknown: check, do not run again")

type EffectLedger struct {
	mu   sync.Mutex         // held during the effect: one effect at a time
	runs map[string]*string // by call id, nil while the outcome is unknown; on disk if a restart may retry
}

func (l *EffectLedger) Once(callID string, effect func() (string, error)) (string, error) {
	l.mu.Lock()
	defer l.mu.Unlock()
	if result, seen := l.runs[callID]; seen {
		if result == nil {
			return "", errOutcomeUnknown
		}
		return *result, nil
	}
	l.runs[callID] = nil
	result, err := effect()
	if err != nil {
		return "", err
	}
	l.runs[callID] = &result
	return result, nil
}
```

3. **An approval bound to a tool's name.** Store a hash of the tool's name and the exact argument bytes that were shown, and compare it just before the run. Decoding and encoding again for display can change what is shown (`<` becomes `\u003c` in `json.Marshal`).

## Prove it with go-anything

```sh
go-anything record ./go/assemble-go --inputs deltas.jsonl
go-anything fuzz ./go/assemble-go --cases 500
go-anything app record --effects http --effect-response 'POST /send=504' --inputs tools.jsonl . -- node agent.js
go-anything app replay . --build ./go/app/app
go-anything app client-check retry
go-anything gate ./go/assemble-go
```

`--effects http` records each request that leaves the process, so an effect that is sent twice is a difference.

## Checklist

- [ ] A stream cut at any byte runs no tool, and mixed pieces of two calls give two calls.
- [ ] A tool with an effect that timed out was sent once.
- [ ] Two calls with equal arguments and different ids both run.
- [ ] Changing one byte of the arguments after an approval asks again.
- [ ] Results go back in the order the original uses, with the same text for a refusal.

## Does not cover

- Retries and dead letters of a queue: see [port-queue-worker](../port-queue-worker/SKILL.md).
- Text split across chunks: see [port-streams](../port-streams/SKILL.md).
