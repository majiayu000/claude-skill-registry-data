---
name: build-web-app
description: Build a web application from scratch or add an end-to-end feature to an existing web app across its business rules, data and user interface.
argument-hint: "<application or feature> [--plan]"
---

## Context

App and deployment entries: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(package[.]json|pyproject[.]toml|go[.]mod|Cargo[.]toml|Gemfile|composer[.]json|Dockerfile|wrangler[.](toml|jsonc?)|[^/]+[.]csproj)$' | head -12); echo "${out:-(none)}"`

Data and contract entries: !`out=$(git ls-files 2>/dev/null | grep -Ei '(^|/)(schema|openapi|asyncapi|drizzle[.]config|prisma[.]config|routes)[.][^/]+$|[.]proto$|(^|/)(migrations|sdks?)/' | sed -E 's#(migrations|sdks?)/.*#\1/#' | sort -u | head -12); echo "${out:-(none)}"`

## Instructions

**The one rule: build each user capability through its real consumers, business rules, data and failure paths, and prove the outcome with an independent read.** A great result takes someone from an empty account or a clean browser to a real outcome, and names the decision that outcome depends on. Before reporting, open the closest example, [a build report](examples/new-app.md) for an implementation or [a read-only plan](examples/existing-feature.md) for a design, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope.** Take the target, the promised capabilities, and your authority to make changes from `$ARGUMENTS` and the request.
   - A design question or `--plan` is read only. Skip steps 7 and 8, and write steps 9 and 10 as a plan in the format the user asked for: the choices, then each proposed check with its fixture, action, and expected independent observation. Claim no results.
   - Interface work alone follows the product's design system (`build-ui` when installed).
   - For a longer job, give the user a time estimate per capability that includes its verification. Run `date` at each step, and report a step that takes more than twice its share.
   - Record a skipped step in the work plan as `skip: <reason>`.
2. **Read what exists** in the project the user asked about. An empty Context probe means unknown, not absent. For a feature, trace one comparable operation through its actual callers, storage, and read paths.
3. **Define each operation.** Name its actor, resource identity, rule, permitted transition, observable result, and a counterexample that would break the simplest model. Test the scope of the rule against two cases that can exist at the same time. For example, a flag on a calendar day cannot tell two assignments on that day apart. Keep the decisions in the work plan unless the project requires a document.
4. **Design the user's journey** with [experience](references/experience.md). Count the steps to the first real result and to repeating it.
5. **Place the operation.** Keep local computation local, call in-process logic directly, and share the business rule across the real entry points.
   - In an empty repository, start from the simplest stack that supports the required runtime, consumers, and data lifetime. A local tool uses the browser's own computation, files, and storage while they meet its lifetime and sharing requirements, without accounts or a server.
   - Justify any new runtime, service, package, or dependency against the nearest existing option. Verify the library behavior a decision rests on at the pinned version. Split a service only for an incompatible runtime, a separate trust domain, or an independent scaling need.
   - Put each call to something outside, background task, stored value, and loading state behind one shared type that cannot be used without deciding how it fails. In TypeScript, use what the repository has, or the package in <https://github.com/okisdev/foundation> by its latest release, with the part for the platform (web, Electron) and its lint on. Without a release, write that type in the app.
   - Check platform limits through the production entry point, because a development server can behave differently.
6. **Settle the decisions this operation reaches**, and only those. Read the linked reference when its condition applies.
   - **Repeated or growing work:** [performance](references/performance.md). Reuse a valid stored result instead of recomputing it, run the prerequisites of its first creation only when none exists, and check current authorization on every use. Count passes over the data and rows visited at the store, because one query or a small response can hide repeated work.
   - **Developer integration:** [developer experience](references/developer-experience.md). An issued credential, an internal sample, and a unique receipt from outside are three different states, and only the last proves the connection.
   - **Stored records:** [persistence](references/persistence.md). Decide whether a later edit changes completed work before choosing what to store. Leave a fact that was never recorded unknown instead of inventing a value.
   - **A process or version boundary:** [contracts](references/contracts.md). Reuse server functions for browser calls released with the server, and give clients that update on their own a stable documented protocol. Validate an untrusted payload before caching it, and never read a malformed one as an empty result.
   - **Protected or shared data:** [access](references/access.md). Enforce rights at the authoritative server operation, against current grants and not against what the session held at sign-in.
   - **Each view:** [data flow](references/data-flow.md). Filter and count before paging, and distinguish missing, partial, and stale results from confirmed empty ones. Give lists, details, and related history independent access paths, because new activity can belong to a parent that is no longer on the first page.
   - **More than one language or region:** [localization](references/localization.md). Resolve the locale once per request on the server and hydrate from that choice. Exchange stable codes and raw values, and turn them into words only for display.
   - **Writes, external effects, or long-running work:** [reliability](references/reliability.md). Persist the intent across reloads when a repeat could duplicate its effects. Secure a scarce resource atomically before an irreversible effect, and release it on confirmed failure. Reconcile an uncertain external outcome on the server, without depending on the client.
7. **Build one complete operation** before repeating its pattern: the real entry point, the authorized action, the state change, and the independent read. In a new app, choose the one that crosses the riskiest boundary, because a working import and a report on it test more than a menu of empty pages.
8. **Extend the proven path** to the remaining capabilities and affected consumers, then check the assembled tree against the original capability list.
9. **Prove it.** Walk the normal journey in the assembled app, reopen the result outside the writer's state, and exercise the counterexample at the layer that enforces the rule. Use an actual browser for rendered behavior (`verify-ui` when installed). Add the checks that match the risk:
   - New account or integration: start unseeded, follow only the shipped setup, and compare the first imported result with the source. A sample inserted by a setup button proves only the sample path.
   - Local processing: reopen the output in a separate reader with a difficult input value, try an input that no longer matches the remembered settings, and watch network traffic to confirm that private data stays on the device. Data promised as temporary stays in memory, and a reload forgets it.
   - Paged view: change an item outside the loaded window.
   - Navigation: inspect the intermediate frames when it is fast, delayed, failed, and reversed, and when access changes during a pending read.
   - Deferred detail: delay it, then fail it. The original item, scroll position, and required context stay, no other detail loads, and a retry recovers the same item.
   - Writes: replay a lost acknowledgment and race independent writers. Count durable records separately from external effects.
   - Growing path: compare cold entry, revisit, edits, and idle work at representative and increased scale, and keep a regression check on the work avoided.
    After a repair, repeat the checks and the journey it affects, then run the repository's own required checks.
10. **Report** each capability's outcome, the decision behind it, and the evidence for its normal and adverse paths. Separate observed results from planned checks, and name what a substitute left unproved. Keep the work local unless the user asked for further delivery.

### Rules

- Use isolated fixtures for destructive, concurrency, and failure tests. Keep credentials, private records, and external side effects out of demonstrations.
- Never turn a speculative consumer into a product requirement, or a proposed stack into authority to migrate an existing app.
- Never mark a capability complete on a successful write, a seeded screen, a typecheck, or a worker's acknowledgment alone.
