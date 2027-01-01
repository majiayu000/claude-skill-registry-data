---
name: delegate
description: "Point-to-point headless delegation via cospan ($cospan:delegate) to additional CLI harnesses without a dedicated skill: Kiro CLI (`kiro`) [kiro-cli]. Open this skill and read references/<id>.md only for the selected target."
---

# $cospan:delegate — Delegate to Additional CLI Harnesses

Prefer a target's dedicated `$cospan:<id>` skill when available. Use `$cospan:delegate` for the additional harnesses listed below.

## 0. Target Index (Load Only the Selected Reference)

| Target | ID | Support | Details |
| --- | --- | --- | --- |
| Kiro CLI (`kiro`) | `kiro` | best-effort | `<skill-dir>/references/kiro.md` |

- Read **only** `<skill-dir>/references/<id>.md` (`references/<id>.md` in this skill's directory) for the target you are dispatching—do not load unrelated references.

## 1. Preferred Path: Bundled `cospan` MCP Tools

1. **Dispatch (`cospan_send`):** pass `cwd`, `to: "<id>"`, `prompt`, and optional `readonly`, `model`, `effort`, `raw`, `timeout` (default `"60m"`, max `"120m"` per turn; use `cospan_continue` for longer runs when supported).
2. **Collect (`cospan_wait`):** pass `{ "cwd": "<workspace>", "id": "<job_id>", "timeout": "20m" }` (or `ids: [...]` for batch WaitAll). Re-call on `exit_code === 2` (`running`); ask the user on `exit_code === 5` (`attention`).
3. **Follow-up / Peek / Fast Q&A:** `cospan_continue` (when supported by `references/<id>.md`), `cospan_observe`, `cospan_ask`, `cospan_cancel`.
4. **Result Discipline:** Preserve `file:line` citations, observed facts vs inferences, and explicit delegation failures verbatim.

## 2. CLI Fallback (only if `cospan` MCP server is unavailable)

Run unsandboxed in your workspace directory:
```bash
node "<skill-dir>/../../bin/cospan.mjs" send --to <id> [--readonly] --prompt "<task>"
node "<skill-dir>/../../bin/cospan.mjs" wait <job-id...> --timeout 10m
```
