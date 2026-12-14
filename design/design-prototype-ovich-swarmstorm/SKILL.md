---
name: design-prototype
description: "Align: use before building or changing any screen (page, dialog, panel, visual rework) to design it first as a prototype in the project's own design language. Not for implementing the screen or reviewing its code."
---

**The tool**: `T="npx -y swarmstorm@2"`; Node 22.5 or later.

**No component code, route or CSS in the app for the screen being designed until its prototype exists, rendered in aiview and approved by the person.** A tiny change gets a tiny prototype (a fragment of the affected region), but it exists and it is approved.

## How it looks

**Every choice is specific to this product and its people**, never the default any app would get.

- **Native**: the product's own tokens, components and words; a sibling screen that solves the same problem gives the shape, deviated from only with a stated reason. Re-read the token file and one screen every time; styles drift.
- **Grounded**: who uses the screen, what for, what they read every day; "make it pretty" is answered by asking the screen's job.
- **Density and hierarchy over decoration**: summary before detail, state in form (a chip, an opacity, a stripe) as well as text, semantic colour apart from the accent. One memorable element, the rest quiet; remove one thing before calling it done.
- **The quality floor, unannounced**: responsive to the mobile preset, visible focus, `prefers-reduced-motion`, legible contrast in both themes, touch targets as big as the codebase's buttons.
- **Copy is design**: things named by what people control, a control saying exactly what happens, one name through the flow, empty states inviting the next action, errors saying how to fix them; sentence case, plain verbs.
- **The look, never the framework**: no classes or component structure prescribed.

## Flow

1. **The design language**: read `design-language.reference.md` (data home, kind `reference`, tag `design`) when younger than the last change to the token and UI files; else extract it as `references/extract.md` says into `references/design-language-template.md`'s shape, and ask once "does this match how you see the product?". No language yet: `references/greenfield.md`.
2. **Frame the screen**, one question at a time, only what changes the layout: who uses it, the primary action, the data, the states, its place in navigation. Use the project's names; a new screen name is added to its vocabulary.
3. **Plan before the HTML**: the sibling it follows, the layout in one sentence with an ASCII wireframe, its components, the one thing it must make obvious; a layout question asked on the wireframe. One direction when a sibling decides it; otherwise two or three side by side, unasked.
4. **Render and iterate**: `YYYY-MM-DD-<screen>.prototype.html` through the `aiview` skill (kind `prototype`, tag the feature, the work's group), the URL to the person, the same file edited as they react. **It works, it is not a picture**: the behaviour mocked so the flow can be walked, once the visual pass is approved. A question about a rendered region goes through the `point-at` skill. Every variant and the three viewport presets checked before done.
5. **Handoff**: an HTML comment at the bottom: the existing component each region maps to, the new named components and where they live, the copy strings, the acceptance list (variants × viewports). Then stop; implementation is the person's next step.

## The file

- **One screen per file**, its variants inside it.
- **Self-contained**: inline `<style>` and `<script>`, no CDN, no build; the `<style>` opens with the design tokens as `:root` properties plus dark overrides under `prefers-color-scheme`, and uses only those; a new token is flagged in the handoff.
- **Each region annotated `data-component="<Name>"`**, real copy and real-looking data, never lorem.
- **A component drawn once is bound by the other prototypes that need it**, variants declared as buttons the viewer mirrors: `references/binding.md`, from the second prototype on.
