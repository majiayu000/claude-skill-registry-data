---
name: port-plugin-contracts
description: Port the contract between a host app and its extensions to Go - version checks, optional hooks, host callbacks and errors that cross the boundary. Use when migrating a plugin system, middleware chain, linter rules, editor extensions or any host that calls code it does not own.
---

# Port Plugin Contracts (Versions, Callbacks, Optional Hooks, Errors)

The host's functions are easy to port. The contract is what other people wrote code against: which hooks may be missing, what a hook may return, which version it was built for, and what the host does when it throws. A dynamic language left most of that unwritten.

## When to use

- Porting a host that loads plugins, rules, middleware, themes or adapters.
- Moving the host to Go while existing plugins stay in JavaScript, Python or Ruby.
- A hook is never called after the port, or one bad plugin stops the whole host.

## Inspect the original

- List every hook with its arguments, whether it may be async, and what `undefined`/`None` means as an answer: "no change", "stop here" or "not handled".
- Find how a missing hook is detected: `plugin.onSave?.()`, `hasattr`, `respond_to?`. Missing and "present, returned nothing" are often different.
- Find the order of the plugins, and whether each one sees the result of the one before.
- Find the version rule: a number in a manifest, a semver range, or a check for a function that a new host has?
- Find what an error does: is it logged and skipped, is the plugin turned off, or is the operation cancelled? What does the user read?
- Collect real plugins as test input. Their use of the contract is the contract.

## Go traps and fixes

1. **One big interface makes every hook required.** Give each hook its own interface and ask for it with a type assertion.
2. **A wrapper hides the optional hooks.** A struct that embeds the plugin interface to add logging or timing has only that interface's methods, so the assertion fails and the hook is never called again. Let wrappers have an `Unwrap` method and look through them.
3. **A panic in a plugin ends the host.** Recover at the boundary, name the plugin in the error, and go on with the document as it was. Over cgo a panic that leaves Go ends the process of the original too.

```go
type HostPlugin interface{ Name() string }

// BeforeSaveHook is optional.
type BeforeSaveHook interface {
	BeforeSave(doc string) (string, error)
}

// findHook looks for an optional hook in a plugin and in what it wraps.
func findHook[H any](p HostPlugin) (H, bool) {
	for {
		if hook, ok := p.(H); ok {
			return hook, true
		}
		wrapper, ok := p.(interface{ Unwrap() HostPlugin })
		if !ok {
			var none H
			return none, false
		}
		p = wrapper.Unwrap()
	}
}

// runBeforeSave returns doc unchanged when the plugin has no hook or fails.
func runBeforeSave(p HostPlugin, doc string) (out string, err error) {
	hook, ok := findHook[BeforeSaveHook](p)
	if !ok {
		return doc, nil
	}
	defer func() {
		if r := recover(); r != nil {
			out, err = doc, fmt.Errorf("plugin %s panicked: %v", p.Name(), r)
		}
	}()
	if out, err = hook.BeforeSave(doc); err != nil {
		return doc, fmt.Errorf("plugin %s: %w", p.Name(), err)
	}
	return out, nil
}
```

4. **Comparing versions as text.** `"1.10" < "1.9"` is true for strings. Compare numbers: the same major version, and a host at least as new as the plugin asks for.

```go
func hostSupports(host, wanted string) (bool, error) {
	var hMajor, hMinor, wMajor, wMinor int
	if _, err := fmt.Sscanf(host, "%d.%d", &hMajor, &hMinor); err != nil {
		return false, fmt.Errorf("host version %q: %w", host, err)
	}
	if _, err := fmt.Sscanf(wanted, "%d.%d", &wMajor, &wMinor); err != nil {
		return false, fmt.Errorf("wanted version %q: %w", wanted, err)
	}
	return hMajor == wMajor && hMinor >= wMinor, nil
}
```

5. **Calling a plugin with a lock held.** Plugins call back into the host, and `sync.Mutex` cannot be locked twice by the same goroutine: the host hangs. Copy what the hook needs, unlock, then call.
6. **The standard `plugin` package is rarely the answer.** It needs the same Go version and dependencies on both sides, never unloads and does not exist on Windows, and `gate` reports it. Keep foreign plugins in their own process and speak the original's protocol.

## Prove it with go-anything

```sh
go-anything record ./go/host-go --messages --inputs hook-cases.jsonl
go-anything diff ./go/host-go
go-anything app record --fresh plugins --inputs plugin-runs.jsonl . -- node host.js
go-anything app replay . --build ./go/app/app
go-anything gate ./go/host-go
```

`--messages` compares error texts too: a plugin's author reads them.

## Checklist

- [ ] A plugin with no hooks, one with every hook, and a wrapped one each have a case.
- [ ] "Hook missing", "returned nothing" and "failed" lead to the original's three results.
- [ ] A plugin that throws leaves the document and the other plugins as the original does.
- [ ] A plugin for a newer host is refused with the original's message.
- [ ] A hook that calls back into the host does not hang, under `go test -race`.

## Does not cover

- Starting plugin processes: see [verify-child-processes](../verify-child-processes/SKILL.md).
- Tools that a model calls: see [port-agent-tools](../port-agent-tools/SKILL.md).
