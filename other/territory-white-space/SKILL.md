---
name: territory-white-space
description: "See the ICP-fit accounts in your territory that are not already in any of your Firmable lists: your uncovered market."
---

# Territory White Space Finder

Find the market you are not yet working. This returns ICP-fit accounts in your territory that are not already in your named Firmable lists, with a whitespace count and coverage ratio. No CRM access needed.

## Workflow
1. Parse the ICP criteria and the named lists to exclude.
2. Run the ICP search, excluding the named lists.
3. Compute the whitespace count and the coverage ratio.
4. Return the first 20 uncovered accounts.
5. Offer the suggested follow-ups.
