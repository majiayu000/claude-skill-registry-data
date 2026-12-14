---
name: generative-ui
description: Design and render compact, interactive HTML prototypes, visual walkthroughs, and UI comparisons using Laji's inline prototype preview. Use when explaining visual layouts, comparing UI variants, or demonstrating interactive state transitions.
---

# Generative UI & Interactive Prototypes

Use this skill when an explanation, design review, or UI proposal is clearer as an interactive visual artifact than static prose.

## Core Principles

1. **Follow Laji's deliverable contract**:
   - **Zero-file inline widget (preferred for lightweight interactive demos, option pickers, calculators, or pure chat)**: Emit a self-contained HTML+CSS+JS snippet directly inside a ```widget fenced block in the final reply — no workspace file needed. Inside a `widget` block, `window.lajiSendToChat(prompt, event)` is pre-wired to send a user selection back to the chat composer.
   - **Workspace prototype file (when the user wants a persistent file or multi-file app)**: Create or reuse a self-contained UTF-8 HTML file inside the workspace (e.g. `.laji/prototypes/<topic>.html`) and embed its workspace-relative path in a `prototype` fenced block in the final reply.
   - If inline preview is unavailable or the user asked for a standalone file, link to the saved HTML file directly.
2. **Compact, content-driven layout**:
   - Avoid bloated full-screen chrome or fake marketing headers. Focus immediately on the actual UI controls, data, or interactive concept being demonstrated.
   - Make controls respond in place with realistic sample data; never leave dead buttons or placeholder `TODO` handlers.
   - Do **not** report your own height: both `widget` and `prototype` previews already measure the content and fit the frame on load/resize. Only post `{ type: "laji:prototype-action", event: "...", prompt: "..." }` when a button should trigger a host/chat action.
   - Drive height from content, never from the viewport: `min-height: 100vh` (or `height: 100vh` on a wrapper) inside a preview frame feeds the measured height back into the frame and makes it grow. Use content-driven height (`min-height: 0`, padding, auto rows); if the design needs a full canvas, give the stage an explicit `px` height.
3. **Variant comparisons**:
   - When comparing 2+ design options for the same UI, provide labeled tabs above a shared preview stage so the user can switch live between variants using the same sample task.
   - Use a side-by-side grid only when the user explicitly asks to view variants simultaneously.
4. **Design quality**:
   - Use fluid `width: 100%` layouts (never leave a narrow left-aligned container with blank white space on the right) and `background: transparent` with theme-adaptive colors (`@media (prefers-color-scheme: dark)` and light mode support) so the widget blends cleanly into the host chat theme.
   - Keep CSS variables and state transitions crisp; test any non-trivial JS logic so there are no runtime errors.
