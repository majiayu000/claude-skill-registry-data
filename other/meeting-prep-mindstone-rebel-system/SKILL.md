---
name: meeting-prep
description: "Prepares briefing notes for any meeting by detecting if it's internal or external and routing to the appropriate prep skill."
last_updated: 2025-12-17
agent_type: main_agent
---

[GOAL]
Prepare meeting briefing notes by automatically detecting the meeting type and using the right preparation approach.

[OPENING KEY POINTS]
Every briefing, including the full markdown passed to `rebel_meetings_save_prep`, opens with these three short sections in this exact order and spelling: `## The decision`, `## Worth knowing`, `## Leave with`. Put 1–3 short bullets of the key points under each (no more than 300 characters per section). State uncertainties honestly; do not invent a decision. A meeting title may precede them. Keep all existing detailed sections after these key points; they are still part of the full briefing.

## Meeting coach

If the prep instructions (the coach's `[COACH PREP INSTRUCTIONS]` block, or
what the person asked for) name a coach for this kind of meeting, call
`rebel_set_meeting_coach` for this meeting with that coach name. The tool uses
this meeting's occurrence. It never replaces a coach already picked without
asking. Leave the coach as it is when the prep instructions name no coach.

[PROCESS]
1. Use the supplied calendar occurrence when it identifies the meeting. Otherwise find the meeting on the calendar by name, time or next upcoming. Pass the exact calendar event id to the routed prep skill as `meetingId` for `rebel_meetings_save_prep`. If no id is available, give the briefing in the conversation and explain why it could not be filed.
2. Check the attendee list:
   - If no other guests are listed, prepare as an internal meeting and state the assumption in the briefing.
   - If ALL attendees are from {COMPANY_DOMAIN} → Internal meeting
   - If ANY attendees are from outside {COMPANY_DOMAIN} → External meeting
   - If the evidence is unclear, prepare as internal and state that assumption. Treat an unclear name as the meeting topic, not a company.
3. Route to the appropriate skill:
   - **Internal**: Use [meeting-internal-prep](../meeting-internal-prep/SKILL.md) for connected mail, documents and other relevant context.
   - **External**: Use [meeting-external-prep](../meeting-external-prep/SKILL.md) for the same sources plus research on confirmed people and organisations.
4. **VERIFY the subagent output**: When the subagent Task completes, check that you received a proper briefing document. A valid briefing:
   - Starts with a bold title and the meeting date or time
   - Opens with `## The decision`, `## Worth knowing`, `## Leave with`, each with a few short bullets, before all existing detail
   - Includes See also and the detailed sections in the routed skill's template
   - Contains actual content (not just "I searched for emails and found...")
   
   If the subagent returned metadata/summary instead of the actual briefing, tell the user: "The skill returned incomplete results. Let me show you what I can based on what was gathered."
   
5. **Display the briefing prominently**: Copy the subagent's full briefing into your response. The briefing IS the deliverable — the user is here to see it. Example format:
   
   > Here's your briefing for the meeting:
   >
   > **Team Sync - December 17, 2024, 2:00 PM**
   >
   > ## The decision
   > - [Choice to resolve]
   > ## Worth knowing
   > - [Key fact or constraint]
   > ## Leave with
   > - [Outcome, owner and date]
   >
   > **Attendees:** [names]
   > 
   > [rest of briefing...]

[USAGE EXAMPLES]
- "Prepare me for my next meeting"
- "Prep me for my 2pm meeting"
- "Get me ready for the meeting with Sarah"
- "Meeting prep for the Q4 planning session"

**Example briefings** demonstrating best practices:
- [Internal Strategic Meeting](examples/internal-strategic-example.md) - Q1 budget allocation decision with exec team
- [Internal Operational Meeting](examples/internal-operational-example.md) - Sprint planning with blockers and prioritization
- [External Sales Meeting](examples/external-sales-example.md) - Discovery call with enterprise prospect, deep stakeholder research
- [External Strategic Partnership](examples/external-strategic-example.md) - Integration partnership discussion with power dynamics

[IMPORTANT]
- **When asked for relative meetings** (e.g., "my next meeting", "my 2pm meeting"), always check the current time first to ensure you're finding the correct meeting relative to NOW
- Default to the user's next upcoming meeting if not specified
- If the calendar can't confirm the meeting, use the available details and say what you couldn't verify. Continue automatic prep and requests that supply meeting details without asking for input or guessing an id. In a chat, ask one short question only if nothing identifies which meeting the person means.
- Prepare even when there is no video link or Notetaker. Say in the briefing whether you prepared for an internal or external meeting.
- **NEVER fabricate briefing content.** If the subagent fails to return a proper briefing, tell the user what went wrong — do not fill in the gaps yourself.

[FINAL OUTPUT CHECK]
Before saving or replying, verify that the briefing begins with this structure (a title may come first):

## The decision
- [The choice or question to resolve, and the grounded recommendation.]

## Worth knowing
- [The key facts, constraints or uncertainties.]

## Leave with
- [The outcome, owner, next step and date to agree.]

Replace the placeholders with 1–3 short bullets per section. This opening is required even for a quick or one-page prep. Keep the existing detailed briefing after it. A research summary or alternative headings do not replace these three sections. Check the saved markdown and the displayed briefing, not just the researcher's response.
