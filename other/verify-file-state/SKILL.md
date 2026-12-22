---
name: verify-file-state
description: Port and verify code that persists local files, caches, configs or JSON state with atomic saves, case-insensitive filesystem safety and schema upgrades. Use when a ported tool reads, writes or migrates files on disk.
---

# Verify File State (Atomic Save, Case-Insensitive Paths and Upgrades)

Local file state fails in production in three classic ways: a crash mid-write truncates a config file, two keys like `Config.json` and `config.json` collide on macOS/Windows, or an upgrade overwrites a newer schema and drops unknown fields.

## When to use

- Porting CLIs, caches, editors, lockfile managers, or local databases that persist state on disk.
- Debugging corrupted/empty state files, cross-device `os.Rename` errors (`EXDEV`), or macOS vs Linux path diffs.
- Upgrading stored JSON/TOML state formats without losing fields written by another version.

## Inspect the original

- List every file and directory the original creates, reads, renames, or deletes (including temp files and lockfiles).
- Check file permissions (`0600` for secrets/configs vs `0644` for public outputs) and symlink behavior.
- Check path normalization: does the original treat keys case-sensitively, normalize Unicode, or reject `..` traversal?
- Check state versioning: how does the original read v1 files and what happens when it sees unknown future fields?

## Go traps and fixes

1. **`os.WriteFile` truncates in place.** A crash or kill during write leaves a zero-byte or half-written file. Create the temp file in the **same directory** as the target (never `os.TempDir()`, which may be on another mount and fail `os.Rename` with `EXDEV`), `Sync`, `Close`, then `os.Rename`.

```go
func writeFileAtomic(path string, data []byte, perm os.FileMode) error {
	dir := filepath.Dir(path)
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	tmp, err := os.CreateTemp(dir, ".tmp-*")
	if err != nil {
		return err
	}
	tmpName := tmp.Name()
	cleanup := true
	defer func() {
		if cleanup {
			_ = os.Remove(tmpName)
		}
	}()
	if err := tmp.Chmod(perm); err != nil {
		_ = tmp.Close()
		return err
	}
	if _, err := tmp.Write(data); err != nil {
		_ = tmp.Close()
		return err
	}
	if err := tmp.Sync(); err != nil {
		_ = tmp.Close()
		return err
	}
	if err := tmp.Close(); err != nil {
		return err
	}
	if err := os.Rename(tmpName, path); err != nil {
		return err
	}
	cleanup = false
	return nil
}
```

2. **Case-insensitive path collisions and schema upgrade data loss.** Normalize logical names with `strings.ToLower` when detecting case-insensitive collisions on macOS/Windows, and unmarshal into `map[string]json.RawMessage` when upgrading schemas so unknown fields survive intact.

```go
func hasCaseCollision(names []string) (string, bool) {
	seen := make(map[string]string, len(names))
	for _, n := range names {
		key := strings.ToLower(filepath.Clean(n))
		if prev, ok := seen[key]; ok && prev != n {
			return prev + " vs " + n, true
		}
		seen[key] = n
	}
	return "", false
}
```

## Prove it with go-anything

Snapshot stateful directories with `--fresh` so every recorded case starts from an identical clean filesystem copy:

```sh
go-anything app record --fresh state.json --inputs state-cases.jsonl . -- python3 app.py
go-anything app replay . --build ./go/app/app
go-anything app drift .
go-anything gate ./go/state-go
```

## Checklist

- [ ] State writes use temp-file in the target directory + `Sync` + `Close` + `os.Rename`.
- [ ] Existing file permissions (e.g. `0600`) and symlink targets are preserved where expected.
- [ ] Logical filenames are checked for case-insensitive collisions and path traversal (`..`).
- [ ] Schema upgrades migrate old versions cleanly and preserve unknown fields.
- [ ] `go-anything app record --fresh` and `app replay` verify identical final files on disk.

## Does not cover

- SQLite/SQL transactional storage: see [port-database-layer](../port-database-layer/SKILL.md).
- Streaming large files across chunks: see [port-streams](../port-streams/SKILL.md).
