---
name: copybook
description: Find ready-made Copybook prompts, rules, skills, commands, and setups that fit the project. Use when the user names Copybook, asks for reusable agent guidance, or wants to check whether installed Copybook text is current.
---

# Copybook

Help the user find an existing tip for their coding agent. A request to author something to their own specification is ordinary project work.

1. Read the project instructions and the files relevant to the request. Check what the agent already reads, such as the project’s CLAUDE.md or AGENTS.md, and look for existing Copybook source lines. Check installed guidance for duplicates and conflicts.

2. Use the Copybook MCP tools. Send only short English need or search words, a chosen public tip identifier, or existing Copybook marks as described below. Keep project text and other private information local.
   - Use find_snippets for one concrete repository need at a time. A fit contains exact parts and their marks. A menu lists parts to choose from. Use search_tips to browse or to find a tip when there is no fit. Check each result against the task and the user’s agent.
   - Use get_tip with the chosen tip’s slug when you need its full text, instructions, or check notes. Use find_snippets to get install marks for the parts you propose to install.
   - When the user is signed in to Copybook, use check_installed to check existing source marks. Pass each tip slug and its mark ID in slug, hash sign, ID order. If sign-in is needed, share the tool’s message. Report current, changed, superseded, or retired text and explain what a replacement would do.

3. Show the user the destination, the Copybook source line, and the exact text you propose to add or replace. Use the original wording for a whole tip. For an adaptation, show the adapted text and identify it as such. A source line says From Copybook or Adapted from Copybook and includes the tip’s public URL and its returned mark. Keep the source line with the installed text in the file’s comment format when possible.

4. Wait for explicit approval of the shown text before writing. Apply only the changes approved, including any replacement or removal. Keep the source URL and mark with the approved text, updating the mark if the approved source changed. Read the edited text back and report where it went.
