---
name: react-best-practices
description: Build or review React 19 UI that stays fast - reusable components, state placement, effects, external stores, canvas render loops, lists, lazy screens, React Compiler. Use for any component, screen, hook or store change, slow or janky UI, too many re-renders, or when the user says React best practices.
metadata:
  stage: stack
---

# React best practices

## Goal

Reusable components and screens that re-render only when they must, with smooth playback.

## Rules

### Components

- One component per file, named export, file named after it.
- Reusable components live in the UI package; screens only compose them.
- Variants through typed props (`variant: 'primary' | 'ghost'`), not copied components.
- Small props: pass what the component uses, not whole objects.
- Composition over configuration: `children` and slots before boolean flags.
- Every interactive component: accessible name, keyboard, focus ring, tested.

### State

- Keep state as low as possible; lift only when two siblings need it.
- Derive, don't store: compute from props/state during render.
- App state in Zustand stores with selectors (`useStore(s => s.x)`); never select the whole store.
- Document edits are commands with undo (Immer patches), not ad-hoc `set` calls.

### Effects

- No effect for derived data, event responses or prop syncing (react.dev "You Might Not Need an Effect").
- Effects only to sync with outside systems; always clean up.
- Subscribe to outside stores with `useSyncExternalStore` (or a store hook built on it), not `useEffect` + `setState`.

### Rendering speed

- React Compiler on; no manual `useMemo`/`useCallback` unless a profile shows a need.
- Canvas and playback run in a `requestAnimationFrame` loop outside React; React only sends settings to the engine. Never `setState` per frame.
- Playhead/time display reads the engine through a throttled external store.
- Long lists and galleries are virtualized; thumbnails render only when visible (`IntersectionObserver`) and pause off-screen.
- Screens are lazy-loaded (`lazy` + `Suspense`); heavy engines load on first use.
- Use `useTransition` for expensive non-urgent updates (filtering, search).
- Stable `key`s from ids, never indexes for reorderable lists.

### Hooks and naming

- Hooks start with `use`, stores end with `Store`, handlers `onX` props and `handleX` locals.
- A hook has one job; logic that is not UI lives in a plain TS package.

### Tests

- Testing Library: test what the user sees and does (roles, names), not internals.
- Every reusable component has a test and a gallery entry.

## Output

Components and screens that follow these rules; review lists per-frame `setState`, whole-store selection, effect-for-derived-state and missing accessibility as findings.

## References

- You Might Not Need an Effect: https://react.dev/learn/you-might-not-need-an-effect
- useSyncExternalStore: https://react.dev/reference/react/useSyncExternalStore
- React Compiler: https://react.dev/learn/react-compiler/introduction
- React Compiler 1.0: https://react.dev/blog/2025/10/07/react-compiler-1
