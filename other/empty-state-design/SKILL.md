---
name: empty-state-design
description: "Design collection empty states for first use, filtered zero results, or removal of the last record, including the path back to records."
license: MIT
---

# Empty-state design

- Use the source response and applied scope to distinguish an empty collection from a search or filter with zero matches.
- For first use, explain what will appear and offer one permitted setup action when the current role can create or connect records.
- After zero matches, retain the query and filters and offer a way to adjust the criteria that produced the result.
- After removing the last record on a page, confirm the outcome and move to a populated page if one exists. Otherwise show the empty state for the current scope.
- Use existing loading, failure, and access patterns for unresolved or unavailable data. Keep relevant inputs through retry and display confirmed zero-valued metrics in their normal format.
- Verify first visit, zero matches, and removal of the last record. Simulate a failed or delayed request during a scope change and confirm the displayed state follows the latest request.
