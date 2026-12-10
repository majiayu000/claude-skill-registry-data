---
name: binary-analysis
description: "Perform authorized reverse engineering of a local binary to recover compatibility or diagnose a build, ABI, loader, or format mismatch."
license: MIT
---

# Authorized binary analysis

- Establish the artifact's owner, permitted inspection, version, hash, file format, and target architecture. Use local copies and recorded sample provenance.
- Begin with read-only metadata from tools already available. Record what headers, symbols, imports, and package metadata actually establish. If an artifact is unknown or suspicious, leave it unexecuted and preserve it.
- Answer a specific compatibility question, such as why a supported build rejects a documented format version. Cross-check tool output with source, public format documentation, or another known-good build. Treat decompiler output as an interpretation.
- Keep artifacts, filenames with private data, and intermediate analysis local. Escalate findings that require access, a debugger, or a test environment outside the authorized scope.
- Verify the conclusion with a documented input or a build you own. Report the observed mismatch, compatibility repair or workaround, and what remains uncertain.
