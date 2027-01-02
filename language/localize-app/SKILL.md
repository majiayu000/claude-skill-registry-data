---
name: localize-app
description: Add multilingual support to an app, translate a product into another locale, or audit and refactor its internationalization (i18n) across interfaces, services and notifications.
argument-hint: "[app or surface] [languages] [--review]"
---

## Context

Localization entry points: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)(i18n|l10n|lang|locales?|translations?|messages|strings|resources)([./]|$)|\.(xcstrings|strings|stringsdict|lproj/[^/]+|po|arb)$' | head -18); echo "${out:-(none tracked)}"`

## Instructions

**The one rule: let language change what people read while preserving what they meant, who receives it and what the product does.** In a great result a new locale needs only resources and registration, and a review proves where that fails. Before writing, open the closest example for [catalogs](examples/typed-catalog.md), [switching](examples/language-switch.md), or [migration and review](examples/migration.md), and check the result against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope.** Take the product, languages, audiences, and surfaces from `$ARGUMENTS` and the request.
   - A review, a question, or `--review` is read only.
   - A copy task translates only the requested material.
   - Count the locales, catalogs, consumers, and critical journeys. For a long run, give the user an estimate per batch that includes verification. Run `date` at each step, and report a step that takes more than twice its estimate.
   - Keep skipped work visible as `skip: <reason>`.
2. **Trace one task** from entry through success, failure, and later delivery, and locate the source of every word it shows. Read [architecture](references/architecture.md) for a new implementation or a migration.
   - Include what a search for literals misses: component library defaults, accessible names, portals and shell menus, permission text, widgets, notifications, and messages sent to others.
   - In a CLI or SDK, translate the help for people. Commands, option names, exit status, and JSON keys stay as they are.
   - For a right to left language, set the direction on the root, the overlays, and the email itself. Leave media controls, logos, and code unmirrored, and isolate names and codes of mixed direction.
3. **Decide whose language applies** at every boundary, using [locale resolution](references/locale-resolution.md). Keep message language, regional formats, time zone, currency, and content language as separate values.
   - Run the same raw and shortened tags through every resolver in the browser, the server, and jobs, including tags that carry both script and region, because a resolver that knows only short tags falls back to the wrong language without an error.
   - A self-service message uses the choice in the flow that started it. An invitation uses the invitee's known preference or an explicit fallback. A digest uses the subscription's setting.
   - Change the sender's language, retry, and verify that each recipient's captured subject, body, and link still match that recipient's choice.
4. **Define the messages**, following [messages](references/messages.md). Give each whole message a stable meaning, typed inputs, and a domain owner.
   - Prove one count where the target grammar differs from the source.
   - Enumerate the allowed dynamic codes against each catalog, and test an unknown one.
   - Read [formatting](references/formatting.md) for values, dates, sorting, or search. Keep identifiers, user content, and protocol values intact.
5. **Keep words out of contracts.** For errors, shared enums, and notifications, follow [contracts](references/contracts.md): localize stable codes and validated parameters, keep old clients working, and give an unknown code a safe action.
6. **Protect the task during a switch**, whether the person or the system changes the language, using [language experience](references/language-experience.md).
   - Discard the success or failure of a superseded choice, in both completion orders. When the latest choice fails, keep the prior language and offer a retry.
   - Check the live view before any reload. Record the literal user values, the draft text and its parsing locale, the calendar day, and the currency. Check an open overlay, an accessible name, and the document language in the same frame.
   - Test denied storage separately from a failed load.
7. **Isolate what is delivered.** Read [delivery](references/delivery.md) for bundles, server rendering, caching, offline access, or public URLs.
   - Bypass the caches, pause one render, and run another in a different language in the same process.
   - Separately, compare the raw HTML with the first hydrated render when the browser's language differs from the server's choice. Both must use the server's choice.
   - Then test warm caches across languages and accounts. Private results stay separate even within one language.
8. **Interrupt offline work** when the product queues it.
   - Interrupt storage and reload before reconnecting. Check the draft in its input locale, the complete active language pack, and the actual direction of overlays.
   - Lose the acknowledgment after the server commits, then reconnect twice. Count committed orders separately from sent receipts, and inspect the delivered HTML for direction and isolated identifiers.
   - End a session on a shared device and inspect what the next person can see.
9. **Implement when asked.** Take one journey through the real UI, service, and any recipient, including its adverse path, before repeating the pattern. Then migrate by owner, with an inventory of the paths that remain, and preserve published clients and stored preferences.
10. **Verify the assembled result**, and check rendered surfaces separately from catalog completeness. Plant a fault only in an isolated test input, never in shared data.
    - Remove a shipped key, rename an argument, and drop a rich slot. The build or CI rejects each one and names the locale and key.
    - Register a locale with more plural forms and try 0, 1, 2, 5, 11, 21, and a fraction. Business components do not change.
    - Enter a name equal to an action, braces, and mixed scripts. Each survives display and a round trip.
    - Check that the built or installed artifact carries the localized resources, and run the repository's own checks.
11. **Report each journey once.** Pair each fault with its language source, its owner, the correction, and a test that names the input and the exact expected output. Distinguish reproduced failures, source risks, and checks still planned. Give the exact places to edit for the next locale. Never infer coverage of the whole product from matched strings or a passing build.
