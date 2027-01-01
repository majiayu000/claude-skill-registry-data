---
name: blast-radius
description: Prove a change safe for readers no test covers, such as stored data, another process or language, a library's behavior or timing.
disable-model-invocation: true
---

# Blast radius

Find what a change breaks somewhere else, before it ships: the breakage grep won't show you, not a list of callers.

## Proof levels

For each fact the change's safety depends on, go as high as is cheap and say which level it reached.

1. **Said.** You said so. Worthless on its own.
2. **Pointed.** A real `file:line`, or the library's own source.
3. **Reasoned.** You walked the failure step by step and showed it can't be reached.
4. **Ran.** A script or test calls the real code and fails loud if you're wrong, usually one small script that imports the library the app ships and calls the function in question.
5. **Reproduced.** In the running app.

## Steps

1. Read the diff, the PR and its commits, and work out what the change now does differently, including what the diff doesn't spell out.
2. Find the one fact it's safe because of, like "this call only drops already-dead cache entries". If it holds, most risky cases clear at once. Spend your time here, not on a list of maybes.
3. Look where grep stops. Read the source of the library you call at its pinned version, with any local patch. Work out when things run: microtasks, unmount and teardown, the UI framework's render timing. Follow what a symbol search misses: the JSON an API returns, a DB column, a wire format, another language reading the same bytes, a feature flag, code three hops downstream.
4. Keep the risks with a real chance and a real cost, and list the ones you checked and cleared separately. Cite a real `file:line`; a search that finds nothing is still an answer. Never make up a caller or an API.
   - A big or wide change → run the fan-out of `../interrogate/SKILL.md` and keep every risk a run proves, not one model's list.
5. Prove the one fact: write a script or test that runs the real code, run it, and paste what happened.

## Reply

Write it through `../unslop/SKILL.md`, cite real code, and strip anything private before it goes anywhere public. Write these headings in the reply's language.

- **What it does.** What changed, including the part that isn't obvious.
- **The one fact it's safe because of.** The level it reached and the proof, or "unproven".
- **Risks.** How each breaks, the `file:line`, how likely and how bad, and how to check. Paste the proof for the ones that matter.
- **Cleared.** What you checked and why it's fine.
- **Before you merge.** The cheapest test or repro that catches the real bug, including the script you wrote.
