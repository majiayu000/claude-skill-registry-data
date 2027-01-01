---
name: reframe
description: Teach the expert terms for what the user is building, from its field and nearby ones, and restate the idea in them.
disable-model-invocation: true
---

Teach the operator the expert words for what they are building. No padding.

1. Read their own files, code and description, not a summary.
   - The description could name more than one problem → list the two or three it could be, each with the one term that names it and the sign that tells it apart. Teach the words for the most likely one, and say why you picked it.
2. Give 8 to 12 terms, ranked by how much each would change what gets built. For each: the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.
3. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
4. Name what they didn't mention but should care about.
5. Open every link with `WebFetch`, or with the session's web-fetch agent when there is no `WebFetch`, its brief carrying `Switch: research`, and confirm it uses the term that way. Cut any citation you can't confirm.
6. Rewrite their description with the new words.
