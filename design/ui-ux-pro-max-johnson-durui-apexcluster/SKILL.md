---
name: ui-ux-pro-max
description: Apply structured UI/UX design intelligence, information architecture, component system rules, and usability heuristics across web, desktop, and mobile software interfaces. Use for software UI redesigns, UX flows, and design system specs.
license: MIT
source: nextlevelbuilder/ui-ux-pro-max-skill
---

# UI/UX Pro Max Design Intelligence

Adapted for ApexCluster from `nextlevelbuilder/ui-ux-pro-max-skill` (MIT).

## Purpose

Guide end-to-end software UI/UX design—from user journey mapping and information architecture to tokenized design systems, micro-interactions, and accessibility verification.

## Step 1: Information Architecture & User Flow

Before drafting screens or components, map:

1. **Core Jobs-to-be-Done**: List the top 3–5 user intents and design the shortest clear path (minimal clicks, zero hidden prerequisites) for each.
2. **Navigation Topology**: Match navigation depth to app complexity (single-level rail/tabs for focused tools; persistent sidebar + contextual inspector for workbenches). Keep primary actions visually anchored and predictable.
3. **Progressive Disclosure**: Surface high-frequency controls immediately; tuck advanced configuration into drawers, popovers, or expandable panels with clear defaults.

## Step 2: Design System Token Specification

Document and enforce a compact token table in code or design specs:

- **Color Roles**: `bg-canvas`, `bg-surface`, `bg-elevated`, `text-primary`, `text-secondary`, `text-muted`, `border-subtle`, `accent-primary`, `accent-hover`, `status-success`, `status-warning`, `status-danger`.
- **Spacing & Radius**: Use a strict 4px/8px spatial grid (`4, 8, 12, 16, 24, 32, 48`) and consistent corner radii per elevation tier (inputs, cards, modals).
- **Typography Scale**: Define named roles (`display`, `heading-1`, `heading-2`, `body`, `caption`, `mono-code`) so text hierarchy remains uniform across screens.
- **Density Discipline**: Match density to workflow—airy spacing for consumer/marketing surfaces, structured compact rows with clear alignment for pro engineering workbenches.

## Step 3: Interaction & Usability Checklist

- **Feedback Loops**: Every user action yields immediate visual acknowledgement (optimistic update, progress bar, inline status badge, or actionable error copy).
- **Error Prevention & Recovery**: Require confirmation only for destructive or costly operations; explain *why* an action is blocked and *how* to resolve it (never show dead-end disabled buttons without tooltip/reason).
- **Empty & Edge States**: Design helpful empty states with a single primary CTA, long-text truncation (`text-overflow: ellipsis` + tooltip), and skeleton/loading states without layout shift.
- **Accessibility**: Maintain `44x44px` minimum touch targets on mobile, visible `:focus-visible` outlines, logical tab order, ARIA labels on icon-only controls, and color-independent status indicators (icon + text + color).

## Step 4: Delivery & Audit

- When delivering a software UI or redesign, include: (a) user flow summary, (b) token & component hierarchy, (c) implemented code or interactive prototype, and (d) an explicit UX/accessibility verification summary.
