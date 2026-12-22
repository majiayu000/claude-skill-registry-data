---
name: verify-json-ids
description: Prevent silent precision loss on 64-bit integer IDs over 2^53 (9007199254740991) across JSON, JavaScript and Go boundaries. Use when porting APIs, Snowflake IDs, database keys or financial minor units through encoding/json.
---

# Verify JSON Integer IDs (Ints Over 2^53)

IEEE-754 `float64` only represents integers exactly up to `2^53 - 1` (`9007199254740991`). Go's `json.Unmarshal` decodes numbers into `any` (`interface{}`) as `float64`, silently rounding `9007199254740993` to `9007199254740992` with zero error.

## When to use

- Porting APIs or workers that carry Snowflake IDs, 64-bit database primary keys, microsecond epochs, or large financial counters in JSON.
- Porting TypeScript/JavaScript services where callers parse JSON with `JSON.parse` (which also uses IEEE-754 double).
- Investigating off-by-one ID corruptions that only appear on large production IDs, never on small test IDs like `1` or `42`.

## Inspect the original

- Find every ID, cursor, sequence number, and amount field in API schemas and database models.
- Check whether the original serializes 64-bit integers as JSON numbers (Python `json`, Java Jackson) or JSON strings (JS/TS APIs, ProtoJSON).
- Check whether any intermediate layer (`map[string]any`, middleware, logger, or cgo JSON bridge) round-trips payloads dynamically.
- Check whether `int` (32-bit on 32-bit architectures) is ever used where `int64` or `uint64` is required.

## Go traps and fixes

1. **`json.Unmarshal` into `any` silently rounds integers > `2^53`.** Always decode dynamic JSON with `dec.UseNumber()` so numbers stay exact `json.Number` strings, or decode directly into typed structs with `int64`/`uint64`.

```go
func extractExactID(raw []byte) (int64, error) {
	dec := json.NewDecoder(bytes.NewReader(raw))
	dec.UseNumber()
	var doc map[string]any
	if err := dec.Decode(&doc); err != nil {
		return 0, err
	}
	num, ok := doc["id"].(json.Number)
	if !ok {
		return 0, errors.New("missing numeric id")
	}
	return num.Int64()
}
```

2. **Sending `int64` to JavaScript clients without string quoting.** If the original API returns `"id": "9007199254740993"` (string) so JS callers keep precision, tag the Go field with `json:"id,string"`; if it returns a JSON number, use `int64` and keep the Go struct typed end to end.

```go
type RecordRef struct {
	ID       int64       `json:"id"`
	StringID int64       `json:"string_id,string"`
	Raw      json.Number `json:"raw_id,omitempty"`
}
```

## Prove it with go-anything

Add explicit inputs above `2^53` (such as `9007199254740993`, `9223372036854775807`, `-9007199254740993`) to `--inputs` and verify with `diff`, `fuzz`, and `gate`:

```sh
go-anything record ./go/ids-go --inputs large-ids.jsonl
go-anything diff ./go/ids-go
go-anything fuzz ./go/ids-go --cases 500
go-anything app record --http --inputs http-large-ids.jsonl . -- python3 server.py
go-anything gate ./go/ids-go
```

## Checklist

- [ ] No dynamic `json.Unmarshal` into `any` runs without `dec.UseNumber()`.
- [ ] All 64-bit ID fields use `int64`, `uint64`, or `json.Number` (never `float64` or plain `int`).
- [ ] Recorded cases include odd integers above `2^53` (e.g. `9007199254740993`) and near `math.MaxInt64`.
- [ ] Wire representation (JSON number vs JSON string) matches the original byte for byte.
- [ ] `go-anything diff` and `go-anything gate` pass without `--float-tolerance` masking integer diffs.

## Does not cover

- ProtoJSON 64-bit string encoding rules: see [port-protobuf](../port-protobuf/SKILL.md).
- HTTP status and content-type parity: see [port-http-service](../port-http-service/SKILL.md).
- Partial updates distinguishing omitted vs `null` vs `0`: see [port-partial-updates](../port-partial-updates/SKILL.md).
