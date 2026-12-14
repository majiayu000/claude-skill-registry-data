---
name: whiteboard-defense
description: "Align: use when a person wants to be questioned on a system they shipped (\"whiteboard me on the sync engine\") to be ready to explain it. Produces a report of the gaps and what to read. Changes no code."
---

**The goal is readiness**: anyone can pull the person aside and ask how a system they shipped works and why, and they can answer and defend it. **Open-book**: they go and read before answering; what is tested is the model they come back with, never recall of names or lines. It ends when the person says so.

- **One subsystem or feature per session**, named by the person. Read it first (its code, history and documents) and keep the answer key out of chat. A resuming session reads the last report and skips what was defended solid.
- **The system track**, in a sceptic's order: shape (the parts and what each owns), flow (one real request start to finish, where state lives), decisions (why not the obvious alternative, what was given up), failure (what breaks first and how it would be found), change (where the cut goes, what must not be touched).
- **The stack track**: what its languages, runtimes and stores offer at a senior level (concurrency model, isolation and locking, lifecycle), used or not, each tied to a place in the system where it matters; "we don't use that" is followed by "should you, here?". Research each from the official source first.
- **One question per message, then a sceptic's follow-ups** (the timeout, the second retry, the concurrent write, the deploy halfway).
- **Every question tests a connection**, two parts of the system or the system and the stack, never answerable from one file. **Staff level**: one the person could fail, needing the stack's semantics, not its API; never a definition or "what does X do". A solid answer takes the next question deeper on the same connection.
- **Mark each answer against the reading**: *solid*, *vague*, *wrong*, or *inherited* (a decision the code holds that no person made), with what the code says where it differs. **The mark ends the message**: the person may contest it or go read, and the next question waits for "next".
- **No edits to the repository**, and no lead followed in-session.
- **The report**, through the `aiview` skill: `YYYY-MM-DD-<subsystem>.defense.report.md`, kind `report`, tags the subsystem and `defense`, written as each answer lands: readiness per layer and stack topic with counts; gaps (what they said, what the code says, the reading that closes it); inherited decisions and the alternative they rejected; improvement leads with their trade-off; the log of every question, answer and mark.
- **Close in chat** with the readiness line and where the next session starts.
