---
name: dotnet-deep-debug
description: Use when debugging deep .NET code on Linux that has no logger or console access and you need to observe a condition from outside the process (temporary Debug.WriteLine probes read via journalctl).
---

Add temporary `Debug.WriteLine("DBG(<tag>) <facts>")` probes (tag = any short distinctive string; Debug builds only, use `Trace.WriteLine` for Release), run the app, and read them with `journalctl -t dotnet -o cat --since -2min | grep 'DBG(<tag>)'` (or `-f` to follow; identifier is the process/apphost name). On Linux they go to syslog without any setup.

When the session ends, remove every probe: `grep -rn 'DBG(<tag>)' --include=*.cs .`, delete those lines, and re-grep to confirm none remain.
