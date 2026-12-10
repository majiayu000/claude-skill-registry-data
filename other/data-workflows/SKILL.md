---
name: data-workflows
description: "Implement parsers, imports and transformations with explicit source meaning, units, missing values, precision and duplicate policy; verify output against independent examples."
license: MIT
---

# Truthful data workflows

Identify the source contract and consumer before transforming records. Preserve units, timezone, precision and whether a value is unknown, absent, zero or invalid. State an unresolved denominator or duplicate policy rather than selecting a convenient interpretation.

Keep authoritative values separate from presentation. For money or exact counts, follow the existing integer or decimal contract and check overflow. A displayed percentage must use the documented whole or capacity. An absent source value must not silently become zero through defaulting or numeric conversion.

For imports, verify physical line locations, newline forms, malformed records, duplicates, input mutation and stable order where required. Decide atomic versus partial application from the existing contract. Errors must retain enough source identity for recovery without exposing private rows.

Test independently calculated normal and boundary cases. Include empty input, accepted zero, unknown value and a relevant malformed neighbor. Check the actual stored or exported result and its real consumer, not only a formatted preview. Keep synthetic examples and production observations labeled separately.
