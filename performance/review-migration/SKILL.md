---
name: review-migration
description: Audit a Go port or whole-app migration before merge, enable or app lift using go-anything gate, map, log, rules and obligations. Use when reviewing migration PRs or signing off on production cut-over.
---

# Review a Go Migration Before Cut-Over

A migration is not proved by unit tests written alongside the Go port. It is proved by an untampered recording of the original, a passing `gate` with zero unreviewed waivers, a clean audit log, and verified 0% fallback.

## When to use

- Reviewing a pull request that adds, enables, or lifts a Go port module.
- Deciding whether a repository is ready for `go-anything enable` or `go-anything app lift`.
- Auditing `go/audit.jsonl`, `go/PORT_MAP.md`, `go/RULES.md`, and `go/OBLIGATIONS.json` before release.

## Inspect the original

- Run `go-anything map --check` to see if the original source changed after recordings were captured.
- Inspect `go/audit.jsonl` via `go-anything log` for any `"forced": true` enables, skipped gates, or reduced recording sizes.
- Inspect `known-diffs.jsonl`, `go/obligations-decisions.toml`, and `go/obligations-bindings.toml`: every waiver or accepted diff needs a concrete human reason.
- Check `port/port.go` and `go/app/` for `panic("TODO")`, swallowed errors (`_ = err`), `unsafe` usage, or silent fallback to the original.

## Go traps and fixes

1. **Silently swallowing errors where the original raises an exception.** A port that replaces an error check with `_ = err` can pass happy-path cases while diverging on invalid inputs. Return structured errors and record failing cases for every error path.
2. **Checking only happy-path recordings while leaving waivers or forced switches hidden.** Automate review assertions over the audit and error-handling boundary before approving cut-over.

```go
type AuditEntry struct {
	Command string `json:"command"`
	Module  string `json:"module"`
	Forced  bool   `json:"forced"`
}

func findForcedSwitches(lines [][]byte) ([]AuditEntry, error) {
	var forced []AuditEntry
	for _, line := range lines {
		if len(bytes.TrimSpace(line)) == 0 {
			continue
		}
		var e AuditEntry
		if err := json.Unmarshal(line, &e); err != nil {
			return nil, err
		}
		if e.Forced {
			forced = append(forced, e)
		}
	}
	return forced, nil
}
```

## Prove it with go-anything

Run the full read-only audit sequence from the repository root:

```sh
go-anything map --check .
go-anything log .
go-anything rules .
go-anything gate ./go/unit-go
go-anything report ./go/unit-go
go-anything obligations --check .
go-anything app drift .
```

Only after every check above is green and human waivers are reviewed should cut-over proceed:

```sh
go-anything app lift .
```

## Checklist

- [ ] `go-anything map --check` exits 0 (no stale or tampered recordings).
- [ ] `go-anything log` shows no unexplained `--force` enables or dropped recordings.
- [ ] `go-anything gate` passes on every ported unit (including held-out inputs, error paths, and unsafe audit).
- [ ] Every lesson learned during debugging is recorded in `go/RULES.md` via `go-anything rules --add`.
- [ ] `go-anything obligations --check` exits 0 and `go-anything app drift` reports zero drift.
- [ ] `go-anything report` shows fresh benchmark results (if speedup is claimed) and 0% fallback.

## Does not cover

- Confirming the Go port actually ran instead of falling back: see [verify-fallback](../verify-fallback/SKILL.md).
- Validating benchmark methodology: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
- Concurrency race and cancellation audits: see [verify-concurrency](../verify-concurrency/SKILL.md).
