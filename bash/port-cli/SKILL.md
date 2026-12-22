---
name: port-cli
description: Port a command-line tool from Python, Node, Ruby or shell scripts to Go while keeping flags, exit codes, stdout/stderr separation and stdin behavior identical. Use when migrating CLI subcommands or lifting a whole CLI app to Go.
---

# Port a CLI Application to Go

CLI callers depend on exit codes, exact stdout bytes (for pipes), stderr diagnostics, flag ordering, and environment variables. Record the original from the outside with `app record` and port one subcommand at a time behind `app front-door`.

## When to use

- Porting an argparse, Click, Typer, commander, yargs or Thor CLI tool to a single Go binary.
- Wiring subcommands into `go/app` and verifying zero behavior drift before `app lift`.
- Fixing exit code, flag parsing, or stdout/stderr mismatches during `app replay`.

## Inspect the original

- Inventory every subcommand, short/long flag, boolean negation (`--no-color`), repeatable flag, environment variable fallback, and config file path.
- Check exit codes: success (`0`), runtime/domain failure (`1`), usage/flag parse error (`2`), or custom codes.
- Check what goes to stdout vs stderr, whether `-` means stdin/stdout, and how `--` stops flag parsing.
- Check whether output changes when stdout is a TTY vs a pipe (`NO_COLOR`, column width, progress bars).

## Go traps and fixes

1. **Stdlib `flag` stops at the first positional argument.** `cmd file.txt -v` leaves `-v` unparsed as a positional argument in `flag.FlagSet`. Either document/match POSIX order or parse flags with a loop that handles `--` explicitly, and send usage errors to `stderr` with exit code 2.
2. **Mixing errors into stdout or ignoring write errors.** Never call `fmt.Println` for diagnostics; inject `stdout`/`stderr` writers so commands stay testable and exit codes remain explicit.

```go
type cliResult struct {
	ExitCode int
}

func runCLI(args []string, stdin io.Reader, stdout, stderr io.Writer) cliResult {
	fs := flag.NewFlagSet("tool", flag.ContinueOnError)
	fs.SetOutput(stderr)
	upper := fs.Bool("upper", false, "uppercase input")
	if err := fs.Parse(args); err != nil {
		return cliResult{ExitCode: 2}
	}
	src := stdin
	if fs.NArg() > 0 && fs.Arg(0) != "-" {
		f, err := os.Open(fs.Arg(0))
		if err != nil {
			fmt.Fprintf(stderr, "open %s: %v\n", fs.Arg(0), err)
			return cliResult{ExitCode: 1}
		}
		defer f.Close()
		src = f
	}
	data, err := io.ReadAll(src)
	if err != nil {
		fmt.Fprintf(stderr, "read: %v\n", err)
		return cliResult{ExitCode: 1}
	}
	if *upper {
		data = bytes.ToUpper(data)
	}
	if _, err := stdout.Write(data); err != nil {
		fmt.Fprintf(stderr, "write: %v\n", err)
		return cliResult{ExitCode: 1}
	}
	return cliResult{ExitCode: 0}
}
```

## Prove it with go-anything

Record the original CLI on its documented examples, semantic traps, and custom `--inputs`, then scaffold and wire subcommands one by one:

```sh
go-anything obligations --write .
go-anything app record --inputs cli-cases.jsonl . -- python3 cli.py
go-anything app front-door .
go-anything app wire . fmt-go --command format
go-anything app replay . --build ./go/app/app
go-anything app drift .
```

Once every subcommand passes with 0% fallback and `obligations --check` is clear, lift to pure Go:

```sh
go-anything obligations --check .
go-anything app lift .
```

## Checklist

- [ ] Exit codes match the original for success, runtime errors, and invalid flags.
- [ ] Diagnostics and help on error go to stderr, never polluting stdout pipes.
- [ ] `-` reads stdin (when supported by original) and `--` terminates option parsing.
- [ ] Non-TTY output is deterministic (no ANSI escapes or terminal-width wrapping unless requested).
- [ ] `go-anything app replay` and `go-anything app drift` pass with 0 mismatches.

## Does not cover

- Spawning child processes and signal propagation: see [verify-child-processes](../verify-child-processes/SKILL.md).
- Stateful config/cache files and atomic saves: see [verify-file-state](../verify-file-state/SKILL.md).
- Streaming large UTF-8 inputs across chunks: see [port-streams](../port-streams/SKILL.md).
