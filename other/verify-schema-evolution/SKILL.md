---
name: verify-schema-evolution
description: Check that a Go port reads documents newer than itself - unknown fields are kept, unknown enum values do not turn into a default, and old and new versions can run side by side. Use when structs replace dictionaries for JSON that other services, clients or later releases also write.
---

# Verify Schema Evolution (Old Readers, New Data)

A dictionary passes along what it does not understand. A Go struct drops it without an error. While old and new versions run side by side, a service that reads a document, changes one field and writes it back then deletes every field its build has never heard of.

## When to use

- Structs replace `dict`, plain objects, `Hash` or `stdClass` for stored or forwarded JSON.
- Another team, a newer client or the next release writes to the same documents, topics or cache.
- A status, type or role arrives that the port has no constant for.

## Inspect the original

- Which documents are read, changed and written back, or passed on? Those must keep unknown fields.
- What does it do with an unknown status: keep it, show it, skip the record or fail?
- Which fields are really required: does it raise on a missing key, or does `.get()` go on?
- Does it tell a missing field from `null`, and does it write back a `null` it received?
- Which versions run at the same time during a deploy, and can a rollback read what the new version wrote?

## Go traps and fixes

1. **Decoding into a struct and encoding it again.** Keep the fields as they came and change only what you mean to change:

```go
// Ticket checks the fields this build knows and carries all the others along.
type Ticket struct {
	ID     string
	fields map[string]json.RawMessage
}

func (t *Ticket) UnmarshalJSON(raw []byte) error {
	var fields map[string]json.RawMessage
	if err := json.Unmarshal(raw, &fields); err != nil {
		return err
	}
	var id *string
	if err := json.Unmarshal(fields["id"], &id); err != nil || id == nil {
		return errors.New("invalid_id") // missing, null and 3 are all refused
	}
	t.ID, t.fields = *id, fields
	return nil
}

func (t Ticket) MarshalJSON() ([]byte, error) { return json.Marshal(t.fields) }

// Set changes one field and leaves the rest as it was received.
func (t *Ticket) Set(name string, v any) error {
	raw, err := json.Marshal(v)
	if err != nil {
		return err
	}
	t.fields = maps.Clone(t.fields)
	t.fields[name] = raw
	return nil
}
```

   `json.Marshal` writes map keys in sorted order and `<` as `\u003c`. If the original keeps the order and the bytes, keep a slice of names next to the map and encode with `SetEscapeHTML(false)`.

2. **An unknown enum value becomes the zero value.** With `iota` and a lookup map, `"on_hold"` turns into `0`, which is probably `Open`. Keep the text, and make "unknown" an answer that the code has to handle:

```go
type Status string

const (
	StatusOpen   Status = "open"
	StatusClosed Status = "closed"
)

// CanEdit names the statuses that allow it, so one this build does not know never does.
func (s Status) CanEdit() bool { return s == StatusOpen }

// Known tells an old reader that it is looking at new data, for a log line or a metric.
func (s Status) Known() bool { return s == StatusOpen || s == StatusClosed }
```

3. **Names that differ only in case.** `encoding/json` matches struct fields without looking at case. When a newer writer adds `"ID"` beside `"id"`, the later one wins in a struct. In a map they stay two fields, as in the original.
4. **`DisallowUnknownFields` on data from others.** It turns every field that somebody adds into an outage. Use it for your own config files, not for messages.
5. **Changing meaning under an old name.** Add a field instead of giving one a new meaning: write both for one release, switch the readers, then stop writing the old one.

## Prove it with go-anything

```sh
go-anything app client-check schema > plan.json    # unknown fields, null, a missing id, an id of the wrong type
go-anything app client-check schema --original original.json --candidate go.json
go-anything record ./go/ticket-go --inputs next-version.jsonl
go-anything diff ./go/ticket-go
go-anything fuzz ./go/ticket-go --cases 500
```

Write `next-version.jsonl` as if a later release had: one more top-level field, one more nested field, a new status, a field that became `null`, a number that became text.

## Checklist

- [ ] Every document that is written back or forwarded keeps unknown fields, nested ones and `null` included.
- [ ] No unknown enum value ends up as a known one, and no permission follows from it.
- [ ] Required fields are those the original insists on, with the same error.
- [ ] The old version can read what the new one writes, so a rollback is possible.
- [ ] Key order, number formatting and escaping match wherever a caller compares or signs the bytes.

## Does not cover

- Omitted, null and zero in PATCH requests: see [port-partial-updates](../port-partial-updates/SKILL.md).
- Field presence in protobuf: see [port-protobuf](../port-protobuf/SKILL.md).
- Upgrading files on disk: see [verify-file-state](../verify-file-state/SKILL.md).
