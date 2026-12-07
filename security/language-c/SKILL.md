---
name: language-c
description: C ownership discipline, sanitizers, contiguous data, and measured systems performance. Use for C programs.
---

# C

## Defaults

- Who allocates frees; prefer stack/arenas for short-lived data.
- ASan/UBSan/TSan in CI for relevant targets; size_t discipline; check all syscalls.
- No homemade string/crypto APIs; prefer vetted libs already in the project.
- Explicit error codes; document ownership in API comments.

## Load from catalog

```text
rg '"language": "c"' packs/domains/coding/catalog/practices.jsonl
```

Priority pillars: `memory-lifetime`, `security-hardening`, `data-structures`, `concurrency-parallelism`, `error-handling`.

## Hot path

1. Profile before changing.
2. Contiguous arrays over pointer chasing; reduce syscalls; batch I/O.
3. Re-measure with the same fixture sizes.

## Pair with

`coding-practices-catalog`, `language-optimization`, `language-cpp` when C++ interop exists.
