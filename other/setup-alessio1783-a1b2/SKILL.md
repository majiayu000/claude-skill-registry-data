---
name: setup
description: Choose how a1b2 works with you. Five short questions about commits, pauses, tools, reports and reviews.
disable-model-invocation: true
---

# Setup

Ask the five questions below, one at a time, in the person's language. The choices live on one line that starts with `a1b2:`, in the person's own instructions: the file `~/.claude/CLAUDE.md`. Use the file tools on it, not the shell. If the line is there, say which value is in use now.

The first option is the default and the recommended one. If the person says "keep the defaults", stop asking and save the defaults.

1. `tools`. Before work with several steps, should I ask which tools to use? Skills and agents cost usage, so some people want to choose each time.
   - `ask`: yes, every time.
   - `never`: no, you choose.
2. `pauses`. When do I stop so you can look at the work?
   - `each-step`: after every step. You review one small diff at a time.
   - `at-the-end`: only when everything is done.
3. `commits`. When do I commit?
   - `on-order`: only when you say so.
   - `each-step`: after every checked step. Merge and push still wait for you.
4. `reports`. How do I tell you what I did?
   - `short`: very short lines, technical details at the bottom.
   - `normal`: same order, with more explanation.
5. `reviews`. Who checks plans and finished work?
   - `full`: a reviewer, a devil's advocate and a judge. Three agents, the safest and the most expensive.
   - `single`: one independent reviewer.
   - `none`: nobody, I check my own work.

Then save the line in that file:

```
a1b2: tools=ask, pauses=each-step, commits=on-order, reports=short, reviews=full
```

The file is theirs, so read it before you touch it. If it has an `a1b2:` line, replace that line only. Otherwise add the line at the end, after an empty line. If there is no file, create it with this line. Change nothing else in it. If you are not allowed to write it, give them the line and say where to paste it.

Follow the new choices from now on in this conversation. New conversations load them on their own. Close with the five choices in one line each, and say where the line is and that running `/a1b2:setup` again changes it.
