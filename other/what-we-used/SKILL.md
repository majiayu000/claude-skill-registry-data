---
name: what-we-used
description: Updates the project's list of tools and libraries with real installed versions. Use after something new was installed or introduced.
argument-hint: "[what was added]"
---

Update the list of tools and libraries: $ARGUMENTS (if empty, find what is new from `git diff` and the manifests).

Find the list ("Project facts" `used-list`, or WHAT-WE-USED.md under docs/). Take versions from lock files or the tool
itself, never from memory. One short row per item: name, version, purpose, where used. Show the change; add it after a yes.
