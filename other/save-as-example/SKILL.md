---
name: save-as-example
description: "Save a finished output as an example for the skill that made it. Teach the skill from your changes, remember this version, or use it as a template next time."
use_cases:
  - "Save this as an example"
  - "Teach this skill"
  - "Remember this version"
  - "Use this as a template next time"
tags: [skills, examples, personalisation]
last_updated: 2026-12-24
tools_required: [Read, Write, LS, AskUserQuestion, save_skill_example, inspect_prior_turns, get_tool_call, rebel_operator__manage]
agent_type: main_agent
---

# Save as example

**First check what the person wants to save**, even on repeats and continuations. Reading, using or
@mentioning a skill to write a chat reply never makes that reply a skill result. If the request is about
chat text alone, **stop immediately** and give the reply below, even after a previous save.

- For a file they attached as an example in the current save request, Read
  `rebel-system/skills/system/save-as-example/saving.md` and follow **Files the person attached**.
- A file in their workspace is never chat text. For one they name or point to in the current save request
  (“this article”, including one this conversation wrote or edited), Read that file, then Read
  `rebel-system/skills/system/save-as-example/saving.md` and follow **Files the person attached** with its text.
- For a selected file or sent draft, continue only if the current save request has a `Result key:` line
  for that result. Use an earlier key only when continuing that same request, including after an answered
  card or on a retry the tool requests. Never invent a key or borrow one from another request.
  Read `rebel-system/skills/system/save-as-example/saving.md` and follow the keyed result steps.
- For something already saved in their Examples, or text the person typed or pasted in the current
  request to keep as good or bad, with no skill to teach, Read
  `rebel-system/skills/system/add-an-example/SKILL.md` and follow that instead of this skill.
- **Otherwise stop.** Ask nothing, write nothing (no new skill) and call no tools. Reply with only these
  three sentences, verbatim in English or translated into the person's language. Keep both button names
  unchanged.

   > This was a chat reply, so I can’t keep it as an example.
   > Attach the reply as a text file here and ask again.
   > Or press **Good as it is** or a button starting with **Teach** when it appears under a file or sent draft from one of your skills.
