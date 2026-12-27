---
name: design-mobile-app
description: Design mobile app screens (iOS, Android, React Native, Flutter, Expo) - bottom navigation bar, thumb zone, one task per screen, bottom sheets, gestures, empty states, Apple HIG and Material 3 conventions, offline mode, slow networks, entry-level phones, mobile payment. Use when asked to "make the mobile screen", "adapt it for phones", "the app's navigation", or to critique a mobile app.
---

# Mobile app design

## Core idea
On mobile, the user is in a hurry, distracted, often one-handed, on an unstable network. Every screen must serve **one** task, reachable with the thumb.

## 1. Physical ergonomics
- **Thumb zone**: frequent actions at the bottom of the screen (tab bar, main button), rare or dangerous actions at the top.
- **Touch targets**: at least 44×44 pt (iOS) or 48×48 dp (Android), with at least 8 dp between two targets.
- Full-width main button at the bottom of forms and payment steps.
- Respect the safe areas (notch, system navigation bar, iOS home bar).

## 2. Navigation
| Pattern | When to use it |
|---|---|
| Bottom tab bar (3 to 5 tabs) | main sections of equal importance |
| Stack (screen → detail) | hierarchical journey, with working system back |
| Modal sheet / bottom sheet | short task that does not leave the context |
| Side menu (drawer) | only for many secondary sections |

- The active tab is visible; each tab keeps its own history.
- Android's back gesture or button and iOS's swipe back must work everywhere.
- No more than 3 levels deep for a common task.

### Bottom navigation bar (tabs)
It is the most touched area of the app: every choice counts.
- **3 to 5 tabs** (5 at most; 3–4 is ideal). Beyond that: turn the navigation into a home screen that lists the sections, and free the bottom for a large search bar or an action button.
- Only the **main, frequent destinations**: home, search, create, messages, profile. Never: help, logout, legal notices (they go in the profile or a menu).
- No back button, logo or elements usually found at the top: that contradicts users' habits.
- A central action (create, order, send) can be highlighted in the middle.
- **Labels under the icons** whenever the audience is not used to apps (common case: show labels by default). Short labels, on one line, 11–12 px minimum.
- Simple, well-known icons (magnifying glass for search), about 24 px, touch target ≥ 44 px.
- **Obvious active state: at least two visual changes** (filled icon + colour, or colour + bold label). Changing only the text is not enough.
- No frames around the tabs: restraint.
- Respect the home indicator (the system bar at the bottom of iPhones and button-less Androids): the navigation bar stays **above** it, without overlap.
- The bar's actions can change with the context (when editing, the bar gives way to the editing tools).

### Laying out content
- **One screen = one thing** (except the home screen). To add something, create a new screen rather than piling it up.
- On desktop we lay out in rows **and** columns; on mobile, each section goes in **a single direction**: vertical list or horizontal carousel, not both.
- Four building blocks are enough: cards, text/links, images, fields. Avoid cards inside cards (margins on margins): group with space.
- Sizes do not shrink on mobile: base text ~17 pt on iOS, often larger than on desktop.
- **Bottom sheet** for a short task without leaving the context (pick a template, filter, confirm): title, optionally search, confirm/close, close by swiping down.

### Gestures
- Swipe right to go back; swipe down to close a sheet; long press = context menu (the equivalent of a right click), with the rest of the screen blurred.
- Gestures speed up regular users but never replace a visible button for an important action; teach them on first use.

### Empty states (two kinds)
- **First use**: a simple empty screen that highlights the main action (the + button) and a short explanation.
- **No results**: acknowledge there is nothing for these words, suggest corrections (typo, filters too strict) and a way out of the empty state.

## 3. Platform conventions
- **iOS (Human Interface Guidelines)**: large titles that shrink on scroll, back button at the top left, modal sheets, system font (SF), dynamic type.
- **Android (Material 3)**: top app bar, floating action button for the main action if relevant, bottom navigation bar, surfaces and elevation, system font (Roboto or the device's).
- A cross-platform app can share its visual identity, but must respect each platform's expected gestures, back behaviour and system components.

## 4. Content and input
- One idea per screen; long forms become steps with a progress indicator.
- Suitable keyboards: numeric for phone numbers, amounts and codes; email; dates through the native picker.
- Autofill (SMS code, address, password) enabled.
- Body text 15–17 pt minimum, respecting the font size chosen by the user.
- Long lists: virtualised, with progressive loading and pull to refresh.

## 5. Slow networks, offline and modest devices
Essential for an audience whose mobile data is expensive and whose phones are entry-level:
- Show what is cached immediately, then refresh (never block the screen on loading).
- Loading skeletons rather than endless spinners; timeout and a "Retry" button.
- Queue the actions done offline and sync them when the network returns, with a clear status ("Waiting to send").
- Images compressed and resized on the server, lazy-loaded; a "data saver" option.
- App size and memory under control; test on a real entry-level phone, not only on the emulator.

## 6. Money and trust (mobile payment, savings groups, transfers)
- The amount always shown large, with the currency (FCFA, XAF, USD…), and a summary before confirming: recipient, amount, fees, total.
- Explicit confirmation for any outgoing money; protection by PIN or biometrics.
- A clear receipt after the operation (reference, date, status), shareable.
- Understandable statuses: "In progress", "Succeeded", "Failed — your account was not debited".
- Never any ambiguity about who pays the fees.

## 7. Feedback and states
- Light haptic feedback on important actions (if available).
- Short messages at the bottom of the screen (snackbar/toast) for confirmations, with "Undo" if the action is reversible.
- Useful empty states: explain and suggest the first action ("No contributions yet. Create a savings group").
- Ask for a permission (location, notifications, contacts) **at the moment** it is needed, explaining why.

## Checklist
- [ ] Main actions within the thumb zone; targets ≥ 44 pt / 48 dp.
- [ ] Consistent tab or stack navigation; system back working.
- [ ] Screens tested offline and on slow 3G.
- [ ] System font size respected; contrast checked.
- [ ] Money operations: summary, confirmation, receipt, clear statuses.
- [ ] Bottom bar: 3–5 tabs, labels, active state with two visual changes, above the home indicator.
- [ ] One task per screen; a single scroll direction per section; no nested cards.
- [ ] "First use" and "no results" empty states designed.
- [ ] Tested on a real entry-level Android device and, if possible, on iOS (preview on a phone, for example with the mock-up tool's mirror app).
