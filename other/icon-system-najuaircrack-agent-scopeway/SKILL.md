---
name: icon-system
description: "Maintain a shared icon collection and its naming, rendering conventions, and compatibility with existing callers."
license: MIT
---

# Icon system

- Start with the existing icon source and rendering primitive. Inspect consumer usages before changing either contract.
- Name shared icons according to established conventions and keep glyph meaning stable across consumers. Reuse equivalent entries and keep aliases where callers depend on them.
- Maintain consistent optical sizes, alignment, fill or stroke conventions, and theme color inheritance. Document exceptions where the shared collection defines them.
- Specify per-icon right-to-left mirroring when direction carries meaning. Preserve fixed-direction symbols and brand marks.
- Replace a shared glyph in place when its meaning remains stable. Migrate affected callers explicitly when an icon's meaning changes.
- Verify a changed icon and representative existing icons through the shared renderer at supported sizes and themes. Check any affected alias and right-to-left behavior where supported.
