---
name: using-slack
description: "When the user wants Slack work beyond one quick read: searching or summarizing a channel or thread over a period, catching up on many conversations, or sending a message or reply to a person, channel or thread, read this before your first Slack step."
---

# Using Slack

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Slack through Slack Web API using the connected user/workspace grant. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Use FindSlackPeopleAndChannels to resolve people and channels, SearchSlack to locate evidence, ReadSlackConversation for thread context, and DraftExternalMessage for the exact destination and message. Preserve workspace, channel and thread IDs; a display name alone is not a destination. See workflows for search, summaries and messaging.

Read references/workflows.md for the task procedure. Discover the exact operation schema before
calling it and select the requested account. Describe missing capabilities honestly; guidance
cannot add a tool, grant or plan feature. Only tools offered in this run may execute.

## Results and repair

Keep native IDs, source/account identity, timestamps and any next-page or job handles. Separate
complete, partial and empty results. Read back a changed target or retain an authoritative
receipt before claiming completion. An uncertain write requires reconciliation before retry.

Use the returned distinction between reconnect, missing permissions, unavailable feature,
rate limit and temporary failure. Reconnecting does not repair a missing vendor app scope or
resource share by itself. Existing review, Compose and routine-source rules remain authoritative.
