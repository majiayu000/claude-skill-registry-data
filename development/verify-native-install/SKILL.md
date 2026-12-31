---
name: verify-native-install
description: Verify that a Go shared library or binary installs and starts on every machine the original ran on - architecture, libc, missing compiler, code signing and the fallback. Use when shipping a port as an npm package, a wheel or a downloaded binary, or when it fails with "no such file", "exec format error" or "killed".
---

# Verify Native Install (Architecture, libc, Signing, Fallback)

The original was text that any interpreter could read. The port is machine code that fits one system, one processor and one C library. It works on the machine that built it, and the errors elsewhere mislead: a missing loader is reported as "no such file or directory" for a file that is there.

## When to use

- Publishing a ported unit for users who install with npm, pip or a download.
- The port loads on the build machine but not in Alpine, in an x64 Node on an arm64 Mac, or in CI.
- The app is as slow as before, because it quietly runs the original.

## Inspect the original

- List the platforms its users have: system, processor and C library (glibc or musl), and the oldest version of each.
- Find how it is installed: an install script that compiles, a prebuilt package per platform, or plain files? Are install scripts turned off anywhere (`--ignore-scripts`)?
- Find who loads the library: the processor that counts is that of the Node, Python or Java process, not of the machine.
- Decide what a user on an unsupported platform gets: the original, or an error that says so.

## Go traps and fixes

1. **Every ecosystem has its own names for platforms.** Node says `win32` and `x64`, Python says `AMD64`, `x86_64` or `aarch64`, Go says `windows` and `amd64`. Map them in one table, take the names from the process that loads the library, and refuse what is not in the table instead of guessing.

```go
func libraryTarget(hostOS, hostArch string, musl bool) (string, error) {
	systems := map[string]string{"darwin": "darwin", "linux": "linux", "win32": "windows", "windows": "windows"}
	arches := map[string]string{
		"x64": "amd64", "x86_64": "amd64", "amd64": "amd64",
		"arm64": "arm64", "aarch64": "arm64",
	}
	goos, goarch := systems[strings.ToLower(hostOS)], arches[strings.ToLower(hostArch)]
	if goos == "" || goarch == "" {
		return "", fmt.Errorf("no build for %s/%s", hostOS, hostArch)
	}
	if musl {
		return "", fmt.Errorf("no build for %s/%s with musl: this library needs glibc", hostOS, hostArch)
	}
	return goos + "-" + goarch, nil
}
```

2. **"no such file or directory" for a file that exists.** The system could not find the program's loader (a glibc binary on Alpine) or its interpreter. Look at the file before you tell the user that it is not installed. (For another processor, Linux says "exec format error" and macOS "bad CPU type in executable".)

```go
func explainStartFailure(path string, err error) string {
	_, statErr := os.Stat(path)
	switch {
	case errors.Is(err, fs.ErrNotExist) && statErr == nil:
		return "present, but its loader is missing: it was built for another C library"
	case errors.Is(err, fs.ErrNotExist):
		return "not installed"
	case errors.Is(err, syscall.ENOEXEC):
		return "built for another system or processor"
	case errors.Is(err, fs.ErrPermission):
		return "not executable, or blocked by the system"
	}
	return err.Error()
}
```

3. **Without a C compiler, Go leaves the cgo files out.** With `CGO_ENABLED=0`, or when cross-compiling, files that import "C" are skipped, and the build fails with an unrelated message or produces a library without its functions. Build each platform on its own runner.
4. **Copying over a signed file on macOS.** An arm64 Mac kills a program whose signature does not fit its bytes ("Killed: 9"), and the system may remember the old file. Write the new one beside it and rename, sign after the last change (`strip` breaks the signature), and test a downloaded copy, which carries the quarantine mark.
5. **A fallback hides all of this.** Set `GO_ANYTHING_MODE=new` in the install test, so a library that does not load is an error.

## Prove it with go-anything

```sh
go-anything doctor
go-anything build ./go/parser-go
go-anything package ./go/parser-go --dry-run
go-anything package ./go/parser-go
go-anything gate ./go/parser-go
GO_ANYTHING_MODE=new npm test
```

Then install the package on a clean machine or container of each platform you name, with no Go and no compiler on it, and run the last line there.

## Checklist

- [ ] Each supported platform was installed and started on that platform, not only built for it.
- [ ] An x64 host process on an arm64 machine loads the x64 library.
- [ ] Alpine either works, or gives a message that names musl.
- [ ] The install works offline after the download, and with install scripts turned off.
- [ ] The unsupported case was tried: the user gets the original or a clear error, as decided.

## Does not cover

- Proving that the port ran, call by call: see [verify-fallback](../verify-fallback/SKILL.md).
- Python extension modules and batching: see [port-python-extension](../port-python-extension/SKILL.md).
