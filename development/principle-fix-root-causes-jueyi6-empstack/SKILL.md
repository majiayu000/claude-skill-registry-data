---
name: principle-fix-root-causes
description: When debugging, fix where the system first went wrong.
disable-model-invocation: true
---

# Fix Root Causes

Fix the first place the system did something it should not do, or failed to handle a state it should handle, not the place the symptom showed up.

- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.
- Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.
- Fix the pattern, not the instance: find every place with the same fault.
- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.
