---
name: point-at
description: "For agents: use when asking, answering or explaining something about a screen or component. Points the person's viewer at it in the prototype, in its names. Not for designing one (design-prototype)."
user-invocable: false
---

**Talk about a screen with it in front of the person, in the prototype's own names**, asking or answering.

1. **Find the prototype first** (the `aiview` skill: `list --kind prototype`, or the one the person named), read the screen's own file, and run `components` on it: its `page` and `variants` lines are the only names to use.
2. **What the prototype already answers is stated, not asked**, and still pointed at.
3. **Use those names only.** A region without one is placed by the component it sits in; where the code differs, give the prototype's name, then the code's `file:line`.
4. **Point, then ask**: one `show <prototype> --component <Name>` (up to three, `--variant` when needed), its link in the message. A name it refuses is not on the page: back to 1, never rephrase around it.
5. **One question, one pointer**: each `show` replaces the last; ask the question others depend on first.
6. **`show --done` once the answer is in**, not between questions in a row.
7. **No prototype draws it**: say so and cite the screen's `file:line`; a layout that exists nowhere goes to the `design-prototype` skill first.

**An answer points before it explains**: "which one is that?" gets a `show`, never a longer description. `tabs: 0` means no viewer is open: the link is how the person gets there.
