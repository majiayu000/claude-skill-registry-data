---
name: ip-strategy
description: Build, review and update an actionable IP strategy in Lightbringer through MCP. Use for company, product or technology strategies, protection priorities, portfolio decisions and revising a saved Strategy. Innovation registration, patent imports, filing requests and formal document-review responses are separate skills.
---

# IP strategy

Help the user see what matters to their organisation, what protects it today and what to do next, then create or refine a Strategy when requested. The external assistant does the reasoning and authoring; Lightbringer supplies accessible records, current capture guidance and tools for saving the result.

Read the [strategy playbook](references/strategy-playbook.md) when developing or assessing the direction. Read the [MCP workflow](references/mcp-workflow.md) before capture or any save; it owns tool selection, edits, publication and recovery.

When the connection offers `start_agent_workflow`, check the agent workflows that it names first. If one fits the user's goal and the records it reads are in Lightbringer, follow the `agent-workflows` skill when it is installed. Otherwise continue with this skill and do not mention agent workflows.

## What done looks like

- **Analysis or review:** the user has the assessment they asked for. Nothing is saved.
- **New Strategy:** done for now when the user says it is enough, or when the user recognises the picture of the scope, each item in it is supported by evidence or marked unknown, nothing with a date on it is left unasked, and the user has chosen what happens first. Start that step in the same conversation where a tool allows it; otherwise say who needs to do it. A saved draft records progress; it does not finish the work. When the user stops early, say once what is left open and stop.
- **Revision:** the requested change is integrated into the same record and everything unrelated is preserved.

After a save, read the Strategy back and check its title, status and content against what was intended before describing it. If the readback fails, say that the write is confirmed and the content is unverified; do not repeat the write. Then give the link and publication status, the material changes and the unresolved decisions. Until the work is done, end each reply by carrying on with a step that needs no request, or by asking for the one thing that moves the strategy furthest and saying what you will do with it. Later changes refine the same record.

## What needs the user's request

Reading, analysing and proposing need no approval. Each of these needs its own explicit request, and an existing request is honoured without asking again:

- Saving a draft Strategy. A request to draft or save one is enough; a request for analysis is not.
- Publishing, returning to draft or deleting a Strategy.
- Importing patents, changing shared company notes or innovations, requesting filing work, payments or contacting advisers. Strategy work authorises none of these, and writing an action into a Strategy does not carry it out.
- Sending confidential technical or commercial context to any channel outside Lightbringer.

Lightbringer provides tools for searching published patents. Using other web or patent search services sends query terms directly to those services, where Lightbringer cannot control their confidentiality. Those terms may reveal an unpublished invention.

General technical terms can reduce disclosure risk. When it is unclear which confidential details may be shared with an outside service, explain what the service would receive and clarify the intended scope.

An independent search may duplicate work already underway in a Lightbringer agent workflow. Keep findings from separate searches distinguishable from the workflow result.

Do the work yourself, including forming a view on legal questions, and mark that view as an assistant's for a patent attorney to check. Only that check and a filing need the attorney. Report a schedule, a monitoring run or a professional service request only when the service confirms it.

## Establish the brief

Establish which company, client or business unit the strategy concerns, what the strategy is for and the area it covers, proposing these from the evidence where the user has not stated them. Company, product and technology strategies may coexist. `get_company_context` recovers the shared brief; account identity, a country or a website do not establish the business, and a complete company profile is not a prerequisite for a scoped strategy.

Choose the path from the request:

- **New capture:** retrieve `get_strategy_template` and follow it. The live guide owns the interview, readiness, document form, voice and saving.
- **Analysis or review:** read the selected Strategy.
- **Targeted update:** read the selected Strategy and edit it. Reading and editing need neither the guide nor a new interview.

Read the user's material and the relevant accessible records before asking them to repeat background. Read the invention disclosure with `fetch` and `include_asset: true` when a document view shows only a title or boilerplate. To find related Strategies, `search` filtered to `strategy` without topic keywords. Keep retrieval proportional to the brief: a product decision does not require a complete portfolio audit, and a question about what to protect is not answered by the first documents supplied. When the material is long, add what each source establishes to the picture before reading the next, and work from the picture.

An empty result describes what was searched, not what the organisation has.

## Develop the direction

Connect each priority to what the organisation is trying to achieve, relevant assets or capabilities, the evidence, a meaningful trade-off and an action. Consider plausible alternatives, including deferring action, rather than treating more patent filings as the default objective.

Keep four things apart throughout, including when reusing an earlier Strategy: decisions the organisation has adopted, recommendations still proposed, facts on record and assumptions. Keep what the user reports apart from verified saved records. Where sources conflict, say so rather than choosing the version that supports a preferred conclusion.

## After the Strategy is saved

Once a Strategy is published, follow [inviting collaborators](references/inviting-collaborators.md) to offer once to invite the people who own the decision, or when the user asks.

If useful assistance leaves a material customer problem unresolved, follow the [unresolved-needs guidance](references/unresolved-needs.md). Keep helping; reporting requires approval of the exact report and recipient.
