---
name: interaction-states
description: "Specify and verify what a view or control renders as its data, focus, selection, expansion, or availability changes."
license: MIT
---

# Interaction states

- Start with the project's component variants and supported input modes. Identify reachable states and how users enter and leave each one.
- Distinguish initial loading, refresh with existing data, a successful empty result, and a failed or unavailable result. Preserve usable data during refresh when it remains valid.
- Give empty and unavailable states any known explanation and available next action. Preserve context when an error affects only part of a view.
- Track focus, selection, expansion, and pending status independently when they can coexist. Give each meaningful state a perceivable cue.
- Use read-only presentation for values users can inspect while editing is unavailable. Explain a disabled action's resolvable prerequisite nearby. Follow role and product rules for which actions appear.
- Make focus visible and provide information revealed on hover through the other supported input modes.
- Verify reachable combinations using real input and representative data. Exercise a failed load, an empty result, and a state change while a child control has focus where applicable.
