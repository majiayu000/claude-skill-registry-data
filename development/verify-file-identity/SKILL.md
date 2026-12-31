---
name: verify-file-identity
description: Decide correctly whether two paths, or one path at two times, are the same file in a Go port - renames, symlinks, hard links, inodes, case-insensitive disks and watchers. Use when porting file watchers, log followers, sync tools, build caches or editors that open a file once per window.
---

# Verify File Identity (Renames, Symlinks, Inodes, Case, Watchers)

A path is a name, not a file. Most editors save by writing a new file and renaming it over the old one, so the same path is a different file after each save. One file can also have many names: a symlink, a hard link, another letter case on macOS and Windows.

## When to use

- Porting `tail -F`, a file watcher, a sync or backup tool, a module cache or "is this file already open?".
- The watcher works for the first save and is silent after it.
- One file is processed twice, or two files are taken for one.

## Inspect the original

- Find what it compares: the text of the path, the resolved path (`realpath`), or device and inode (`st_dev`, `st_ino`, `fs.Stats.ino`)?
- Find whether it follows symlinks when it lists, reads, copies and deletes. These can differ within one program.
- Find what it watches: the file or its folder? Which events does it join into one, and over how long?
- Find what it does with a name that differs only by case or by Unicode form (`e` with an accent as one code point or two).
- Find what it does when the file is gone for a moment between a delete and a create.

## Go traps and fixes

1. **Comparing path strings.** `filepath.Clean` does not look at the disk: `./a`, a symlink to it and `A` on a case-insensitive disk stay different. `os.SameFile` compares what the system says. Use `os.Stat` to follow a link and `os.Lstat` for the link itself.

```go
func sameTarget(a, b string) (bool, error) {
	ia, err := os.Stat(a)
	if err != nil {
		return false, err
	}
	ib, err := os.Stat(b)
	if err != nil {
		return false, err
	}
	return os.SameFile(ia, ib), nil
}
```

2. **An open file stays the old file after a rename.** A follower that only checks whether the size shrank misses a replacement of the same size or larger. Compare the open file with what the path names now, and check for truncation only when they are the same.

```go
type FileChange string

const (
	FileSame      FileChange = "same"
	FileReplaced  FileChange = "replaced"  // open the path again, read from 0
	FileTruncated FileChange = "truncated" // same file, read from 0
	FileGone      FileChange = "gone"      // may come back: try again
)

func compareWithOpen(path string, open *os.File, readUpTo int64) (FileChange, error) {
	held, err := open.Stat()
	if err != nil {
		return "", err
	}
	now, err := os.Stat(path)
	switch {
	case errors.Is(err, fs.ErrNotExist):
		return FileGone, nil
	case err != nil:
		return "", err
	case !os.SameFile(held, now):
		return FileReplaced, nil
	case now.Size() < readUpTo:
		return FileTruncated, nil
	}
	return FileSame, nil
}
```

3. **A watch on the file ends with its inode.** inotify and kqueue follow the file they were given, not its name, so after a save by rename they report nothing more. Watch the folder and filter by name.
4. **An inode number is not an identity over time.** The system gives the number of a deleted file to a new one. When you store an identity on disk, store device, inode, size and modification time together, and treat any difference as another file.
5. **A rename that changes only the case.** On a case-insensitive disk the target "exists" and is the file itself. Check `os.SameFile` before you refuse to overwrite it.
6. **`filepath.WalkDir` does not follow symlinks.** If the original did, follow them yourself and remember the folders you were in, or a link to a parent never ends.

## Prove it with go-anything

Build the names in the recorded folder, then let the cases touch them:

```sh
go-anything app record --fresh tree --inputs identity-cases.jsonl . -- python3 sync.py
go-anything app replay . --build ./go/app/app
go-anything rules . --add "A symlink is copied as a link, never followed."
go-anything gate ./go/sync-go
```

Run the replay on a case-sensitive disk and on a case-insensitive one: the recording holds the answers of the disk it was made on.

## Checklist

- [ ] Saving with an editor that renames is seen every time, not only the first.
- [ ] A symlink, a hard link and a second letter case are each a test, with the original's answer.
- [ ] A symlink to a parent folder does not hang the port.
- [ ] A rename from `readme` to `README` works on macOS.
- [ ] A file that is missing for a moment is not reported as deleted, unless the original does so.

## Does not cover

- Saving a file without cutting it: see [verify-file-state](../verify-file-state/SKILL.md).
- Batching many events, and idle cost: see [verify-idle-work](../verify-idle-work/SKILL.md).
