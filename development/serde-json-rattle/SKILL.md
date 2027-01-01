---
name: serde_json-rattle
description: Read and write owned JSON in Rattle with a proved value round trip, inspect decoded fields, or borrow exact raw text.
license: GPL-3.0-only
---

# Working with JSON

Choose `//json_value:json_value` to decode and write. Add `//json_view:json_view` for navigation.
In a consuming project prefix these labels with `@serde_json_rattle`.

1. Bound input size and object width. Duplicate resolution can require cubic work.
2. Call `json_value::from_slice(bytes)` or `json_value::from_str(text)`. Handle `None` explicitly.
   A lone escaped surrogate fails. Repeated decoded keys keep the last value at the first position.
3. Use `json_view::root(&value)`, then `get(key)` or `index(i)`. Test `kind()` and use
   `as_str()`, `as_bool()` or `as_number_str()`. Numeric payloads retain spelling. Check ranges
   separately. The navigation layer is tested.
4. Write with `json_value::to_vec(&value)`. The [checked caller](../../tests/readback/src/main.rt)
   demonstrates the round trip for any owned value. It preserves decoded contents and order.
   Escapes, whitespace and duplicate occurrences may change.
5. For a constructed value, pass decoded tokens to `json_value::from_tokens` as described in
   the [API](../../README.md#api). Keep the invariant and the [readback theorem](../../json_value/specs/Lib.antt).

## Borrowing raw JSON

Use `serde_json::from_slice` for bytes or `serde_json::from_str` for text. Both functions return a borrowed
`RawValue` or `Error`. Call `get()` to read the original value without its surrounding whitespace.
`is_valid` takes text and reports syntax alone. Keep the input alive while using the result.

1. Start with [the checked caller](../../example/src/main.rt). Match both branches of the result.
2. For byte input, import `IsUtf8`, `accepts` and `trimmed` from `Rattle.serde_json.specs`.
   A successful parse establishes all three. An error excludes simultaneous UTF-8 validity and syntax acceptance.
3. Treat duplicate keys and escaped unpaired surrogates as possible even on success. Do not use this port to
   deserialize a schema, normalize numbers, canonicalize values or sanitize untrusted data.
4. Preserve the contracts when extending the scanner. Compare changed rules with RFC 8259, add cases in
   [the oracle](../../tests/oracle/src/main.rs), regenerate vectors and run the [quickstart](../../README.md#quickstart)
   on x86-64 Linux. A `.dev` run has no proof verdict.

Read [SOUNDNESS.md](../../SOUNDNESS.md) before making claims. This is unaudited research software.
