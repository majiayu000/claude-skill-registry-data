---
name: super-animation
description: "Retrofit an existing app with elastic navigation, Liquid Glass overlays and animated data views."
disable-model-invocation: true
license: MIT
metadata:
  reviewed: "2026-12-10"
  sources: "Code & Chill sales-dashboard reel (selection timing); Glisse 1.0.2 Combobox (spring parameters); original workspace implementation"
---

# Super Animation

Make the user's existing product feel like the MosAIQ portal at rest and like the sales-dashboard reel in motion. Default to the PM portal when no surface is specified. Keep the target product's identity, vocabulary, data and workflows.

## Apply to an existing project

1. Trace a real user journey through the requested scope. Find the persistent layout, router, selected-state owner, theme, shared UI primitives and chart library. Identify the equivalent of the reel’s overview → collection → detail/tab journey in this product. Record the starting layout at desktop and narrow widths when runnable.
2. Map the project’s semantic colors, typography and component variants to [the MosAIQ visual reference](references/mosaiq.md). Apply them where the components are owned. Preserve the product’s existing routes, permissions, keyboard controls, unsaved form state, deep links, filters and scroll restoration. Keep loading, error, empty and long-content states usable.
3. Implement [the reel choreography](references/motion.md) in that real journey. Use the [sidebar disclosure](references/motion.md#hide-and-show-the-sidebar) to collapse the sidebar to labeled-on-hover icons and expand it again. Wrap the selected row in a filled Liquid Glass capsule. Use the [glass surface styles](assets/liquid-glass.css) for tabs and overlays. Open dropdowns, popovers and modals with the [TransPeak spring](assets/transpeak-opening.mjs). Keep drawers on their side-entry transition. For a switchable appearance, use the [Light, Dark and Liquid Glass mode controls](references/motion.md#appearance-switch). Prefer the project’s existing motion primitives. [The elastic indicator](assets/elastic-indicator.mjs) is a tested native implementation for projects that lack one. The reference gives its integration contract.
4. Choose the relevant patterns from [the component catalogue](references/components.md) for each requested page. The [offline interactive reference](assets/workspace-demo.html) includes the actual controls and their state transitions. Reuse the host project’s accessible components and data contracts.
5. Carry the treatment across the requested surfaces through shared components. Tune optional motion according to interaction frequency. A deliberate section change can carry a longer reveal. Frequent input, filtering and keyboard navigation need immediate feedback. Use additional motion to clarify a change of location, selection or data.
6. Exercise the finished journey through its normal entry point. Check initial paint, direct navigation and browser history, rapid interrupted selections, keyboard focus, narrow or collapsed layout, and reduced motion. On a representative dense view, inspect a performance trace for repeated layout reads during animation or dropped frames. Capture the transition in motion or sample intermediate frames. Report what ran and any unavailable runtime checks.

Applied to a legacy project, the deliverable is the upgraded product in its existing stack. A request limited to one page or component sets the boundary for the retrofit.
