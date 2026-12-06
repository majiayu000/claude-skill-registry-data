---
name: abm-lookalike-targeting
description: "Build a tiered ABM target list by taking the top closed-won accounts from whichever CRM is connected (HubSpot, Salesforce, Pipedrive, MS Dynamics 365 Sales), finding lookalike companies in Firmable, scoring them for fit, and excluding existing customers. CRM-agnostic: detects the connected CRM rather than assuming HubSpot. Use this skill whenever the user asks to build an ABM list, find similar companies to our best customers, expand pipeline using lookalikes, build a Q3 (or any quarter) target list, or anything along the lines of \"find companies like our top accounts\" or \"who should we be targeting next\". Trigger on phrases like \"ABM target list\", \"lookalike accounts\", \"find companies similar to our customers\", \"net-new target list\", or \"tiered target list\"."
---

# ABM lookalike targeting

Take the top closed-won accounts from whichever CRM is connected, expand each into lookalike companies using Firmable's find_similar_companies, score the net-new candidates for fit, and produce a tiered target list saved to Firmable lists with a summary table in chat.

## Workflow

0. Detect the connected CRM: check loaded tools or search for one; HubSpot and other CRMs each follow a dedicated reference file for query syntax.
1. Pull the top N closed-won accounts from the CRM, ranked by aggregate deal value per company.
2. Resolve each seed account to a Firmable company id via bulk_get_companies (credit-charged) or a free name-based filter_search fallback.
3. Expand each seed into lookalikes with find_similar_companies (free), tracking overlap_count and best_rank per candidate.
4. Remove the seeds themselves and any existing customers from the candidate pool.
5. Score and tier the survivors: Tier 1 (overlap 3+), Tier 2 (overlap 2), Tier 3 (overlap 1, ranked by best_rank, capped around 150 total).
6. Save each tier to a Firmable list, reusing existing lists where they already exist.
7. Present a summary table in chat and offer to push Tier 1 to the CRM.
