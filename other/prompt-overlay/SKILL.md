---
name: prompt-overlay
description: "The person's system prompt overlay: what it is, its rules, or a line to change, cut or add in Claude's system prompt or a tool's description."
---

Asked for: $ARGUMENTS

Rules live in `~/.claude/empstack/prompt-overlay.md` (`EMPSTACK_OVERLAY_FILE` overrides the path). With `system prompt overlay: on` in `~/.claude/empstack/switches.md`, every request of a new session goes out with each rule applied; the original stays untouched.

Asked what it is or to see it: say in a line what it does, list each rule in the file as before → after (or deleted), and say whether the switch is on. With no file yet, offer an example from your own prompt.

To add a rule:

1. Find the text in your own system prompt or tool descriptions as you see them now, and copy it exactly, whole sentences, enough of it to occur only where meant. A rule replaces every occurrence.
2. Append a rule to the file, creating it if needed:

   ````
   find:
   ```
   <exact text>
   ```
   replace:
   ```
   <new text>
   ```
   ````

   An empty replace block deletes. To add, repeat the found text in the replace with the addition. Use a longer fence (```` or ~~~) when the text holds ```. Lines outside `find:`/`replace:` blocks are notes.
3. If the switch is off, ask whether to turn it on. Tell the person the rule applies from the next session. A rule that seems to do nothing did not match, usually because the text differs on that surface (desktop app or terminal).
