---
name: port-partial-updates
description: Preserve omitted, explicit null and zero-value semantics when porting PATCH endpoints, merge-patch logic or partial config updates to Go structs. Use when the original distinguishes missing keys from null or empty values.
---

# Port Partial Updates (Omitted vs Null vs Zero)

Dynamic languages separate three states for a field: omitted (leave unchanged), `null` (clear the field), and a zero value like `""`, `0`, or `false` (set it to zero). Plain Go structs collapse all three into the zero value, and pointers still collapse omitted and `null` into `nil`.

## When to use

- Porting HTTP `PATCH` endpoints (RFC 7396 JSON Merge Patch) or partial update DTOs.
- Porting ORM update maps or config override mergers where explicit `null` clears a stored value.
- Debugging diffs where a Go port clears untouched fields or ignores `false`/`0`/`""` updates.

## Inspect the original

- Check whether omitted keys are ignored while explicit `null`/`None` clears nullable columns or returns a 400 validation error.
- Check whether empty string `""`, `0`, and `false` are valid updates that must overwrite non-zero values.
- Check how unknown keys are handled: ignored, rejected with 400/422, or preserved in a metadata blob.
- Check response serialization: does the original emit `"field": null` or omit the key?

## Go traps and fixes

1. **Plain values lose presence; `*T` loses explicit `null`.** With `Name *string`, both `{}` and `{"name": null}` decode to `Name == nil`. Use a generic tri-state wrapper whose `UnmarshalJSON` only runs when the JSON key is present.

```go
type PatchField[T any] struct {
	Present bool
	Null    bool
	Value   T
}

func (p *PatchField[T]) UnmarshalJSON(data []byte) error {
	p.Present = true
	if bytes.Equal(bytes.TrimSpace(data), []byte("null")) {
		p.Null = true
		var zero T
		p.Value = zero
		return nil
	}
	p.Null = false
	return json.Unmarshal(data, &p.Value)
}
```

2. **Apply only present fields, and respect explicit `null`.** Avoid `omitempty` when a response must keep explicit `0`, `false`, or `""` values.

```go
type UserPatch struct {
	DisplayName PatchField[string] `json:"display_name"`
	Bio         PatchField[string] `json:"bio"`
	Active      PatchField[bool]   `json:"active"`
}

func applyUserPatch(cur map[string]any, p UserPatch) {
	if p.DisplayName.Present && !p.DisplayName.Null {
		cur["display_name"] = p.DisplayName.Value
	}
	if p.Bio.Present {
		if p.Bio.Null {
			cur["bio"] = nil
		} else {
			cur["bio"] = p.Bio.Value
		}
	}
	if p.Active.Present && !p.Active.Null {
		cur["active"] = p.Active.Value
	}
}
```

## Prove it with go-anything

Record explicit cases for all three states (omitted, `null`, and zero value) and verify both unit and app behavior:

```sh
go-anything record ./go/users-go --inputs patch-cases.jsonl
go-anything diff ./go/users-go
go-anything app record --http --inputs http-patch-cases.jsonl . -- python3 server.py
go-anything app replay --http . --build ./go/app/app
go-anything gate ./go/users-go
```

## Checklist

- [ ] Every patchable field has recorded cases for omitted, explicit `null`, and zero (`""`, `0`, `false`).
- [ ] Non-nullable fields reject explicit `null` with the same status/error as the original.
- [ ] Setting a boolean to `false` or counter to `0` overwrites a truthy/non-zero stored value.
- [ ] Unknown keys match the original's policy (reject via `DisallowUnknownFields` or ignore).
- [ ] Response marshaling preserves required zero fields instead of dropping them with `omitempty`.

## Does not cover

- HTTP routing, headers, and status envelopes: see [port-http-service](../port-http-service/SKILL.md).
- Translating tri-state patches into SQL `UPDATE` statements: see [port-database-layer](../port-database-layer/SKILL.md).
- Proto3 field presence and `FieldMask`: see [port-protobuf](../port-protobuf/SKILL.md).
