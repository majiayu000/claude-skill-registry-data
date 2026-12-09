---
description: Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape.
disable-model-invocation: true
metadata:
    github-path: pstack/skills/architect
    github-ref: refs/heads/main
    github-repo: https://github.com/cursor/plugins
    github-repo-id: "1140229822"
    github-tree-sha: c251a8599b9d9bb90d366eae92f542ba3fe5c773
name: architect
---
# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the **arena** skill instead of sketching alone.
