---
name: design-experience
description: Design or rethink how people get through a product on any platform, or how developers get through an SDK or CLI, from onboarding and first use to coming back, interrupted work, missing access, creating something mid-task, loading, recovery and upgrades.
argument-hint: "<journey, flow, SDK, or CLI> [--review]"
---

## Context

Design system: !`out=$(find . -maxdepth 2 -name AGENTS.md -not -path './node_modules/*' -exec grep -hiE '^(- )?design system:' {} + 2>/dev/null | head -2); d=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | head -4 | tr '\n' ' '); echo "${out:-(no pointer)} ${d:-(no DESIGN.md)}"`

Journey entry points: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)(onboarding|welcome|routes?|router|navigation|deeplinks?|cli|init|quickstart|migrating|upgrading)[^/]*(/|\.[a-z]+$)' | head -12); echo "${out:-(none)}"`

## Instructions

**The one rule: the person's intent and their authorized work survive from entry, through every interruption, to a verified outcome.** Before writing, open the closest example: [examples/review.md](examples/review.md) for findings, [examples/product.md](examples/product.md) for an app, or [examples/developer.md](examples/developer.md) for an SDK or CLI. Check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope** from `$ARGUMENTS` and the request: the job someone came to do, who they are, and the platforms.
   - Design by default. `--review`, or a question about an existing flow, judges it without edits. Implement only when asked.
   - For a longer job, give a time estimate first, run `date` at each step, and report a step that takes more than twice its share.
2. **Trace the current route** from every entrance (launch, link, notification, search, invitation, docs snippet) to the result. Read where state is kept, what the server enforces, and what each action leaves behind when it stops halfway. Mark what you could not verify as an assumption.
3. **Name the first real result** in the person's words: an invoice sent or a message received, never "account created" or "tour finished". Count the actions and waits it takes to reach it the first time and to repeat it. Remove, default, or postpone every step the result does not need, and ask for a permission, a profile, or a teammate at the action that uses it.
4. **Decide what each of these five people gets**, wherever they change the route. Record a person or a step you skip as `skip: <reason>`.
   - **First use:** gets the result by doing the real task. Guidance can be skipped and found again, and it ends when the result exists, not when the tour does. Sample data is labeled and stays out of real totals, exports, and messages.
   - **Returning:** lands where their intent points, once current access is verified. An explicit link, notification, or invitation comes first, with unfinished work still reachable beside it. When its destination is missing or forbidden, say what can be disclosed and offer an authorized alternative instead of silently replacing it. With no explicit destination, restore the last workspace this account opened successfully, or offer a chooser or first setup.
   - **Frequent:** repeats the job with remembered choices, keyboard or batch paths, and no repeated confirmation of a routine action that can be undone. Name the repeated step you removed. A consequential action still needs its target chosen explicitly, even when recent choices are suggested.
   - **Interrupted:** finds the work, sees whether it was saved and where, and continues at the next unfinished action. Check the saved context again on return, because the record, the access, or the price may have changed.
   - **Restricted:** learns what is unavailable, why, and who can change it before investing effort. Keep their work while a request is pending, and bring them back to the action once it is granted. Hide the reason when it would reveal something they may not know exists. The server enforces every restriction the interface shows.
5. **Create what is missing without leaving the task.** Open with what the person already typed, ask only for what this task needs, and offer close matches before making a duplicate.
   - Success returns to the same place with the new item selected. Canceling returns to the untouched task. A failure keeps the input of both.
   - Someone without create access gets an existing choice or a way to request one.
   - Say whether the new item stays if the outer task is abandoned.
6. **Give each piece of state one owner and one lifetime**, using [references/state.md](references/state.md). Decide what survives back, reload, app termination, sign-out, an account switch, and another device.
   - Promise another device only what has reached the server. When two versions of someone's work conflict, show both and let them choose.
   - When the route involves a choice of language or region, or people who read different ones, follow its [Language and region](references/state.md#language-and-region) section.
7. **Design waiting and failure around what the person already has.**
   - **First load:** delay the placeholders and shape them like the content. Show empty only after a successful answer confirms there is nothing, and tell apart nothing yet, nothing matching the filters, setup unfinished, and access missing, because each has a different next action.
   - **Refresh:** keep the content, scroll, and layout. When it fails, label the content with its age, and keep it only while access is permitted.
   - **Switch within the same scope:** mark the requested choice pending until heading, actions, and data can change together, and drop late responses. On failure, restore the previous selection and address with a retry, or show the destination's own error at its own address, so that a reload agrees with the screen.
   - **Change of account, tenant, or access:** clear the old private data immediately.
   - **Action with an unknown outcome:** check the outcome, or retry with the same identity, before offering the action again.
   - Every error names what happened, what was kept, and the next action.
8. **Fit each platform.** Keep the outcome, the vocabulary, and the state rules the same everywhere, and name the differences that matter: back and the address bar on the web, termination in the background on phones, several windows on desktop. Cover imports, exports, member removal, and account closure where the route touches them, without adding features nobody requested.
9. **For an SDK or CLI, design to [references/developer.md](references/developer.md).** Prove success with one uniquely identifiable call from a clean consumer into the intended project, because a sample or another producer's traffic says nothing about this caller. Give the partial setups that earlier versions left behind their own recovery.
10. **Write it** in the shape of the closest example, with a recommendation for each choice the user must make. Include exact labels, messages, and commands where wording decides the next action. Leave out visual styling and any row that changes nothing. A review leads with the highest impact break and gives the smallest correction.
11. **Replay the draft on paper.** Stop it at the worst moment of the route, return later on another device or shell with something changed, and follow only what the design says. Fix every place that needs a guess. End with the few checks that would prove it in the running product, each with its starting state, interruption, and expected result, and say they have not been run.
12. **When implementation was asked for,** build the route end to end (`build-ui` when installed for the surfaces). Run those checks on the real product, forcing the interruption and the refusal. Leave the tree uncommitted.

### Rules

- Never trade away consent, a security check, or a legally required step to shorten a route. Move it to the point where it makes sense, and explain it there.
- Never store secrets, payment details, or another account's content in drafts, links, logs, or restored state.
- Never invent user research, conversion numbers, or platform behavior. Label a design argument without evidence as a judgment.
