---
name: interaction-feedback
description: "Design how a user-triggered action acknowledges input and communicates progress, success, failure, or undo."
license: MIT
---

# Interaction feedback

- Reuse the project's feedback components and tone. Place feedback near the affected control or content. Use global notices when the outcome needs attention outside that context.
- Acknowledge receipt promptly. Show pending status for noticeable waits and prevent duplicate submissions when repeats could have side effects.
- Show determinate progress when completed work and the total are known. Give an indeterminate wait a label that says what is happening.
- Base success feedback on the authoritative result. If the product uses optimistic updates, reconcile rejection and show the resulting state.
- Preserve input on failure. Explain the next action and offer retry when safe. For an uncertain outcome, show how to check whether the action took effect.
- Offer undo when it can reliably restore the prior state. Keep actionable feedback available long enough to use and announce meaningful updates without moving focus.
- Exercise a completed action, a delayed response, and a recoverable failure. Verify the feedback remains accurate on retry and confirm any offered undo restores the expected state.
