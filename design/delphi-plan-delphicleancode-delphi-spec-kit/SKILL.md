---
name: delphi-plan
description: "Design Delphi contracts and dependencies with Delphi Spec-Kit (/delphi.plan)."
---

# Design Delphi contracts and dependencies

Work under specs/FEATURE using templates in .specify. Preserve the constitution and link each acceptance ID through plan, tasks and verification.

Use plan-template.md. Map each AC to a unit and interface, dependencies, ownership, transaction scope and failure handling. Flag UI thread boundaries and migrations.

## Example

Inject ICustomerRepository into TCustomerService and keep validation outside the form.
