---
name: game-design
description: This skill should be used when deciding how a Porthole game should play rather than how to code it - "is this fun", "it is too hard", "kids get bored", "unlock it faster", "what should we add next", pacing, difficulty curves, rewards, daily hooks or tuning numbers. It produces a short written decision with exact numbers and the reason for each.
---

# Design how a game plays

Players are 5 to 11. Think like a toy maker: clear before clever, an answer to every action, delight in small things.
Test every number against one question: what does a seven-year-old feel here?

1. **Read what is already decided**: the game's brief, its `docs/<game>/design.md`, playtest reports beside it, and
   `apps/porthole/docs/design/learning-principles.md` if it teaches.
2. **State the problem as the kid meets it**: what is confusing, dull or unfair now, and for what age.
3. **Offer one or two directions with exact numbers**, each with one line of reason. "Raise it from 3 to 4 an hour" can
   be judged; "a bit faster" cannot.
4. **Check the limits.** Nothing dies, absence is never punished, a floor may move but not go, no feature is gated by
   age, and stars come only from the shared engine.
5. **Write the decision, not the exploration**, to the game's `design.md`, or to
   `apps/porthole/docs/design/<topic>.md` when it spans games: what was decided, why, and what was tried and dropped.
   The number itself lives in code.
6. **Name what it needs**: a new saved field, screen, picture or text.

A proposal ends there. When asked to build a tuning change, edit only the game's block of tuning values, run
`make test`, then have it played with the `playtest` skill. Rule tests cannot tell whether a wait is boring, so treat
boredom, repeated choices and unfair moments as findings even when every test passes.
