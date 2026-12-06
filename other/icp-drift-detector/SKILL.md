---
name: icp-drift-detector
description: "See how many accounts in a list still fit your ICP and which have drifted out."
---

# ICP Drift Detector

Keep a list honest. This compares every account against your ICP and shows how many still fit, how many have drifted, and exactly which criteria each drifted account fails.

## Workflow
1. Parse the ICP criteria and the named list.
2. Count accounts matching all ICP criteria versus those that do not.
3. Break the drift down by failing criteria: size, geography, industry.
4. List the specific drifted accounts and the criterion each fails.
5. Note that this identifies drift but does not modify the list.
