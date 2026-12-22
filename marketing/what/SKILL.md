---
name: what
description: >
  Alex Tong's /what — says in a sentence what this conversation's main goal is, then where it is
  in the plan: what is done, what is in progress, what is next, and what is waiting on the user.
  Use when the user runs /what or asks "what was this about?", "what are we doing?", "where are
  we?", "what's left?", "where are we in the plan?". Reads the conversation only; calls no tools
  and changes nothing.
model: inherit
disallowed-tools: ["Edit", "Write", "MultiEdit", "NotebookEdit", "Bash"]
---

# /what

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

Answer two questions: **what is this conversation for, and where are we in it?** Use only this conversation. Do not call tools, do not continue the work, and do not update a to-do list. This is a report, not a step.

## 1. Name the goal

One or two short sentences, in plain words someone new to the topic would follow: the outcome the user set out to get, not the steps toward it.

- If the goal changed along the way, give the current one.
- If the user asked for several unrelated things, name the main one and add "plus N smaller asks".
- No jargon, file names or tool names unless the goal is about them.

## 2. Find the plan

In this order, take the first that exists:

1. The most recent plan the user agreed to: a numbered list, a to-do list, or steps you proposed and the user said yes to.
2. If the plan changed later, the changed version. Steps the user dropped are dropped, not "not started".
3. If there was never a plan, the user's requests in the order they asked, one line each.

## 3. Mark each step from evidence

- ✅ **Done**: a tool result, a file written, or a command's output in this conversation shows it finished. Saying you would do it is not evidence.
- 🔄 **In progress**: started but not finished, or running in the background now.
- ⬜ **Not started.**
- ⛔ **Blocked**: waiting on something outside this conversation. Name it.

Mechanical steps (reading a file, a search) are not plan steps. Leave them out.

## 4. Answer

Fourteen lines at most. Plain words, one line per step.

```
🎯 Goal: <one or two short sentences>

📍 You are here: <the step in progress, or the next one, in one line>

✅ 1. <step>
🔄 2. <step>
⬜ 3. <step>

⏳ Waiting on you:
- <a question you asked that the user has not answered>
- <an approval you are waiting for>
```

- Leave out "Waiting on you" when nothing is.
- More than eight steps: collapse the finished ones into one line, `✅ 1-5 done`.
- If the conversation was compacted, add one last line: `Rebuilt from a summary, so small steps may be missing.`
- If there is no plan and only one request, give the goal and one line on its status instead of a list.

Then stop. Do not offer next steps unless one is waiting on the user, which "Waiting on you" already covers. Do not say whether it is safe to close the conversation: this skill cannot see uncommitted work or running processes, so that answer would be a guess.
