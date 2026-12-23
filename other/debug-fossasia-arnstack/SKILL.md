---
name: debug
description: Reproduce an unexpected result, isolate its cause and verify a minimal correction.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Debug

Adapted by arnstack from Superpowers for scoped assignments.

| Phase | Key Activities | Success Criteria |
|-------|---------------|------------------|
| **1. Root Cause** | Read errors, reproduce, check changes, gather evidence | Understand WHAT and WHY |
| **2. Pattern** | Find working examples, compare | Identify differences |
| **3. Hypothesis** | Form theory, test minimally | Confirmed or new hypothesis |
| **4. Implementation** | Create test, fix, verify | Bug resolved, tests pass |

Record the smallest failing input and the expected result. Check repository rules (`AGENTS.md`, `CLAUDE.md`, `.claude/rules/`) and any matching project-local skills (`.agents/skills/`, `.claude/skills/`) for repo-specific debugging or test commands. Trace the bad value back across each relevant boundary. Test one hypothesis at a time. If reproduction fails, return the missing evidence. After an authorized fix, recheck the failing case and a previously working path that shares the cause. Check for new side effects, especially on retries. In a read-only assignment stop at the diagnosis.
