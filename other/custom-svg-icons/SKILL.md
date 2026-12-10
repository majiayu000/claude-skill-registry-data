---
name: custom-svg-icons
description: "Draw or refine a custom SVG glyph to fit an interface's icon family and remain legible at its intended size."
license: MIT
---

# Custom SVG icons

- Draw the glyph on the project's existing viewBox and grid. Match its neighbors' stroke weight, caps, joins, and corner treatment.
- Start with the simplest silhouette that conveys the intended meaning. Remove detail that merges or disappears at the smallest intended size.
- Balance the glyph by eye within the available space. Check baselines and apparent size alongside related icons.
- Keep geometry self-contained with simple paths or shapes. Use instance-safe IDs when clipping or masking requires references.
- Inherit the project's color for monochrome glyphs. Use explicit colors when required by an established multicolor convention.
- Render the SVG at its smallest and largest intended sizes beside related icons. Check edges, clipping, and contrast in supported themes.
