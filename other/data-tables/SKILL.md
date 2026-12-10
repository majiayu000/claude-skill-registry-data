---
name: data-tables
description: "Design record tables for scanning and comparison, including columns, sorting, pagination, row actions, and bulk selection."
license: MIT
---

# Data tables

- Choose default columns by what users need to identify, compare, and act on. Follow the project's density and pagination conventions.
- Use semantic tables for row and column reading. Use an interactive grid for spreadsheet-style navigation or editing across cells.
- Keep identity and decision-critical fields easy to find at narrow widths. Give the table its own scroll region when comparisons require aligned columns.
- Align comparable numbers, label their units, and use the product's notation for missing values.
- Apply sort and filter to the full result set before pagination. Use a stable tie-breaker and preserve selection by record ID.
- State whether bulk selection covers the visible page or all matching records and show the eligible count before applying an action.
- Verify by keyboard with long names, equal sort values, zero and missing values. Select rows across a page or filter change and confirm the action targets the stated records.
