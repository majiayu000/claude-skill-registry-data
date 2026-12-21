---
name: explain-code
description: Explain how code works, where something belongs, and why it was built that way, with citations from the code and its history. Use for "how does X work", "walk me through", "where should this live", "why is it like this", "why did we pick Y", or before changing unfamiliar code.
metadata:
  stage: understand
---

# Explain code

Read-only. If the scope is unclear, state your reading of it and explore. The user
can redirect.

## How

Trace the real path from the entry point to the result. Write for a senior engineer
who is new to this area and should be able to start working in it:

- **Overview:** what it is and the problem it solves.
- **Key concepts:** the few types and ideas everything hangs on.
- **How it works:** what happens, in order, when a user does the thing.
- **Where things live:** files, with `path:line`.
- **Gotchas:** what would surprise someone changing it.

For "where should this live", name the module that already owns the concept.

## Why

Answer from the record, not the code: read the commits and pull request discussions
that introduced the target and each later change, then `.agents/decisions/` and
feature specs.

Cite what the authors wrote, mark your own inferences as inferences, and say what
the record does not answer. A plausible reason without a source is a guess.

## Output

The answer first, in a sentence or two. Then only the sections that help. Skip
anything the reader already knows.
