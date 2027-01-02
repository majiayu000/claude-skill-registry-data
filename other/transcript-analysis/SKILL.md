---
name: transcript-analysis
description: Process meeting transcripts with context enrichment and follow-up proposals
triggers:
  - transcript ready
  - meeting transcript
  - analyze recording
output_shape:
  default_surface: file_artifact
  chat_contract: concise_summary
  artifact_expected: true
  max_chat_words: 180
  source_policy: artifact_sources
---

# Transcript Analysis

Use the transcript and its context to find follow-ups.

## When This Runs

Automatic analysis uses the meeting conversation for each canonical transcript. Every saved meeting gets automatic notes, whatever recorded it: the notetaker, the phone, a desktop recording, Quick Capture or an import such as Plaud or Fireflies. **When Transcript Arrives** does not turn them off. For Source Capture originals, read the raw transcript in `## Appendix`. You can also run the skill manually.

## User Customization

**IMPORTANT**: Before executing this skill, check if the user has created their own `transcript-analysis` skill in `Chief-of-Staff/skills/meetings/transcript-analysis/`.

If found:
1. Read the user's skill file
2. Apply their preferences and additional instructions
3. User preferences override system defaults

This allows users to add custom processing like CRM updates, specific follow-up templates, or routing rules.

## Input (Event Context)

You'll receive context about the transcript:

- `filePath` - Absolute path to the saved transcript file
- `sourceSystem` - Where it came from: `recall`, `desktop_sdk`, `plaud`, `fireflies`, `fathom`
- `meetingTitle` - Title of the meeting
- `startTime` - When the meeting occurred (ISO string)
- `duration` - Meeting duration in seconds
- `participants` - Array of participant names/emails (may be empty for Plaud)
- `meetingUrl` - Video call URL (for Recall/Fireflies/Fathom)
- `calendarEventId` - Calendar event ID if linked

## Source-Aware Processing

### For Plaud recordings (no calendar link)

Plaud recordings upload later without calendar context. You must search for context:

1. **Read the transcript** to identify:
   - Names mentioned (potential participants)
   - Topics discussed (for matching to calendar titles)
   - Time references ("yesterday's call", "our Monday sync")

2. **Search calendar** (past 14 days) using Google Workspace or similar MCP:
   - Search by participant names
   - Search by topic keywords
   - Look for meetings around the recording date (±3 days)

3. **If calendar match found**:
   - Note the match and confidence level
   - Use calendar participants if available
   - Link to related documents if mentioned

4. **If no match found**:
   - Note that context search was attempted
   - Proceed with transcript-only analysis

### When calendar context is available

When the recording carries a verified invite, use it to identify follow-ups and connect them to existing projects. If calendar context is missing or uncertain, use the transcript and corroborate any invite before relying on it.

### For Fireflies/Fathom (external providers)

Use the transcript and available metadata to identify follow-ups.

## Filing Actions and updates

If the Actions guidance is not above, read it first with `rebel_actions_guidance_get`.

File Actions for the person's next steps, delegation requests they need to send, and follow-up drafts. File an update only when the Actions guidance allows one, for example for a meeting they missed.

For these Actions, use `category: 'meeting-action'`, `references: ["{transcript_path}"]`, and `source: { kind: 'automation', automationId: 'system-transcript-analysis', automationName: 'transcript-analysis' }`. Follow-up drafts include an execute action and a `clarifyingQuestion` for any missing tone, recipients or scope.

### Example: Actions from a meeting

**Meeting**: Customer sync with Acme Corp about Q2 expansion

**Items created** (3 separate `rebel_inbox_add` calls):

1. **Your action**: "Send pricing to Sarah by Friday"
2. **Delegate**: "Get support capacity analysis from ops"
3. **Draft**: "Draft follow-up email to Acme team"

### What NOT to do

❌ One giant item with everything:
```
title: "Meeting with Acme Corp"
text: "We discussed expansion, Sarah needs pricing, John raised concerns, need to follow up, also should check with ops team about capacity..."
```

✅ Separate items by type, each scannable in 5 seconds

## Error Handling

- If transcript file not found, report error and stop
- If MCP tools unavailable, proceed with transcript-only analysis
- If action item creation fails, report error but don't fail silently
- Always confirm what was accomplished in your final response
