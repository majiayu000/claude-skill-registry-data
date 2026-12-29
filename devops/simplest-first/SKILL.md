---
name: simplest-first
description: Chooses a small implementation by testing existing behavior, available tools and a minimal new approach against the same requirement. Use before adding infrastructure or dependencies.
why: A familiar tool may already solve the hard part, or fail one essential case.
---

# Simplest First

Turn the request into an observable result and an input that would expose a bad shortcut. Include a failure case when a silent error would matter.

Look for a path already used in the project. Check a supported standard tool next. Consider an external dependency only if it fits the constraints on runtime, licensing, data access and maintenance. When judgment is unnecessary, prefer a deterministic operation.

Try the smallest credible route in an authorized scratch setting. Record the output and the first requirement it missed. Move on when a requirement fails. If a route works, stop expanding the design unless another stated constraint still needs testing.

Give the recommendation, the evidence, the tradeoff and the condition that would justify more machinery. Do not install packages or send data anywhere on the strength of this comparison alone.

## Example

For a first occurrence list, a set loses order. In Python 3.9, `list(dict.fromkeys(["b", "a", "b"]))` returns `["b", "a"]`. This works for strings. Revisit the approach for unhashable records.

### Optional CSV comparison

A comma-split shortcut works on simple unquoted rows, but not when commas or newlines are part of a field. Use the same fictional fixture, [quoted-cells.csv](examples/quoted-cells.csv), to compare that shortcut with Python's standard library in a scratch directory. From the skill folder run:

```sh
python3 examples/compare_csv.py
```

Expected output (row counts include the header; the displayed `\n` represents the newline inside one field):

```text
comma split: 4 rows (including header); matches expected: False
[['item', 'note', 'status'], ['paper', '"blue', ' green"', 'ready'], ['lamp', '"top'], ['shelf"', '']]
csv.reader: 3 rows (including header); matches expected: True
[['item', 'note', 'status'], ['paper', 'blue, green', 'ready'], ['lamp', 'top\nshelf', '']]
```

The shortcut splits a quoted comma into two fields and a quoted newline into two rows; the standard reader preserves both and the empty final field. The script checks the full expected rows, not just the count, and exits zero only when the standard reader passes and the shortcut fails. For ordinary CSV with a known dialect, the standard library is sufficient: keep the file's newlines intact and specify the dialect if it differs. Add separate checks for your required columns and values; parsing CSV alone does not validate them.
