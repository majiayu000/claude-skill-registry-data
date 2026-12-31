---
name: port-command-routing
description: Port the way an app turns typed words or keys into a command - subcommands, aliases, shortcuts, precedence and unknown commands. Use when migrating a CLI with nested commands, a REPL, a chat bot with slash commands or an editor's command palette and key bindings to Go.
---

# Port Command Routing (Aliases, Subcommands, Shortcuts, Precedence)

Routing decides which code runs, so a small difference is a big one: `rm` as an alias of `remote`, a user alias that hides a built-in command, an abbreviation that was accepted for years. Libraries differ here in rules that their users never read.

## When to use

- Moving a CLI from argparse, click, commander, yargs or Thor to `flag`, cobra or your own router.
- Porting slash commands, a REPL's commands or an editor's key bindings.
- A script that worked with the original now ends with "unknown command".

## Inspect the original

- Write the order of precedence down: built-in, alias of the app, alias of the user, plugin, program on `PATH`, abbreviation. Try each pair with the same name.
- Try abbreviations. argparse accepts any unambiguous start of a long option by default (`--verb` for `--verbose`); Go's `flag` and cobra do not.
- Try global options before, after and between the subcommands, and `--` in front of a word that looks like an option.
- Find what an alias may hold: one word, or a command with arguments? May it name another alias?
- Record an unknown command, an ambiguous one and no command at all: text, stream (stdout or stderr) and exit code.
- For keys: which binding wins when two match, and how long does a sequence like `g g` wait for its second key?

## Go traps and fixes

1. **Looking aliases up first.** Then a user's alias can hide a built-in command and break scripts. Ask for the built-in command first if the original does, and stop an alias that leads back to itself.
2. **Matching only the first word.** With `remote` and `remote add`, the longest match must win, and only the words after it are arguments.

```go
type CommandRouter struct {
	Commands map[string]bool     // "remote", "remote add"
	Aliases  map[string][]string // "ra": {"remote", "add"}
}

func (r CommandRouter) Resolve(args []string) (command string, rest []string, err error) {
	followed := map[string]bool{}
	for {
		for n := len(args); n > 0; n-- {
			if name := strings.Join(args[:n], " "); r.Commands[name] {
				return name, args[n:], nil
			}
		}
		if len(args) == 0 {
			return "", nil, errors.New("no command given")
		}
		expansion, ok := r.Aliases[args[0]]
		if !ok {
			return "", nil, fmt.Errorf("unknown command %q", args[0])
		}
		if followed[args[0]] {
			return "", nil, fmt.Errorf("alias %q leads back to itself", args[0])
		}
		followed[args[0]] = true
		args = slices.Concat(expansion, args[1:])
	}
}
```

3. **Choosing an abbreviation while ranging over a map.** Go's map order changes between runs, so `st` is `stash` today and `status` tomorrow. Collect every match, sort, and refuse more than one. An exact name always wins over a longer one.

```go
func expandAbbreviation(names []string, typed string) (string, error) {
	var matches []string
	for _, name := range names {
		if name == typed {
			return name, nil
		}
		if typed != "" && strings.HasPrefix(name, typed) {
			matches = append(matches, name)
		}
	}
	sort.Strings(matches)
	switch len(matches) {
	case 0:
		return "", fmt.Errorf("unknown command %q", typed)
	case 1:
		return matches[0], nil
	}
	return "", fmt.Errorf("%q is ambiguous: %s", typed, strings.Join(matches, ", "))
}
```

4. **`flag.Parse` stops at the first word that is not an option.** `tool build --fast` leaves `--fast` unread by the outer set. Parse again with the subcommand's own `flag.FlagSet`, or use a parser that mixes options and words as the original did.
5. **Exit codes for a wrong command.** `flag.ExitOnError` ends with 2, a cobra program with what its `main` chooses. Set the original's code on purpose, and print where the original prints.

## Prove it with go-anything

```sh
go-anything obligations . --write
go-anything app record --inputs routing.jsonl . -- python3 cli.py
go-anything app front-door .
go-anything app wire . remote-go --command remote
go-anything app replay . --build ./go/app/app
go-anything obligations . --check
```

In `routing.jsonl`, give each alias, abbreviation, wrong spelling and position of a global option its own line. A front door sends commands that are not ported yet to the original, so port one command at a time.

## Checklist

- [ ] Every command and alias in the original's help has a case, hidden ones too.
- [ ] A name that is both an alias and a command runs what the original runs.
- [ ] Unknown, ambiguous and empty commands match in text, stream and exit code.
- [ ] The same input gives the same route in 100 runs.
- [ ] Shell completion offers the same names.

## Does not cover

- Exit codes, stdin and output of one command: see [port-cli](../port-cli/SKILL.md).
- Routes of an HTTP server: see [port-http-service](../port-http-service/SKILL.md).
