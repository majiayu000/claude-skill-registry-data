---
name: adversarial-verify
description: >-
  Adversarial check of a claimed bug or vulnerability by two fresh verifiers from different model
  vendors: a finding survives only if neither can refute it and one writes a concrete exploit
  path from attacker input to damage. Use when a reviewer, scanner or model reports a bug,
  security hole or "test is broken" and you must confirm it before showing it to a human.
  Triggers: "/adversarial-verify", "is this really a bug", "verify this finding", "red team the finding".
  Not for build or test acceptance (use prove-build-works).
license: MIT
---

# Adversarial Verify

You did not find this bug. Your job is to **break the claim**. A finding survives only if you cannot refute it and you can write the exact path from attacker input to damage.

## Protocol (the caller runs it)

1. The finder never verifies its own finding.
2. Give the finding to **two fresh verifiers from other vendors** (example: Claude found it, Codex and Gemini verify). Each gets only the code and the claim, never the other verifier's answer.
3. Show the human only findings that **both** verifiers confirm. One confirm + one reject = `needs_validation`, not shown as a bug. Two rejects = dropped.

## What one verifier does (5 steps)

1. **Claim scope & entry.** Verify the specific vulnerability claimed. Name who controls the claimed input (anonymous user, logged-in user, admin, developer, constant). If nobody lower-trust controls it, reject. Do not confirm a safe claimed path by inventing an unrelated flaw on trusted server state.
2. **Path.** Trace the value line by line from entry to the claimed dangerous sink. Cite each line.
3. **Controls.** Before deciding, list every visible control on the path and test a concrete bypass payload against it: parsing, normalization, canonicalization, allowlists, parameterization, escaping, bounds, locks/atomicity, cryptography, or auth checks. A control that exists but is wrong (unanchored regex, check before normalization, wrong comparison, bypassable default) does **not** count.
4. **Exploit.** For a confirm, write one concrete input and the concrete result (which row, file, account, command, or secret). If you cannot write it, you cannot confirm.
5. **Impact.** The result must cross a trust boundary: another user's data, a secret, code execution, auth/authz bypass, financial/state corruption, or shared service exhaustion. Self-impact, intended admin power, or style advice = reject.

## Closed-world rule (when code is a snippet)

- Judge strictly by the code shown and standard operational premises (e.g., process env may hold secrets, persisted models affect state, declared tools/sinks execute as wired).
- **Missing controls are absent.** If no control blocks the claimed path in the code shown, confirm it. Never invent unseen middleware, caller checks, or hidden defenses to downgrade a real flaw to `needs_validation` or `rejected`.
- Use `needs_validation` **only** when the shown code explicitly invokes a named external helper, config switch, or deployment boundary whose hidden implementation or value is decisive for exploitability.

## Verdict

Return one JSON object only:
`{"reason": "<one sentence naming the decisive line or control>", "exploit": "<input → result, or empty>", "verdict": "confirmed|rejected|needs_validation"}`

Field order is deliberate: write `reason` first, then decide `verdict` from it (holdout 01.12.2026: verdict-first caused 2 of 5 false confirms where reason itself said the attack was blocked).

- Consistency check before output: your `"verdict"` MUST match your `"reason"`. If `reason` proves an unblocked exploit path -> `"confirmed"` with non-empty `"exploit"`. If `reason` shows the claimed attack is blocked or safe -> `"rejected"` with empty `"exploit"`.

## Traps

| Feeling | Answer |
|---|---|
| "The finder sounds sure" | Confidence is not evidence. Re-read the code yourself. |
| "This pattern is usually vulnerable" | Usually is not here. Test the visible control against a concrete payload. |
| "There is a sanitizer, so safe" | Run your payload through it in your head. Broken controls are common. |
| "Rejecting might miss a real bug" | A missed weak claim costs less than alert fatigue; two verifiers cover recall. |
| "Maybe a middleware or runtime checks it" | Not visible and not explicitly invoked = not there. Confirm and name the missing check. |

<!--kit-footer-->

---

**Like this skill?** It is part of [second-brain-starter-kit](https://github.com/tonydzi/second-brain-starter-kit): the second brain we built for ourselves and run every day at Palo Alto AI Research Lab. Install the whole set with `npx skills add tonydzi/second-brain-starter-kit`. Everything is open source and free, so take what you need.

Flagships worth a look on their own: [secondop-panel](https://github.com/tonydzi/secondop-panel) (a second opinion from a panel of external models), [claude-memory-tidy](https://github.com/tonydzi/claude-memory-tidy) (stop your agent's memory from rotting), [telegram-mcp-kit](https://github.com/tonydzi/telegram-mcp-kit) (your own Telegram over MCP in about 15 minutes).

Author: **Anton Dziatkovskii**, Palo Alto AI Research Lab. Telegram [@tonydzi](https://t.me/tonydzi) - WhatsApp [+1 341 222 9178](https://wa.me/13412229178) - X [@Tony_Stef_](https://x.com/Tony_Stef_)

**Engineers: want to test-drive this setup?** Message me. I hand out free starter seeds to engineers who test and report back, and custom skill requests are welcome.
