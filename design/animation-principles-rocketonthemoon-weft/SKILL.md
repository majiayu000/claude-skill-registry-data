---
name: animation-principles
description: Disney's 12 principles of animation applied to UI motion, as 144 short topic guides (by UI element, animation type, duration, emotion, industry, tool and problem). Use when adding, timing or fixing motion, such as hover and press states, entrances and exits, page transitions, loaders, toasts, modals, scroll effects or looping animations, or when motion feels stiff, distracting or sickening.
---

# Animation principles

Each topic file in `references/` applies the 12 principles (squash & stretch, anticipation, staging, straight ahead /
pose to pose, follow through, slow in / slow out, arcs, secondary action, timing, exaggeration, solid drawing, appeal)
to one context, in about 70 lines. Read only the one or two files that match the task; don't load the folder.

## Pick a topic

Start from what you are animating, then narrow by feel or by problem:

| Folder | Read it when you know… | Topics |
|---|---|---|
| `07-by-ui-element/` | which component moves | accordions-dropdowns, buttons-ctas, cards-containers, carousels-sliders, forms-inputs, icons-badges, lists-grids, loaders-spinners, modals-dialogs, navigation-menus, notifications-toasts, universal-elements |
| `05-by-animation-type/` | what kind of motion it is | attention-grabbers, continuous-loops, entrance-animations, exit-animations, feedback-indicators, gesture-responses, hover-interactions, loading-states, scroll-animations, state-changes, transition-sequences, universal-patterns |
| `10-by-time-scale/` | how long it should last | instant-0-100ms, micro-100-200ms, small-200-300ms, medium-300-500ms, large-500-800ms, slow-800-1200ms, deliberate-1200-2000ms, dramatic-2000ms-plus, continuous-infinite, orchestrated-sequences, responsive-adaptive, universal-timing |
| `06-by-emotional-outcome/` | the feeling the brief asks for | calm-relaxation, comfort-safety, elegance-sophistication, excitement-energy, friendliness-approachability, joy-delight, playfulness-fun, power-confidence, professionalism-credibility, trust-reliability, urgency-action, universal-emotion |
| `08-by-industry/` | the product's sector | e-commerce-retail, education-learning, enterprise-b2b, fintech-banking, fitness-wellness, gaming-entertainment, healthcare-medical, media-publishing, saas-productivity, social-media, travel-hospitality, universal-industry |
| `12-by-problem-type/` | what is wrong with existing motion | accessibility-issues, attention-management, brand-consistency, emotional-disconnect, implementation-debugging, motion-sickness, performance-optimization, technical-constraints, timing-calibration, ux-friction, user-feedback-clarity, universal-solutions |
| `01-by-domain/` | the medium | 3d-spatial, accessible-motion, brand-marketing, data-visualization, game-development, micro-interactions, mobile-touch, page-transitions, presentations, video-motion-graphics, web-motion-design, universal-fallback |
| `09-by-tool-framework/` | the implementation tool | css-native, after-effects, anime-js, figma-prototyping, framer-motion, gsap-greensock, lottie-bodymovin, motion-one, popmotion, react-spring, rive-animations, universal-tool |
| `11-by-principle-focus/` | which single principle to study | anticipation-mastery, appeal-mastery, arc-mastery, exaggeration-mastery, follow-through-overlapping, secondary-action-mastery, slow-in-out-mastery, solid-drawing-mastery, squash-stretch-mastery, staging-mastery, straight-ahead-pose-mastery, timing-principle-mastery |
| `02-by-thinking-style/`, `03-by-role-persona/`, `04-by-skill-level/` | you want a different lens (diagnosis, rhythm, a motion designer's or accessibility advocate's view, a quick start) | see the folder |

Example: a pricing page's primary button → `references/07-by-ui-element/buttons-ctas.md`, then
`references/10-by-time-scale/micro-100-200ms.md` for the timing.

## Use it with restraint

These guides show what each kind of motion can do, not a quota. Decide first whether the moment needs motion at all:

- Motion that answers an action (press, open, expand, confirm, dismiss) is almost always worth it.
- Motion nobody triggered (entrances, loops, scroll effects) earns one orchestrated moment per screen at most. A
  fade-up on every section and a hover lift on every card read as generated, not designed.
- Always ship a `prefers-reduced-motion: reduce` alternative (`01-by-domain/accessible-motion.md`,
  `12-by-problem-type/motion-sickness.md`).
- Animate `transform` and `opacity`; avoid animating width, height, top or left.

## In weft

Motion lives in the project's root CSS, not in layers. Put durations and easings in variables
(`--duration-fast`, `--duration-base`, `--ease-out`), and `@keyframes`, `:hover` / `:active` / `:focus-visible`
states, `@starting-style` and the reduced-motion `@media` rule in the class, all through one
`root_css({ action: "update", css })` call; see `weft-design-system`. The `09-by-tool-framework/css-native.md` topic is
the one that maps directly onto weft. `export({ format: "video" })` records a motion preview of an artboard.
