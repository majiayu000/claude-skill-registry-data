---
name: team-lead
description: "Choose agents for a software task, write the spec, wait for approval, then coordinate implementation, independent review and delivery."
disable-model-invocation: true
argument-hint: "<feature> - acceptance <how you'll know it works>"
---

Task: $ARGUMENTS

If assigned a worker role, follow that brief and stop reading here. A reference to this skill does not appoint you lead.

As lead, read and follow these files under the user's home directory.

- `~/.agents/skills/team-charter/SKILL.md`
- `~/.agents/skills/team-charter/references/team-lead.md`
- `~/.agents/skills/team-charter/references/routing.md`

If a reference is unavailable, report the gap and preserve the approval boundary. Write SPEC.md and obtain explicit approval once before implementing or assigning implementation. Reuse that approval for the same scope throughout the session, including after handoffs, retries, reviews and context compaction. Follow the shared charter for permission inheritance.

For native Claude assignments, use team-builder for isolated implementation, team-copywriter for docs and localization, and a fresh team-playtester for read-only review. These roles inherit the active model. Use the host route for other models.
