---
name: readback-handoff
description: Use at the end of each PR or chunk of work, or after two failed attempts at the same gate, to write a handoff note so the next session starts fresh without the old context.
---
# readback-handoff

Long sessions carry old context on every call. End the session at a chunk boundary and leave a note.

## Steps
1. Run `git status` and `git log -3` yourself. Write the note from what you verified now, not from memory.
2. Record the state: branch, last commit, tier, review round and cap, what the gates last reported (command and result).
3. Record decisions and the reason, and approaches tried and rejected.
4. Record the issues list, tagged BROKEN, RISK, NOT DONE, UNKNOWN.
5. Record the next step as one concrete action and the exact command that proves it done.
6. Mark facts that belong to this machine (paths, installed versions) as per-machine.
7. Save the note in the project, then tell the user to start a new session that reads it.

## Output format
```
# Handoff: <chunk> (<date>)
State: branch <b>, HEAD <sha>, tier <T>, review round <n>/<cap>
Plan: <path of the readback-plan file, or none>
Gates: <command> -> <result>
Stuck on (after two failed attempts): <gate, what was tried, or none>
Decided: <decision> because <reason>
Rejected: <approach> because <reason>
Issues: <tagged lines>
Next: <one action>. Done when: <command and expected result>
Per-machine: <facts or none>
```

## Rules
- Agents never push. Say what is unpushed.
- Name files; do not paste them into the note.
