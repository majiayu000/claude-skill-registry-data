---
name: borders-and-surfaces
description: "Set borders, separators, corner radii, or surface treatments when grouping, nesting, or overlay depth is hard to read."
license: MIT
---

# Borders and surfaces

- Use the project's canvas, container, and overlay treatments. Add a boundary when it conveys grouping, an interactive edge, or depth that the surrounding layout leaves ambiguous.
- Use one separator where adjacent items share an edge. Enclose the whole group when its outer boundary matters.
- Match inset and outer corners where the surfaces should be concentric. For a uniform inset, subtract the inset distance from the outer radius and clamp the result at zero.
- Keep keyboard focus and selection visible at edges, including scroll containers and surfaces that clip overflow.
- Verify the rendered edges at actual size. Inspect shared seams, nested corners, and focus at a clipping boundary in the affected themes.
