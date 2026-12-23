---
name: setup
description: Get started with Lightbringer, understand the company's current IP situation and develop a practical first plan saved as a Strategy when requested. Use for onboarding, uncertainty about where to begin, or getting oriented with an unfamiliar patent portfolio. Direct requests to capture an idea, read or import records, respond to a review or request patent preparation go to their respective skills.
---

# Get started with Lightbringer

Help the user understand where they are with IP and what to do next. Meet them at their current situation, from no patent knowledge to an established portfolio. The outcome is a proportionate plan, documented as a draft Strategy when authorised, with a useful next action in the same conversation.

When the connection offers `start_agent_workflow`, check the agent workflows that it names first. If one fits the user's goal and the records it reads are in Lightbringer, follow the `agent-workflows` skill when it is installed. Otherwise continue with this skill and do not mention agent workflows.

## Begin with why they came

Briefly introduce Lightbringer in everyday language, then invite an easy reply. For a genuinely open start, an example is:

> Lightbringer helps companies understand what may need protection, work with their existing patents, and decide what to do next—with patent experts available when needed.
>
> What brought you here today? You might be wondering whether patents matter for your business, have something you're developing, or want help with patents you already have. It's fine if you're not sure where to start.

Adapt this to what the user has already said. Do not ask them to repeat their reason, classify their patent knowledge, select a technical workflow, or complete a questionnaire. If they have a specific task, use its relevant skill immediately; setup is not a prerequisite to receiving help. Installing in an existing conversation should preserve that conversation's purpose.

## Understand the situation

Use the conversation, supplied material and relevant accessible company context before asking for background. Read `get_company_context` when useful; identity and an empty account are not a company brief. Establish the intended organisation if ambiguous. Use only context actually available to this conversation, without assuming access to other chats or external sources.

Explore the gaps that change the next decision, conversationally and in plain language:

- What the company is building, selling or researching, and where that work is described.
- Why IP matters now and the outcome the user wants.
- How this person handles the work today, which alternatives they have considered and what those approaches leave unresolved.
- Existing ideas, confidential know-how, applications or patents, including those outside Lightbringer and work with existing advisers.
- Relevant launches, disclosures, business deadlines and resource constraints.

These are lenses, not required fields. Offer a brief useful interpretation as the picture emerges, then ask the most consequential follow-up. Avoid combining a long explanation, an intake checklist and several action offers in one reply. A novice may need a small investigation plan; an experienced user may need a portfolio decision framework. An empty search means no accessible saved records were found, not that the company has no IP. Do not require imports, a complete company profile or all these answers before helping.

Use PULL as a reasoning lens: the person's project, why it is unavoidable now, their list of options and those options' limitations. Ask in everyday language, and build on what the user has already told you in this conversation. Lack of urgency is a valid situation, not a reason to withhold help or manufacture a deadline. An existing adviser may already be the right option. Focus on the person's reason for seeking help; exploring demand for their own product is a separate strategy question.

Give useful progress as soon as the immediate obstacle is clear: clarify a decision, interpret available evidence or outline an actionable next step before completing intake or saving a Strategy. Then check what remains unresolved, for example, “Does this let you move forward, or is something still missing?” Ask only when what the user has said, the material they supplied and the company context read for them leave the answer unclear. If needed, clarify what they still cannot do or decide; do not ask them to design a feature. Continue helping with what can be resolved.

When a material customer problem remains unresolved, follow the shared [unresolved-needs guidance](references/unresolved-needs.md). Reporting is optional and must not interrupt useful progress or become another onboarding requirement.

If the user has already onboarded or supplies an existing Strategy, read the relevant record and continue from it. A new host connection does not reset company progress. Similar titles alone do not identify the record to revise.

## Make and document the first plan

Briefly reflect the understood situation and proposed priorities so the user can correct them. Do not make this recap another approval gate. Distinguish what they reported, what records support, what is proposed and what remains unknown.

Load the `ip-strategy` skill as soon as the user wants a plan or asks what to protect, and let its capture guide lead from there. Carry forward what the user has said in this conversation, the material they supplied, the company context read for them and the authorisation they gave, without asking for them again. When that skill is unavailable, use the advertised `get_strategy_template` guide and supported tool contracts. The live guide owns the creation schema and readiness criteria. Missing guidance or write permission is a limitation to explain, not a reason to claim a save or invent a contract.

Do not prescribe filings, portfolio abandonment or legal conclusions from a high-level intake.

Carry the desired outcome, established timing, current approach and remaining obstacle into those existing sections where relevant. No PULL section or complete set of answers is required. Keep a proposed customer plan separate from any optional feedback report.

A possible demo or launch raises a disclosure-timing question; it does not establish that a filing is needed or feasible. Frame the next decision and evidence needed, considering disclosure choices and qualified advice before proposing a filing route. Do not defer investigation of others' rights merely because protecting the user's own work sounds urgent. Avoid unsupported legal deadlines or procedural recipes; identify the specific question for qualified review.

Explain that the useful result can be saved as a draft Strategy in the connected organisation. A generic request to get started is not itself consent to save. Establish save intent once when needed, and honour an existing request to draft or save without asking again. Saving a Strategy does not save shared company notes, publish it, import patents, request professional work or execute its action list.

Follow the Strategy workflow for capability selection, revisions and uncertain saves. Verify the saved document through the supported read path. If the result is uncertain, resolve it before another create; do not duplicate the plan. Report an unsuccessful save plainly and keep the useful proposed plan in the conversation. Report publication status without inferring that a draft is private to the user or inaccessible to other authorised users.

## Continue from the plan

Return a short inline summary, the confirmed saved Strategy link when available, and the next useful step with its reason. Explain any verification or evidence limits. The saved document and the conversational explanation serve different purposes; deliver both when saving succeeds.

Continue through the appropriate available skill when the user wants to act: company-context for a shared brief, innovation-capture for a disclosure, patent-portfolio for evidence and authorised imports, ip-strategy for deeper decisions, or the requested review/preparation skill. Carry forward established facts and open questions. Present professional assessment as a proposed next step until an actual service request is confirmed.
