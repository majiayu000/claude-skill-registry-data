---
name: user-documentation
description: How to write end-user documentation for CANdb Studio - audience, structure (tutorial, how-to, reference, troubleshooting), style, screenshots, per-feature page template, and keeping docs true to behaviour. Use when writing README sections, docs/user pages, release notes or in-product text.
---

# End-user documentation

**Audience**: engineers who know CAN and DBC concepts but not this tool. Do not explain what CAN is; do explain what a button does, in their vocabulary.

## Structure (`docs/user/`)
- `getting-started.md` - install, open a DBC, first edit, first connection (virtual bus: no hardware needed). Under 10 minutes, every step has an expected result.
- `guides/` - task-based how-tos: *Create a message and signals*, *Edit value tables*, *Connect an adapter*, *Monitor and decode*, *Record and replay*, *Open a BLF*, *Compare two DBCs*.
- `reference/` - settings, commands, keyboard shortcuts, DBC feature support matrix (what is parsed, preserved, unsupported), adapter matrix (OS, driver, FD, timestamps).
- `troubleshooting.md` - symptom -> cause -> fix tables.
- `concepts/` - short explanations specific to this tool (signal pool, unlinked signals, active database).
- `glossary.md` - single source of terminology (matches the UI).

## Page template (how-to)
```
# <Verb> <object>            (e.g. "Connect to a CANsub")
One sentence: what you will achieve and when you need it.
## Before you start          prerequisites, versions, permissions
## Steps                     numbered; one action each; UI labels in **bold**; expected result after key steps
## Verify                    how to know it worked
## Troubleshooting           top 2-3 problems, linked
## See also
```

## Style
Second person, imperative, present tense. Short sentences. One idea per paragraph. Exact UI strings. Keyboard shortcuts for both platforms (`Ctrl+K` / `Cmd+K`). Warnings (`> **Warning**`) only for data loss or bus-affecting actions - and say what to do instead. Use real CAN examples (ID `0x123`, signal `EngineSpeed`, 8 bytes) that users can copy.

## Truthfulness rules
- Document only what the code or tests demonstrate; mark planned features with "Planned" and link the OpenSpec change.
- State limitations plainly (fixed 500 kbit/s arbitration, SocketCAN not implemented).
- Update docs in the same PR as behaviour changes; the PR checklist asks.
- Screenshots: only when they carry information; dark theme + light theme parity; no customer data; alt text always.

## Release notes
User-visible language: what you can now do, what changed, what to watch. Group: Added / Changed / Fixed / Security. Link issues. Keep `CHANGELOG.md` in Keep a Changelog format.
