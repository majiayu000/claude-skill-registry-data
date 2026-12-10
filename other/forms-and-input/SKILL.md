---
name: forms-and-input
description: "Design data-entry and editing forms, including field choice, validation, submission feedback, and recovery."
license: MIT
---

# Forms and input

- Start with the information needed to complete the task. Reuse approved field patterns and the existing validation contract.
- Group fields by what users decide together. Use inline editing for small independent changes and separate steps when later choices depend on earlier answers.
- Choose controls for the value's meaning. Keep labels visible, state units where needed, and preserve leading zeros in identifiers.
- Validate after meaningful input or submission. Associate errors with their fields and explain what correction will let the user proceed.
- Preserve entered values after a rejected save. Put record-level conflicts beside the recovery action and protect entries according to the project's data-handling rules.
- Show when a submission is pending, guard against duplicate activation, and report success after the system confirms it.
- Verify the keyboard path through a successful save, an invalid value, and a rejected submission followed by retry. Check error focus and retained input.
