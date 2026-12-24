---
name: plan-task
description: Use when creating or revising a task plan, judging how to split work, or identifying work that can proceed independently.
metadata:
  version: "1.0.2"
---

# Plan a task

Turn an agreed outcome into a plan someone can follow. Deliver it on its own or as the implementation plan in a Spec. If the user asks only about a split or dependency, give that judgment and its reason. Carrying out an agreed plan belongs to execution.

## Find what can start

Identify who needs the result, what must keep working, and where the assignment ends. Use the available inputs and decisions to find the work that can start now.

For each missing input, find the first action that would give a wrong result without it. Put the wait there. Starting work, checking the result, and releasing it can require different things. If a decision is still open, name who can make it and which work depends on it. For a feasibility investigation, plan up to the observation that lets the recipient choose a route.

## Choose the units

Try the whole task as one unit first. A small plan can fit in one paragraph.

- To choose a boundary or judge an existing split, read [Break down the work](./references/breakdown.md).
- To decide which units can proceed independently or mark them in a plan, read [Mark optional parallel work](./references/fan-out.md).

## Hand over the plan

Use the project's existing plan format and location. For each unit, state what the recipient starts with, what they do, what they hand over, and to whom. Put each agreed completion condition beside the action it governs. Include integration, cutover, and cleanup where the outcome requires them.

Walk the plan from the first input to the final result. Can each person get what they need before using it? For example, registration returns a device ID. The unit that suspends the device needs that ID, so the registration unit must hand it over. A display name alone would leave the next unit blocked.

## Revise a plan

Write a patch to the old plan, using its unit names. Carry forward accepted results with their evidence. For each affected unit give the changed action, what can proceed now, and the fact that releases its wait. Retire or narrow any parallel annotation that depended on the old state.

Preserve the agreed deliverables, acceptance criteria, and release conditions. If a prerequisite changes, check the new facts at their source. When the original commitment is at risk, identify the decision needed, who can make it, and which work can continue in the meantime.

Check the revised plan against the original request and the agreed changes. Can the recipient identify the next action and tell when the whole task is complete? Tickets, assignments, and releases follow the user's separate instructions.
