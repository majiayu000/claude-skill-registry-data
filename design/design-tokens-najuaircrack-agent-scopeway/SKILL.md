---
name: design-tokens
description: "Define, reuse, or migrate shared design tokens when visual roles must stay consistent across components or themes."
license: MIT
---

# Design tokens

- Find the canonical token source and trace aliases through the theme to the affected consumers before changing a value.
- Use the approved scales and semantic names. Share a token when its consumers should change together, and keep independent roles distinct even when their current values match.
- Add a component token only when that component needs independent theming or exposes the value as part of its styling contract.
- Use the project's migration convention for published names. Preserve aliases for supported consumers and keep changes to token names and values within the approved scope.
- Verify the resolved value on a representative consumer in each affected theme. Check a second consumer for shared tokens and the supported alias after a rename.
