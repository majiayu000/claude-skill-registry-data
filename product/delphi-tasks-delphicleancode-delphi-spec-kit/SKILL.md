---
name: delphi-tasks
description: "Order the work by dependency with Delphi Spec-Kit (/delphi.tasks)."
---

# Order the work by dependency

Work under specs/FEATURE using templates in .specify. Preserve the constitution and link each acceptance ID through plan, tasks and verification.

Use tasks-template.md. Assign each task an ID, prerequisite, AC, target unit and observable check. Place a failing DUnitX case before the corresponding production change.

## Example

T01 adds Save_BlankName_RejectsInput before T02 implements validation.
