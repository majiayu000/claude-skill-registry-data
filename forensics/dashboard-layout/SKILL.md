---
name: dashboard-layout
description: "Design operational dashboard pages around recurring decisions, including the placement of metrics, filters, work queues, and actions."
license: MIT
---

# Dashboard layout

- Identify who uses the dashboard, what they check first, and what they do with the answer.
- Reuse the approved shell and density. Lead with an exception queue for triage or a period comparison for monitoring when that supports the default task.
- Place shared filters where their scope is clear and keep local filters with their panels. Show the applied scope and date range.
- Place frequent actions beside the evidence that drives them. Use drill-downs for supporting records and restore scope and position on return.
- Keep occasional management controls in a named secondary view when they compete with the recurring task.
- Label stale or partial data beside the affected panel. Keep independent panels usable when one fails.
- For a Kanban or work queue board, choose columns by the decision users make most often, such as status or owner. Keep meaningful empty lanes and state whether counts reflect filters or all records. Where records can move, provide a keyboard-operable action and recover the confirmed placement and focus after a rejected move.
- Verify the primary task at wide and narrow sizes with populated records and one delayed or failed panel. Change a filter, act on a record, and check the return path.
