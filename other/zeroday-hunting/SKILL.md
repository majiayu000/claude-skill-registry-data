---
name: zeroday-hunting
description: "Find logic/auth/parser bugs scanners miss: model, differential, confirm"
---

# Zero-day hunting (web application logic, auth and parser bugs)

"Zero-day" here does **not** mean memory corruption in a random binary. On the
targets this platform is pointed at, it means a security-relevant behavior that
no scanner signature covers: a state machine that can be walked out of order, an
authorization check that trusts a client-supplied value, a parser disagreement
between two layers, a race window on a single-use operation. Those are found by
**modeling the application and testing its assumptions**, not by running more
wordlists.

Authorized engagements only. Prefer the least intrusive proof; stop at evidence.

## 1. Model before you probe

Write down, from real responses (not guesses):

- **Actors**: anonymous, user, seller, admin, support. What can each see and do?
- **Objects**: account, order, wallet, coupon, gift card, payout, KYC record.
  For each, which identifier reaches it (numeric id, UUID, slug, token)?
- **State machines**: registration → verification → login → checkout → payment →
  fulfillment → refund; coupon issue → redeem; payout request → approval.
  Note every transition, its guard, and whether the guard is server-side.
- **Trust boundaries**: price, quantity, currency, role, user id, redirect URL,
  callback URL, webhook signature, file type, filename, template name.

Anything the client sends that the server later uses without re-deriving it is a
candidate. Anything a guard checks in the UI but not in the API is a candidate.

## 2. Pick the class of bug that fits the model

| Model observation | Class to test |
|---|---|
| Same object reachable by two identifiers | IDOR / BOLA (swap the object id, keep your session) |
| Guard exists on one route but the action exists on another | Auth bypass via alternate route/method/version |
| Client sends price/amount/currency/quantity | Parameter trust / business-logic tampering |
| One-time token, coupon, credit, redemption | Replay and race (`race_burst`) |
| Two layers parse the same input (proxy + app, CDN + origin) | Parser differential (`http_variant_matrix`) |
| Redirect/callback URL accepted | Open redirect → token theft → account takeover |
| Upload with type/size checks | Content-type vs extension vs magic-byte disagreement |
| "Verify" step before a privileged action | Step skipping / out-of-order state transition |

## 3. Probe with evidence

- Use `http_variant_matrix` for routing/auth/parser differentials. A variant that
  returns a different status than the baseline is a strong lead; a different body
  on the same status is a weaker lead that needs one manual confirmation.
- Use `race_burst` only on a single-use operation, with the smallest value the
  engagement allows (one coupon, minimum amount). More than one distinct outcome
  is a candidate, not a finding — confirm with a second burst plus a before/after
  state read.
- If the target starts returning WAF pages or captchas, call `vpn_rotate` and
  retry the same request. On a 429 / rate limit, pause and reduce the request
  rate first — a fresh exit resets a per-IP counter, but hammering it burns the
  new exit too. Do not switch to public proxies or temp-mail services; that is
  out-of-scope noise.
- Keep every request reproducible: method, URL, headers (redact secrets in the
  report), body, and the exact response.

## 4. Triage rubric (all four must hold)

1. **Reproducible** from the recorded request/response, not from a hunch.
2. **Security-relevant**: crosses an authorization boundary, changes money/state,
   or exposes data the actor should not have.
3. **In scope**: the host and the action are inside the task's RoE.
4. **Not already known**: check `finding_list` / `list_findings` and the vendor's
   advisories; a known CVE is a finding only if the deployed version is affected.

A lead that fails (2) or (3) is written as a fact or a hint, never as a finding.

## 5. Evidence standard

A confirmed finding carries: the precondition (session/role), the exact request,
the exact response or state change, the impact in one sentence, and the minimal
reproduction. If the proof required a destructive action, say so explicitly and
record what was changed; prefer a reversible proof whenever one exists.

## 6. Anti-patterns

- Re-running the same probe with a new User-Agent and calling it a variant.
- Reporting a 200 on an endpoint that returns 200 to everyone.
- Treating a scanner's "potential" as confirmed.
- Racing a payment endpoint with a real balance and no cap.
- Rotating egress to "get around" an authorization failure — a missing session is
  not a WAF block.
