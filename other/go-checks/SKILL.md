---
name: go-checks
description: Runs the checks of a Go module (go.mod). Use before committing Go changes.
---

# Go checks

1. Read AGENTS.md and README first: their commands win over this list.
2. Run `gofmt -l .` (must print nothing), `go vet ./...`, then `go test ./...`; add `-race` when the code is concurrent.
3. Keep `go.mod` and `go.sum` tidy (`go mod tidy`) only when dependencies changed.
4. Handle errors explicitly; no panics on input from outside the program.
5. Report what ran and what failed or was skipped.
