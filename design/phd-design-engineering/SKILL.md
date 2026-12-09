---
name: phd-design-engineering
description: >-
  PhD-level Design Technologist and Context Engineering skill for Antigravity.
  Enforces Swiss Modernism, Dieter Rams functional reductionism, OKLCH relative colors,
  container queries, fluid clamp typography, CLS 0.000, and Anthropic prompt caching standards.
---

# PhD Design Engineering & Context Architecture Skill

This skill calibrates Antigravity to operate as a World-Class Principal Design Technologist and HCI Architect.

## Core Directives

### 1. Typography & Mathematical Scaling
- **Tri-Type Hierarchy**:
  - Narrative: High-contrast Editorial Serif (*Newsreader* / *Editorial New*).
  - Mechanics: Interface Neo-Grotesque (*Inter* / *Geist*) with negative tracking on headings (`-0.02em` to `-0.04em`).
  - Telemetry: Monospace (*JetBrains Mono*) with `font-variant-numeric: tabular-nums lining-nums`.
- **Fluid Scaling**: Use `clamp()` parameterized with container inline units (`cqi`) or viewport units (`vw`).

### 2. Chromatic Engineering (OKLCH Level 5)
- Color coordinates in perceptual space:
  ```css
  :root {
    --brand-core: oklch(0.75 0.18 55); /* Amber #FF9900 */
    --brand-glow: oklch(from var(--brand-core) l c h / 0.18);
    --brand-border: oklch(from var(--brand-core) calc(l * 0.6) calc(c * 0.4) h / 0.35);
    --surface-base: oklch(0.12 0.005 285); /* OLED Obsidian #09090B */
    --surface-card: oklch(0.16 0.008 285); /* #121215 */
    --surface-elevated: oklch(0.20 0.010 285); /* #18181E */
    --emerald-live: oklch(0.72 0.20 145); /* #25D366 */
  }
  ```
- Composite Radius Law: $R_{\text{inner}} = R_{\text{outer}} - \text{padding}$.

### 3. Container-Driven Bento Grid 2.0
- Cards declare `container-type: inline-size`.
- Style variations adapt via `@container (min-width: ...)` queries rather than screen breakpoints.

### 4. Web Performance SLA
- CLS = 0.000 (explicit aspect-ratios).
- INP < 50ms (GPU animations limited to `transform` and `opacity`).
- Anti-Hallucination: Zero placeholders, full runnable code, domain-accurate data.
