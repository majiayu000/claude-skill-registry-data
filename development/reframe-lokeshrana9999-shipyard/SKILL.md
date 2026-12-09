---
name: reframe
description: Teaches the expert words for what you are building, borrows words from neighboring fields that solved the same problem, then rewrites your description with them. Takes your description, or reads it from your files. Run only when the user asks for reframe.
disable-model-invocation: true
---

# Reframe

Adapted from `/reframe` in Lauren Tan's pstack (https://github.com/cursor/plugins/tree/main/pstack, MIT, see `LICENSE` in this folder). The numbered steps below are the original's; shipyard added the settings, the no-web fallback, and the output line.

## Settings

Read `.claude/shipyard/reframe.md` if it exists. Its fields are in `references/overlay-example.md`; anything it leaves out keeps the default here.

## Steps

Teach the operator the expert words for what they are building. Start from their own files, code and description, not a summary.

If their description could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that would tell it apart from the others. Then teach the words for the most likely one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what they didn't mention but should care about.
4. Rewrite their description with the new words.

Open every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.

## Without web access

If the agent can't open links, keep the terms, drop every link, and say once at the top that no citation was checked. Never give a link you didn't open.

## Output

Answer in chat by default. With `output: file` in settings, also write the answer to the path it names (default `.claude/shipyard/reframe/<topic>.md`) and give the path. If that file exists, write `<topic>-2.md` (then `-3`, and so on) rather than overwrite an earlier reframe.
