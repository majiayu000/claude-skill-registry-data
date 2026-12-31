---
name: verify-session-restore
description: Port and verify code that brings a session back after a restart or crash - open windows, tabs, unsaved drafts and half-written state files. Use when porting an editor, terminal, browser-like shell or any app that reopens where the user left off.
---

# Verify Session Restore (Windows, Drafts, Half-Written State)

A restore path runs rarely, on the worst input the app ever sees: a file that a crash cut in half, an entry from a newer version, a draft whose document is gone. The original has usually learned to lose one entry and keep the rest. A Go port that decodes the whole file into one struct loses everything on the first bad byte.

## When to use

- Porting the code that saves and reopens windows, tabs, panes, scroll positions or unsaved drafts.
- The port starts empty after a crash, although the original brings the last session back.
- Closed windows come back, or a good session file is empty after a start that failed.

## Inspect the original

- List the files of one session: the index, a file per draft, the previous copy. Note the order they are written in, because a crash leaves the first ones new and the last ones old.
- Find what happens to one bad entry: is it skipped, replaced by an empty window, or does it stop the restore?
- Find when the first save after a start runs, and whether it can run before the restore has finished.
- Check whether "no windows" is a valid session. A user who closed everything must not get yesterday's windows back.
- Check what a version newer than the program does: refuse, read what it knows, or start fresh and keep the file.

## Go traps and fixes

1. **`json.Unmarshal` into `[]Window` is all or nothing.** One window with a string where a number belongs fails the whole call. Decode the list as `[]json.RawMessage`, then each entry on its own, and say which ones were dropped. Take an older copy only when the newer one does not parse, never because its list is empty.

```go
type SessionWindow struct {
	ID    string `json:"id"`
	Path  string `json:"path"`
	Draft string `json:"draft,omitempty"`
}

// restoreSession reads the newest copy that parses. dropped names the entries it could not use.
func restoreSession(newestFirst ...[]byte) (windows []SessionWindow, dropped []string, err error) {
	for _, raw := range newestFirst {
		var file struct {
			Windows []json.RawMessage `json:"windows"`
		}
		if err = json.Unmarshal(raw, &file); err != nil {
			continue
		}
		for i, entry := range file.Windows {
			var w SessionWindow
			if e := json.Unmarshal(entry, &w); e != nil || w.ID == "" {
				dropped = append(dropped, fmt.Sprintf("window %d", i))
				continue
			}
			windows = append(windows, w)
		}
		return windows, dropped, nil
	}
	return nil, nil, fmt.Errorf("no copy of the session can be read: %w", err)
}
```

2. **An autosave goroutine that starts with the app saves the empty session over the good one.** In the original, one event loop often made this order impossible. In Go the timer and the restore run side by side, so the order must be written down: refuse to save until the restore has finished.

```go
var errNotRestored = errors.New("session not restored yet: nothing saved")

type SessionSaver struct {
	mu       sync.Mutex
	restored bool
	Write    func([]byte) error
}

func (s *SessionSaver) Restored() { s.mu.Lock(); s.restored = true; s.mu.Unlock() }

func (s *SessionSaver) Save(state []byte) error {
	s.mu.Lock()
	defer s.mu.Unlock()
	if !s.restored {
		return errNotRestored
	}
	return s.Write(state)
}
```

3. **`defer save()` does not run on `os.Exit`, `log.Fatal` or a signal.** Where the original saves in an exit handler, call the save before the exit and handle SIGTERM with `signal.NotifyContext`.

## Prove it with go-anything

Make one case per state a crash can leave. In the `--inputs` file, `files` writes what the crash left and `remove` takes a file away, for example `{"name": "cut-short", "args": ["open"], "files": {"session.json": "{\"windows\": [", "session.json.prev": "{\"windows\": []}"}}`:

```sh
go-anything app record --fresh session.json --inputs crash-states.jsonl . -- node app.js
go-anything app replay . --build ./go/app/app
go-anything record ./go/session-go --inputs session-files.jsonl
go-anything diff ./go/session-go
go-anything gate ./go/session-go
```

## Checklist

- [ ] A file cut at any byte restores what the original restores, and never panics.
- [ ] One bad entry costs one entry, and an empty list stays empty.
- [ ] A draft without its document, and a document without its draft, are both recorded cases.
- [ ] Nothing is written before the restore has finished, and a failed restore leaves the old file in place.
- [ ] A session saved by the original opens in the port, and the other way round.

## Does not cover

- Writing one file so that a crash cannot cut it: see [verify-file-state](../verify-file-state/SKILL.md).
- Where each user's session lives: see [verify-profile-isolation](../verify-profile-isolation/SKILL.md).
- When buffered writes reach the disk: see [verify-async-writes](../verify-async-writes/SKILL.md).
