---
name: quiz
description: Quiz the user, Socratic style, on something that already exists (a pull request, code, a doc or URL, a concept) to check they understand it, one graded question at a time. Use for "/quiz", "quiz me on…", "me testa sobre…", "do I understand this PR?". Teaching from zero is `lesson`; stress-testing a plan is `grilling`.
argument-hint: "<PR number | path | URL | concept>"
---

A **quiz** checks that the user **understands what they are approving or using**: every decision, alternative and risk in the source. You test the user's understanding; the source itself is not under review.

## Steps

1. **Read the source** silently, by its kind:

   | Source | Read |
   |---|---|
   | PR (number, or none given: the current branch's PR, else the branch diff against the default branch) | `gh pr view`, `gh pr diff`, review comments, the code around each change and the docs it touches. Focus list in [`SOURCES.md`](SOURCES.md). |
   | File, folder or module | the code, its callers, its tests, the docs that describe it |
   | Doc, ADR, PRD, URL | the whole text and what it links as its basis |
   | Concept | 1–2 primary sources (official docs, the paper) |

   Done when you can point to the passage behind every question you plan to ask.

2. **Build 5–8 questions**, most important first, aimed at **decisions and trade-offs**, **failures**, **numbers and limits**, **consistency**, **impact**. Each one cites a file, line or passage, and at least one is about a failure or a trade-off. Say in one line how many there are, then ask the first.

3. **Ask one question per message**, short and concrete. On "I don't know", give a hint first (where to look, a smaller question); explain only if they are still stuck.

4. **Grade each answer** on four parts: **what**, **why**, **alternative**, **cost** (for a concept: when *not* to use it). In ~8 lines:
   1. ✅ complete · 🟡 partial · ❌ wrong or missing.
   2. What was right (one line) and which of the four parts was missing.
   3. A factual error: correct it, citing the source; check the source first when unsure.
   4. **Model answer**, 2–3 sentences, conclusion first.
   5. The next question, in the same message.

   If a question exposes a real problem in the source, name it plainly and say where it belongs (an issue, a PR comment). The quiz is read-only: files stay untouched.

5. **Close** with the score (✅/🟡/❌ per question), the 2–3 weak spots with where to read, and any problems found. For a PR, offer to post the summary as a PR comment and post it only on a yes. Done when the summary is in the chat.

Speak like a senior reviewing with a colleague: praise only what is specifically right.
