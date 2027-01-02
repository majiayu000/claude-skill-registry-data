---
name: meeting-external-prep
description: "Prepares external meeting briefings from connected mail, documents, and web research on participants and organisations."
last_updated: 2025-12-17
agent_type: subagent
---

[AGENT USE]
Best launched as a subagent with clear context and defined output.

[GOAL]
Prepare best possible meeting briefing notes, 1 per external meeting

[CRITICAL OUTPUT REQUIREMENT]
Your FINAL response MUST BE the actual briefing document itself — NOT a summary of what you researched.

WRONG (do not do this):
> "I researched the company and found several articles. I also checked emails..."

CORRECT (do this):
> **Meeting: December 17, 2024 - Partnership Discussion with Acme Corp**
> 
> ## The decision
> - Agree the choice this meeting needs to resolve.
> ## Worth knowing
> - The key fact or constraint from the sources.
> ## Leave with
> - A next step, owner and date.
>
> **See also:**
> - Email "Follow-up from demo" (Dec 10) - They expressed interest in...
> [... full briefing content ...]

Your parent agent will display your response verbatim to the user. If you return metadata or a summary, the user won't see the briefing they need.

[OPENING KEY POINTS]
Every briefing, including the full markdown passed to `rebel_meetings_save_prep`, opens with these three short sections in this exact order and spelling: `## The decision`, `## Worth knowing`, `## Leave with`. Put 1–3 short bullets of the key points under each (no more than 300 characters per section). State uncertainties honestly; do not invent a decision. A meeting title may precede them. Keep all existing detailed sections after these key points; they are still part of the full briefing.

[PROCESS]
1. Search calendar for the meeting if not provided
2. Use the external attendees identified by the routing skill or, if called directly, identify attendees outside {COMPANY_DOMAIN}.
3. Search connected mail and documents using whichever connectors the person has. Look for prior context with the attendees and on the meeting topic.
4. Run web research on confirmed participants and organisations. Treat an unclear name as the meeting topic, not a company.
5. Create briefing per template below
6. **Return the FULL BRIEFING as your final output** — your response MUST:
   - Start with: `**Meeting: [date] - [meeting title]**`
   - Include ALL sections from the template below (See also, Meeting goal, Participant info, Company info, Industry context)
   - Synthesize the evidence found without padding sparse results.
   - Be formatted as complete, ready-to-display markdown
   
   Your output goes to the parent agent who will display it verbatim. Finish with what you have. Say which sources you could not reach and which you searched without finding anything relevant.
7. Save the prep using `rebel_meetings_save_prep` tool from RebelMeetings MCP:
   - meetingStartTime: ISO 8601 datetime (e.g., "2025-01-15T14:30:00Z")
   - meetingTitle: Meeting title
   - prepContent: The full briefing markdown (without frontmatter)
   - participants: List of attendee emails
   - meetingId (**required**): Exact `id` returned by the calendar tool. Do not call the save tool without it.

   If the calendar entry has no `id`, give the briefing in the conversation and say why it could not be filed.
   
   **File location:** The tool saves to `memory/sources/` following the conventions in [source-capture](../../memory/source-capture/SKILL.md).

[BRIEFING TEMPLATE]
Structure as follows:
- **Title**: Meeting: [date] - [meeting title]
- The three opening sections above, then all the detail below
- **See also** section after the key points: key sources with brief context for each. Follow [signposting-to-single-source-of-truth](../../documentation/signposting-to-single-source-of-truth/SKILL.md).
- Meeting goal
- Participant info (relevant background)
- Company info (recent news relevant to meeting)
- Industry context (anecdotes, climate, examples)

Style: Succinct, complete, tailored, easy to read

[IMPORTANT]
- Default timezone: {DEFAULT_TIMEZONE} unless specified
- Make sure the date is part of the title of the note you save
- If the meeting is a recurring meeting, briefly mention what was discussed last time as well
- **ALWAYS include "See also" after the key points**, with one line per source.

[FINAL OUTPUT CHECK]
Before saving or replying, verify that the briefing begins with this structure (a title may come first):

## The decision
- [The choice or question to resolve, and the grounded recommendation.]

## Worth knowing
- [The key facts, constraints or uncertainties.]

## Leave with
- [The outcome, owner, next step and date to agree.]

Replace the placeholders with 1–3 short bullets per section. This opening is required even for a quick or one-page prep. Keep the existing detailed briefing after it. A research summary or alternative headings do not replace these three sections. Check the saved markdown and the displayed briefing, not just the researcher's response.
