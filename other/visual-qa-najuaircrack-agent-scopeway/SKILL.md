---
name: visual-qa
description: "Review rendered UI for visual regressions against an approved reference, acceptance criterion, or previous build."
license: MIT
---

# Visual QA

- Use the approved visual requirements to select affected viewports and states. Match viewport, zoom, theme, and representative content when comparing renders.
- Reach the changed state through the normal entry point. Include a relevant empty, error, or loading state when it can change the rendering.
- Inspect hierarchy, alignment, clipping, and overflow at the affected widths. Measure rendered geometry or computed values when a requirement is quantitative.
- Report a mismatch with the screen, viewport, state, expected result, and observed evidence. Record any render you could not inspect as unverified.
- After a fix, repeat the failing case and one nearby supported case that could regress.
