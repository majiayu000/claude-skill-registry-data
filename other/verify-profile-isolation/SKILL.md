---
name: verify-profile-isolation
description: Keep user profiles and workspaces apart in a Go port - config and cache paths, lock files, process environment and package-level state. Use when porting a tool with --profile, several accounts, workspaces, or tests that must not touch the real home folder.
---

# Verify Profile Isolation (Paths, Caches, Locks, Environment)

Two profiles that share one path look fine until the second one is opened. The usual leaks in a Go port are a folder name that two profiles map to, a path computed once at package level before `--profile` was read, and an environment slice that two goroutines append to.

## When to use

- Porting a CLI, editor or desktop app that keeps several accounts, profiles or workspaces.
- One profile shows another one's settings, cache or login, or fails because the other holds its lock.
- Tests of the port read or change files in the developer's own home folder.

## Inspect the original

- List every path that depends on the profile (settings, cache, state, sockets, lock, log) and every one that is shared on purpose.
- Find the library that picked the base folder (`platformdirs`, `env-paths`, Electron's `userData`) and the variables it honors, such as `XDG_CONFIG_HOME` and `APPDATA`.
- Find how a profile's name becomes a folder name: which characters are replaced, and what happens to `..`, an empty name and a different letter case.
- Find the order: command line, then environment, then config file, then default? Which one wins?
- Find what the lock covers (one profile or the whole app) and what happens when its owner is dead.

## Go traps and fixes

1. **`os.UserConfigDir` is not the folder the original used.** On macOS it answers `~/Library/Application Support`, where many command-line tools use `~/.config`. Compute the original's path and keep its order of variables; otherwise every user starts with no settings.
2. **Cleaning a profile name maps two profiles to one folder.** `a/b` and `a_b` become the same after a replace, and `Work` and `work` are the same folder on a case-insensitive disk. Add a short hash whenever the folder name does not say everything the profile name said. Where both programs share the folders, keep the original's rule instead and refuse the names that collide.

```go
func profileFolder(profile string) (string, error) {
	if profile == "" || profile == "." || profile == ".." {
		return "", fmt.Errorf("invalid profile name %q", profile)
	}
	clean := strings.Map(func(r rune) rune {
		if r >= 'a' && r <= 'z' || r >= '0' && r <= '9' || r == '-' || r == '_' {
			return r
		}
		return '_'
	}, strings.ToLower(profile))
	if clean == profile {
		return clean, nil
	}
	sum := sha256.Sum256([]byte(profile))
	return clean + "-" + hex.EncodeToString(sum[:4]), nil
}
```

3. **`append(base, ...)` can write into another profile's environment.** When `base` has spare capacity, both results share one array and the second append overwrites the first. `os.Setenv` is worse: it changes the whole process. Build a new slice for each child and set it as `cmd.Env`.

```go
func childEnv(base []string, profile string) []string {
	return append(slices.Clone(base), "APP_PROFILE="+profile)
}
```

4. **`var configPath = filepath.Join(home(), ...)` at package level runs before `main`.** It ignores flags and a test's `t.Setenv("HOME", ...)`. Put the paths in a struct that `main` builds once the profile is known, and pass it down.
5. **A lock file made with `O_EXCL` survives a crash.** Check how the original decides that a lock is stale (a process id, an age, a lock the system drops when the process dies) and keep the same rule, one lock per profile.

## Prove it with go-anything

Record the same command under two profiles, with the names that are easy to confuse, and give each case its own environment (`{"name": "work", "args": ["show"], "env": {"APP_PROFILE": "work"}}`):

```sh
go-anything app record --fresh profiles --inputs profiles.jsonl . -- python3 app.py
go-anything app replay . --build ./go/app/app
go-anything obligations . --write
go-anything record ./go/paths-go --inputs profile-names.jsonl
go-anything gate ./go/paths-go
```

The ledger that `obligations` writes lists the environment variables the original reads: each one needs a case.

## Checklist

- [ ] Every path comes from one struct made after the flags were read; no package-level path is left.
- [ ] `a/b`, `a_b`, `Work`, `work`, `..` and an empty name each have a recorded case.
- [ ] Two profiles run at the same time and neither waits for the other's lock.
- [ ] No child process sees another profile's variables; `os.Setenv` is not called after start.
- [ ] The tests run with a temporary home and leave the real one unchanged.

## Does not cover

- Which entry of a shared cache is stale: see [verify-cache-locale](../verify-cache-locale/SKILL.md).
- Atomic saves inside a profile: see [verify-file-state](../verify-file-state/SKILL.md).
- Starting the child process itself: see [verify-child-processes](../verify-child-processes/SKILL.md).
