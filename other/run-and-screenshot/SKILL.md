---
name: run-and-screenshot
description: Use when a UI change in Arthava needs to be visually verified before reporting it done.
---

# Run and Visually Verify

1. **Launch** in the background (needs `env.json`):
   `flutter run -d chrome --web-port=8765 --dart-define-from-file=env.json`
   and wait for "Debug service listening". Use `-d windows` only for desktop
   behavior. On Windows, after a code change stop the port's process and
   relaunch; hot reload isn't reachable from a finished shell.
2. **Capture** the changed screen with your browser tools. Without them, ask
   the user for a screenshot; don't infer the look from code.
3. **Compare** with the approved mockup if there is one. For the original
   redesign, grep the screen name in
   `docs/design/dompetku-redesign-mockup.html`; don't read the whole file.
   Check section order, nav bar, card shapes, hero card, tabs, "+" placement,
   empty state. List every difference.
4. **Check** the golden path, one edge case (empty, long text) and dark mode.
5. **Stop** the app. Inspect changed platform registrants before restoring.
6. **Report** what you saw, and what you couldn't see.
