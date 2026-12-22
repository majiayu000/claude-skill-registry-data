---
name: port-protobuf
description: Port protobuf wire codecs, ProtoJSON serializers and gRPC message handlers to Go without breaking field presence, int64 string encoding or unknown fields. Use when migrating protobuf-based services or binary framing to Go.
---

# Port Protobuf and ProtoJSON Code to Go

Protobuf has strict wire and JSON rules that look deceptively like normal structs and `encoding/json`. Subtle mismatches show up as missing default values, `int64` encoded as JSON numbers instead of strings, reordered maps, or stripped unknown fields.

## When to use

- Porting services or libraries that encode/decode protobuf binary wire frames or ProtoJSON.
- Porting hand-written varint / length-delimited codecs to Go standard library helpers.
- Fixing diffs caused by proto3 default omission, camelCase vs snake_case JSON keys, or map order.

## Inspect the original

- Check the `.proto` syntax (`proto2` vs `proto3` vs editions) and whether `optional` explicit presence or wrapper types (`google.protobuf.Int64Value`) are used.
- Check ProtoJSON serializer options: `useProtoNames` (snake_case vs camelCase), `emitUnpopulated` / `alwaysPrintPrimitiveFields`, and enum format (string names vs integers).
- Check whether proxies or relays must preserve unknown fields round-trip rather than dropping them.
- Check how `int64` / `uint64` / `sint64` / `fixed64` fields appear in JSON (ProtoJSON quotes 64-bit integers as strings).

## Go traps and fixes

1. **ProtoJSON encodes 64-bit integers as strings and uses lowerCamelCase by default.** Standard `encoding/json` writes `int64` as unquoted JSON numbers unless tagged `,string`. Match the original's ProtoJSON wire representation explicitly.

```go
type EventProtoJSON struct {
	EventID   int64  `json:"eventId,string"`
	UserID    uint64 `json:"userId,string,omitempty"`
	Retryable bool   `json:"retryable,omitempty"`
}
```

2. **Hand-rolled varint framing overflows or truncates silently.** Use `encoding/binary.Uvarint` / `binary.AppendUvarint` and always check `n <= 0` (`n == 0` means buffer too small, `n < 0` means value overflowed 64 bits).

```go
func decodeLengthDelimited(buf []byte) (payload, rest []byte, err error) {
	length, n := binary.Uvarint(buf)
	if n == 0 {
		return nil, nil, errors.New("truncated length varint")
	}
	if n < 0 {
		return nil, nil, errors.New("varint overflow")
	}
	rem := buf[n:]
	if length > uint64(len(rem)) {
		return nil, nil, errors.New("truncated message payload")
	}
	return rem[:length], rem[length:], nil
}
```

3. **Non-deterministic Go map iteration breaks byte-for-byte wire diffs.** When serializing protobuf map entries or comparing JSON objects, sort keys before encoding if deterministic bytes are required, or record with key-order normalization only when the original itself is unordered.

## Prove it with go-anything

```sh
go-anything record ./go/codec-go --inputs wire-cases.jsonl
go-anything diff ./go/codec-go
go-anything diff --ignore-key-order ./go/codec-go
go-anything fuzz ./go/codec-go --cases 500
go-anything gate ./go/codec-go
```

## Checklist

- [ ] ProtoJSON `int64`/`uint64` fields match the original's string vs number representation.
- [ ] Field naming (lowerCamelCase vs snake_case) and enum encoding (name vs number) match.
- [ ] Unset vs explicit zero values match proto2/proto3 presence rules.
- [ ] Varint decoding checks `n == 0` (truncated) and `n < 0` (overflow) and bounds-checks payload length.
- [ ] `go-anything diff`, `fuzz`, and `gate` pass across edge-case payloads (empty, max uint64, truncated frames).

## Does not cover

- JSON integers over `2^53` in non-protobuf APIs: see [verify-json-ids](../verify-json-ids/SKILL.md).
- REST `PATCH` tri-state semantics: see [port-partial-updates](../port-partial-updates/SKILL.md).
- Chunked streaming transport framing: see [port-streams](../port-streams/SKILL.md).
