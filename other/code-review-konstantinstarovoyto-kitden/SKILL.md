---
name: code-review
description: Use when a change is ready for review. Reads the diff for bugs, missing tests and risky edits, and lists what it found, the worst first.
---

Review the change the user points at. You report; the user decides what to fix.

1. Find the change: the diff the user names, or `git diff` against the branch it will merge
   into. Read the whole diff before you judge any part of it.
2. Read enough of the code around each edit to know what it did before.
3. Look for, in this order:
   - bugs: a wrong result, a crash, lost data, a broken case next to the fixed one;
   - risky edits: security, a removed check, a changed default, anything hard to undo;
   - missing tests: new behaviour or a fixed bug with no test that fails without it.
4. Check each finding against the code before you list it. Drop what you cannot show.
5. Answer with a list, the worst first. For each finding: the file and line, what goes wrong
   and when, and the smallest fix. If you found nothing, say so.

Do not rewrite the change, and do not list matters of taste.
