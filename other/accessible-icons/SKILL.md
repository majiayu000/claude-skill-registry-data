---
name: accessible-icons
description: "Give icon-only controls and informative icons accessible names and states, and mark decorative icons appropriately."
license: MIT
---

# Accessible icons

- Determine whether the icon is decorative, communicates standalone information, or sits inside a control. Apply the project's accessibility conventions to the corresponding element.
- Name an icon-only control on the interactive element using the action and any object needed to distinguish it. Include visible label text in the accessible name when present.
- Hide decorative or redundant glyphs from assistive technology while retaining the control's label and semantics.
- Give standalone informative icons an equivalent text label. Convey status in text when shape or color carries meaning and provide one announced equivalent.
- Pair a stable toggle name with programmatic state. If a control switches between distinct commands, expose the current command.
- Inspect the accessibility tree and operate icon controls by keyboard. Verify each control exposes one meaningful name and decorative glyphs are skipped. Check state announcements with a supported screen reader when available.
