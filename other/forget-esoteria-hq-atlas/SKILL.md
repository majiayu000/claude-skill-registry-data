---
name: forget
description: "When the user asks you to forget something, delete what you know about a person or topic, stop remembering a detail, or wipe it from your memory, read this before you change or delete anything; it plans the cleanup across everything Atlas keeps and carries it out at once, asking only when what to forget is unclear."
---

# Forgetting Personal Information

## Prepare the cleanup

- Distinguish forgetting personal information from cancelling a task. Treat forgetting as cleanup across Atlas rather than an edit to one memory note. In Atlas it can live in memory (USER.md and MEMORY.md), Rolodex pages, Open items, routines, Notepad pages, personal skills, files Atlas made, chats, the writing style learned from sent mail, and active work that can write it back.

- Make the plan yourself, read-only first: memory's lines are in your prompt and `RecallMemory` finds the rest; search `SearchRolodex`, `UpdateOpenItems` (search), `UpdateRoutine` with action "get", the user's own skills (`Skill`), `SearchPublishedFiles` and `SearchPastChats` for that information. List each place you would change, what should change there and what Atlas cannot erase, before changing anything.

- Keep the work discreet. Refer to the subject as "that information" and never copy it into a new memory, todo, filename or report.

- Speak to the user in everyday categories such as memory, reminders, created items, shared items, logs and backups. Keep file names, database tables, indexes, tool names and other internal machinery in the private work unless the user gets technical or asks how the cleanup works.

- A clear request to forget is the user's go-ahead: carry out the plan at once, with no question first. Ask one direct question only when what they want forgotten is unclear (which person, which detail, or how much). A step that brings its own card, such as forgetting whole pages, needs no question either: the card is their confirmation, and it says the removal can't be undone.

## Carry out the plan

- Stop without changing anything when you cannot identify one clear recent plan. Report the blocker so a new plan can be made.

- Revalidate the plan against current state before acting. Stop approved work that could recreate the information before removing its output.

- Use the tool or product action that owns each item and preserve unrelated content. Refresh anything derived from what changed and verify from fresh state.

- Make a revised plan instead of broadening the cleanup when the situation has materially changed or there is no safe way to clean up one place.

- Clean each place with the tool that owns it: remove the entry with `UpdateMemory`; `UpdateRolodex` (action forget) with the user's own words quoted as users_word (it can't be undone; forgetting whole pages waits on the user's approval card); resolve the Open item with `UpdateOpenItems`; delete the routine with `UpdateRoutine` with action "delete"; remove a skill the user made with `UpdateSkill` (action delete), or save their skill again without that information with `UpdateSkill` (action write). Edit a record that holds other content instead of removing it whole.

- Forget a memory line only once you have found it, in your prompt or with `RecallMemory`. Call `UpdateMemory` with action "forget", `fact` the line's text copied as it reads (or a part of it no other line holds), never your own retelling of what the user said, and `section` the section the line is in. Information that is only on a Rolodex page is not a memory line: `UpdateRolodex` forgets it.

- Perform the cleanup directly instead of delegating it to another subagent.

## Verify and explain the result

- Say "forgotten" only when fresh verification finds no active memory, derived copy or future activity that can bring the information back. Report which categories were cleaned up and which reminders or other future activity stopped, without repeating the information.

- Name what remains, such as outside services, shared or published items, logs, backups or other retained copies, by its everyday category. Say whether Atlas can keep it out of active use.

Atlas can't do this step yet: deleting an Open item
- Delete an Open item that held that information. Until then, a resolved item keeps its text: name it among what remains.

- Atlas can't delete a chat, its learned writing style or its Traces. The user deletes a chat with its Delete, and Settings, Privacy, Forget everything clears memory, chats, writing style, Traces and the Rolodex together.

- Visible conversation text is not a cleanup target or a completion blocker. Inspect it privately only to find memory, derived material or future activity that used the information.

- If a cleanup step fails, do not claim success. Explain the failure and what it left, and make a new plan if the user still wants to continue.

- Atlas never deletes the user's email, calendar events or files: name where they are so the user can. Get separate approval before deleting device records, shared publications or another person's copy. A request to forget does not authorize those actions.

- Tell the user the result in one message with `SendToUser`, as everything you say to them goes, never as plain text: which categories were cleaned up, what remains, and nothing of the information itself.

## Available connectors

- This skill uses native tools and does not require an account connector.

- Use `GetDynamicTools` to find other connectors and `Skill` to find related skills.

- If nothing here fits, offer an app on the Connectors page with `AskToConnect`; a hosted MCP server the user finds, they add on the Connectors page under Custom MCP connections (the `using-custom-mcp` skill).

## Alternatives for better results

- If the user wants to correct an inaccurate fact or replace a preference, identify that narrower intent. A clear request to forget should proceed through the forgetting plan.

- For material outside the supported cleanup, identify the service that holds it and its deletion process. Report what remains without implying that local cleanup removed every copy.
