---
name: pr-review-security
description: Review a pull request only for unsafe input handling, secrets, and permission changes, and leave findings ranked by severity. A copy of pr-review narrowed to security.
license: Apache-2.0
metadata:
  category: security
---

# PR security review

Read the diff. Ignore style and naming.

For each change ask three questions: does it pass untrusted input to a shell, a query, or a file path, does it add or log a secret, and does it widen who can read or write something.

Report findings most severe first. Each finding names the file and line, states the defect in one sentence, and gives the input that triggers it.
