---
name: color-and-contrast
description: "Choose or repair foreground, background, and state color pairings where meaning or legibility depends on contrast."
license: MIT
---

# Color and contrast

- Pair existing semantic foreground and surface roles. Change a shared palette value only if its other consumers need the same adjustment.
- Evaluate the rendered pair after opacity, overlays, and blending. For images and gradients, check the lowest-contrast area behind the content.
- Reinforce status or selection with a label, icon, or shape that conveys the same meaning without color.
- Apply the project's contrast target. For WCAG AA, use 4.5:1 for ordinary text, 3:1 for large text, and 3:1 against adjacent colors for applicable control indicators and meaningful graphics.
- Measure affected pairs in the supported themes and changed interaction states. Record the weakest measured pair and its state.
