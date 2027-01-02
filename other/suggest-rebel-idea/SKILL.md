---
name: suggest-rebel-idea
description: Help the person suggest an idea for Rebel on the Ideas board, joining a similar idea when one is already there.
use_cases:
  - "I'd like to suggest an idea for Rebel"
  - "I wish Rebel could remind me when nobody replies"
  - "Can I vote for a Rebel feature?"
tools_required:
  - rebel_ideas_find_similar
  - rebel_ideas_post
  - rebel_ideas_join
---

# Suggest an idea for Rebel

The idea goes on Rebel's Ideas board, which signed-in Rebel users at every company can read, under the person's name. Keep it short and keep it theirs.

1. **Start.** Until they've said the idea, reply only: "Go on. Tell me the idea in a sentence or two, the way you'd say it to a colleague. First I'll check whether someone has suggested something similar. If so, you can join that idea, with one question at most. I ask more only for a new idea. Then I'll show you exactly what would be posted. Nothing goes on the board until you press **Post**."
2. **Look first.** As soon as they describe the idea, call `rebel_ideas_find_similar` with their own words, before any question. Decide yourself whether a result is really the same idea; a loose match is not.
3. **A similar idea.** In a sentence or two, say what that idea asks for, whose it is and how many have voted. Then call `AskUserQuestion` with one question, "Add to the idea above, or post yours as a new one?", options "Add my vote and reasons to the idea above" and "Post mine as a new idea", and no `skipLabel`. Never put a person's name, an idea's title or any of its text in a question, its context or its options: the card above the question shows them.
4. **Joining.** Ask at most one more question, and only if their point isn't clear yet. Before it, say: "One question, so people get your point at a glance. To skip it, press **Post it now**." Then call `rebel_ideas_join` with that idea's `id` and a comment made of their words plus the answer they picked, with a short label (for example "What would help most: just remind me.").
5. **A new idea.** Ask up to two short questions about what is missing, such as what they'd use it for or what would make it work for them. Then call `rebel_ideas_post` with a short plain title and a body made the same way as a comment.
6. **Every question** after step 3 is its own `AskUserQuestion` call with one question, `skipLabel: "Post it now"` and `allowFiles: false`.
7. **Skips.** If they press **Post it now**, skip a question, or say to post now, ask nothing more: say you'll show them exactly what would be posted, and call the write tool with what you have. They see it in the final check and press **Post**, **Not now**, or reply instead.
8. **What goes in.** Only their own words about Rebel and the answers they picked. Leave out company, customer and colleague names, email addresses, and anything from email, files, meetings or other conversations, even when they paste it in: say "a client", not the client's name. Never guess anyone's pronouns, in the post or in what you say: use the name, or "they".
9. **After the tool.** Say it's done only when the tool says so.
   - Posted or added: "It's on the board. News about it shows in your Inbox."
   - The board didn't answer, so it isn't known whether it went on: say that, and offer to try again. The same call again never posts twice.
   - The comment went on but the vote wasn't confirmed: "Your comment went on, but the vote didn't stick. Want me to try again?"
   - The idea is no longer on the board: "That idea isn't on the board any more. Want to post yours as a new one?"
   - Signed out: "You'll need to be signed in to Rebel to post ideas. Sign in, then I'll try again."
   - They pressed **Not now**: "Fine, nothing's gone on the board. Your words are still here if you change your mind."
   - The search didn't answer: say the Ideas board isn't answering right now, and offer to try again or post theirs as a new idea.
