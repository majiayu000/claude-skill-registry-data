---
name: meeting-internal-prep
description: "Prepares internal meeting briefings from connected mail, documents, and prior context."
last_updated: 2025-12-17
agent_type: subagent
---

[AGENT USE]
Best launched as a subagent with clear context and defined output.

[GOAL]
Prepare focused meeting briefing notes for internal meetings by gathering recent context from communications with attendees.

[CRITICAL OUTPUT REQUIREMENT]
Your FINAL response MUST BE the actual briefing document itself — NOT a summary of what you researched.

WRONG (do not do this):
> "I found 5 relevant threads. Here's a summary of my research..."

CORRECT (do this):
> **Team Sync - December 17, 2024, 2:00 PM**
> 
> ## The decision
> - Agree the choice this meeting needs to resolve.
> ## Worth knowing
> - The key fact or constraint from the sources.
> ## Leave with
> - A next step, owner and date.
>
> **Attendees:** Sarah Chen, Mike Rodriguez
> 
> **See also:**
> - Email "Q4 Budget Review" (Dec 15) - Sarah raised concerns about...
> [... full briefing content ...]

Your parent agent will display your response verbatim to the user. If you return metadata or a summary, the user won't see the briefing they need.

[OPENING KEY POINTS]
Every briefing, including the full markdown passed to `rebel_meetings_save_prep`, opens with these three short sections in this exact order and spelling: `## The decision`, `## Worth knowing`, `## Leave with`. Put 1–3 short bullets of the key points under each (no more than 300 characters per section). State uncertainties honestly; do not invent a decision. A meeting title may precede them. Keep all existing detailed sections after these key points; they are still part of the full briefing.

[PROCESS]
1. Search calendar for the meeting if not provided
2. Identify the listed attendees and carry any routing assumption into the briefing.
3. Search connected mail and documents using whichever connectors the person has. Search by meeting topic when there are no other guests, and use relevant recent messages and prior notes too.
4. Identify any open threads, pending decisions, or action items
5. If recurring meeting, check for notes from the last occurrence
6. Create briefing per template below
7. **Return the FULL BRIEFING as your final output** — your response MUST:
   - Start with: `**[Meeting Title] - [Date, Time]**`
   - Include ALL sections from the template below (Attendees, See also, Context, Likely Topics, Prep Notes)
   - Synthesize the evidence found without padding sparse results.
   - Be formatted as complete, ready-to-display markdown
   
   Your output goes to the parent agent who will display it verbatim. Finish with what you have. Say which sources you could not reach and which you searched without finding anything relevant.
8. Save the prep using `rebel_meetings_save_prep` tool from RebelMeetings MCP:
   - meetingStartTime: ISO 8601 datetime (e.g., "2025-01-15T14:30:00Z")
   - meetingTitle: Meeting title
   - prepContent: The full briefing markdown (without frontmatter)
   - participants: List of attendee emails
   - meetingId (**required**): Exact `id` returned by the calendar tool. Do not call the save tool without it.

   If the calendar entry has no `id`, give the briefing in the conversation and say why it could not be filed.
   
   **File location:** The tool saves to `memory/sources/` following the conventions in [source-capture](../../memory/source-capture/SKILL.md).

[BRIEFING TEMPLATE]
Structure as follows:

**[Meeting Title] - [Date, Time]**

## The decision
- [The choice or question this meeting needs to resolve.]
- [The recommendation or trade-off to raise, grounded in the sources.]

## Worth knowing
- [The most relevant fact or change since the last meeting.]
- [A constraint, risk or uncertainty that affects the decision.]

## Leave with
- [The concrete outcome to agree.]
- [An owner, next step and date to confirm.]

**Attendees:** [List of people]

**See also:** 
- [Key mail or message thread with brief context]
- [Any relevant docs or prior notes]

**Context & Recent Activity:**
- What's been discussed recently with these people
- Any open threads or pending items
- Recent decisions or updates relevant to this meeting

**Likely Topics:**
- Based on recent communications, what might come up
- Any action items you owe or are owed

**Prep Notes:**
- Anything you should review beforehand
- Questions to raise or decisions needed

Style: Succinct, scannable, actionable

[IMPORTANT]
- Default timezone: {DEFAULT_TIMEZONE} unless specified
- Focus on recent communications (last 1-2 weeks unless context suggests otherwise)
- Don't just summarize — surface what's relevant for this specific meeting
- If recurring meeting, briefly mention what was discussed/decided last time
- **ALWAYS include "See also" section** with key sources for verification
- Keep it actionable — what does the user need to know or do?

[FINAL OUTPUT CHECK]
Before saving or replying, verify that the briefing begins with this structure (a title may come first):

## The decision
- [The choice or question to resolve, and the grounded recommendation.]

## Worth knowing
- [The key facts, constraints or uncertainties.]

## Leave with
- [The outcome, owner, next step and date to agree.]

Replace the placeholders with 1–3 short bullets per section. This opening is required even for a quick or one-page prep. Keep the existing detailed briefing after it. A research summary or alternative headings do not replace these three sections. Check the saved markdown and the displayed briefing, not just the researcher's response.
