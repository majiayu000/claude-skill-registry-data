---
name: tg-mtproto-ops
description: "Use when running a Telegram user or client account session over MTProto (Telethon, TDLib, Pyrogram) or combining Bot API with an account session: 420 FLOOD_WAIT_X, FLOOD_PREMIUM_WAIT_X, SLOWMODE_WAIT_X, non-retryable 420 FROZEN_METHOD_INVALID and 400 PEER_FLOOD, 406 AUTH_KEY_DUPLICATED session locking, InputPeer caching vs contacts.resolveUsername daily cliff, batch RPCs (100 IDs, 10 album items, unpinAllMessages, Takeout), Telethon v1 InvokeWithoutUpdates and gather traps, one-sided positive jitter and batch breathing pauses, and ToS red lines."
license: MIT
---

# tg-mtproto-ops

Checked against the official docs on 2026-12-31: MTProto Layer 227 ([`errors.json`](https://core.telegram.org/api/errors.json), [errors](https://core.telegram.org/api/errors), [frozen accounts](https://core.telegram.org/api/auth#frozen-accounts), [parallel sessions](https://core.telegram.org/api/datacenter#parallel-sessions), [peers](https://core.telegram.org/api/peers), [files](https://core.telegram.org/api/files), [takeout](https://core.telegram.org/api/takeout)), Bot API 10.5, [API Terms](https://core.telegram.org/api/terms), [Bot Developer Terms](https://telegram.org/tos/bot-developers), TDLib [`NetQueryDelayer.cpp`](https://github.com/tdlib/td/blob/master/td/telegram/net/NetQueryDelayer.cpp), and Telethon 1.46 [`telethon/client/users.py`](https://github.com/LonamiWebs/Telethon/blob/v1/telethon/client/users.py). Dependency-free helpers in [scripts/mtproto_guard.py](scripts/mtproto_guard.py) and [scripts/check_telethon_safety.py](scripts/check_telethon_safety.py) are tested offline on simulated transports.

For HTTP Bot API (`429`, `parameters.retry_after`, `allow_paid_broadcast`, webhooks and polling), use [`tg-bot-ops`](../tg-bot-ops/SKILL.md). An account session over MTProto carries higher stakes: a bug in a loop can invalidate the session (`406 AUTH_KEY_DUPLICATED`), freeze the account into read-only mode (`420 FROZEN_METHOD_INVALID`), or permanently ban the phone number (`401 USER_DEACTIVATED_BAN`).

## Error taxonomy and mandatory client action

Not every `420` code is a temporary rate limit with a wait timer. Layer 227 places account freezes under `420` too.

| Error | Official meaning | Scope | Mandatory action |
|---|---|---|---|
| `420 FLOOD_WAIT_X` | Dynamic method rate limit exceeded; wait `X` seconds | Account + method category (or peer) | Wait `>= X` s (plus jitter). If `X` exceeds inline budget, write persistent cooldown and reschedule. Never hammer concurrently (`asyncio.gather`): repeated hits during an active wait escalate `X` up to `86400` s |
| `420 FLOOD_PREMIUM_WAIT_X` | Non-Premium upload/download speed throttle on `upload.getFile` / `save*FilePart` ([files](https://core.telegram.org/api/files)) | File transfer queue | Sleep `X` s and repeat automatically |
| `420 SLOWMODE_WAIT_X` | Chat slowmode active (`messages.send*`, `forwardMessages`) | **Single `peer` only** | Hold sends to that `peer` for `X` s; do **not** block other chats or write an account-wide cooldown |
| `420 FROZEN_METHOD_INVALID` / `400 FROZEN_PARTICIPANT_MISSING` | Account placed in read-only anti-spam freeze ([frozen accounts](https://core.telegram.org/api/auth#frozen-accounts)); no seconds suffix | Entire account | **Zero retries.** Halt writes immediately (TDLib parks queries in `held_queries_["FROZEN_METHOD_INVALID"]` without a timer) and read `freeze_since_date`, `freeze_until_date`, `freeze_appeal_url` from `help.getAppConfig` |
| `400 PEER_FLOOD` | Account spam-restricted on cold DMs or invites (`@SpamBot`) | Outbound cold DMs / invites | **Zero retries.** Halt outbound batch immediately and alert the operator to check `@SpamBot` |
| `406 AUTH_KEY_DUPLICATED` | Same auth key opened concurrent connections/sessions to a non-media (main) DC while `config.tmp_sessions <= 1` ([406](https://core.telegram.org/api/errors#406-not-acceptable)) | Session file / `StringSession` | **Session already invalidated by server.** Stop all workers; generate a fresh auth key and log in again |
| `401 SESSION_REVOKED` / `401 SESSION_EXPIRED` | User terminated sessions or session expired | Session | Stop worker permanently; interactive re-login required |
| `401 USER_DEACTIVATED_BAN` | Account deleted and banned by anti-spam | Account + phone | Stop all workers permanently |
| `5xx`, timeout, dropped socket | **Unknown** delivery state | Single call | Reconcile by reading target chat history before resending, or reuse the exact 64-bit `random_id` |

Telegram deliberately omits RPC rate-limit thresholds from `help.getConfig` and `help.getAppConfig`: TDLib maintainer `@levlam` notes that limits are dynamic and undocumented so clients cannot hardcode scraping budgets ([tdlib/td#682](https://github.com/tdlib/td/issues/682), 2019-09-05).

## Session exclusivity (`406 AUTH_KEY_DUPLICATED`)

Media DCs allow parallel transfers, but a **main DC** invalidates an auth key with `406 AUTH_KEY_DUPLICATED` when two processes or two hosts connect with the same `.session` or `StringSession` concurrently while `tmp_sessions` is absent or `<= 1` ([parallel sessions](https://core.telegram.org/api/datacenter#parallel-sessions)).

1. Wrap every script or daemon in an exclusive OS file lock (`fcntl.flock(LOCK_EX | LOCK_NB)`) plus a shared `cooldown.json` keyed by account profile (`SessionFileLease` in [scripts/mtproto_guard.py](scripts/mtproto_guard.py)).
2. Never copy one `.session` file or `StringSession` between a laptop and a server. Create a separate login (`account.getAuthorizations`) per machine.
3. Never call interactive `client.start()` in unattended workers: connect with `await client.connect()` and check `await client.get_me()` so a revoked session fails cleanly instead of hanging on `stdin` or re-requesting SMS codes (`400 PHONE_NUMBER_FLOOD`).
4. Always use your own `api_id` and `api_hash` ([API Terms § 2.1](https://core.telegram.org/api/terms)); leaked public credentials trigger `400 API_ID_PUBLISHED_FLOOD`.

## `InputPeer` cache vs `contacts.resolveUsername`

`contacts.resolveUsername` has **no batch endpoint**: it resolves 1 `@username` per call and enforces a strict daily quota of roughly **200 unique lookups per day** ([tdlib/td#682](https://github.com/tdlib/td/issues/682)), after which Telegram returns `420 FLOOD_WAIT_X` up to `86400` s (24 hours).

- Follow Telethon's [entity hierarchy](https://docs.telethon.dev/en/stable/concepts/entities.html) from cheapest to costliest: `InputPeer` (`0` RPCs) -> cached entity object -> integer ID present in SQLite `.session` -> `'@username'` string.
- Call `await client.get_input_entity(target)` instead of `await client.get_entity(target)` whenever you only need to address a peer: `get_entity()` always makes a network request for fresh profile fields, whereas `get_input_entity()` serves `(id, access_hash)` from local `.session` SQLite storage.
- `access_hash` is bound to the specific account that received it. Never reuse an `access_hash` captured by Account A (or a bot) inside Account B's session.
- Receive new messages reactively via updates (`updateNewMessage`) rather than polling `messages.getHistory` across dialogs in a tight timer loop.

## Batch MTProto methods and Takeout API

| Operation | Batch MTProto method | Anti-pattern to replace |
|---|---|---|
| Delete messages | `channels.deleteMessages(channel, id=Vector<int>)` / `messages.deleteMessages(id=Vector<int>)` — up to **100 IDs** per RPC | Looping 1 message ID per `delete_messages` call (100x RPC cost) |
| Fetch messages by ID | `channels.getMessages` / `messages.getMessages` — up to **100 IDs** per RPC (pause 10 s every 300 IDs; Telethon `_IDsIter` notes a 30 s flood wait every 300 messages) | Single-ID `get_messages` inside a `for` loop |
| Unpin all messages | `messages.unpinAllMessages(peer, top_msg_id=...)` — **1 RPC** per chat or forum topic (loop while `AffectedHistory.offset > 0`) | Looping `messages.updatePinnedMessage(unpin=True)` across dozens of pins |
| Send media album | `messages.sendMultiMedia` — **2 to 10 items** per RPC (`MAX_GROUPED_MESSAGES = 10` in TDLib) | Sending 10 separate `sendMedia` calls |
| Forward messages | `messages.forwardMessages` — up to `forwarded_count_max` (**100 IDs**) per RPC (disabled when slowmode is on: `400 SLOWMODE_MULTI_MSGS_DISABLED`) | Forwarding 1 message per call |
| Export user history | [Takeout API](https://core.telegram.org/api/takeout): `account.initTakeoutSession` (after `420 TAKEOUT_INIT_DELAY_X`) + `invokeWithTakeout` | Scraping full archive over normal `getHistory` limits |

Preserve the same 64-bit `random_id` when retrying an ambiguous `sendMessage`, `sendMedia`, or `sendMultiMedia` call so Telegram deduplicates delivery on the server.

## Three Telethon v1 transport traps

Inspection of `UserMethods._call` in Telethon 1.46 (`telethon/client/users.py`) reveals three behaviors that cause accidental `FloodWait` escalation from a short `3–5` s pause to `800+` s:

1. **`asyncio.gather` concurrency burst.** Every coroutine in `asyncio.gather(*tasks)` passes the `_flood_waited_requests` check before the first `420 FLOOD_WAIT_X` returns, hammering Telegram over an active ban and multiplying `X`. Serialize mutations per session.
2. **`receive_updates=False` (`_no_updates=True`) breaks `_flood_waited_requests` and `diff <= 3` is dropped.** On entry, Telethon checks `r.CONSTRUCTOR_ID` (the inner request), then wraps `request = InvokeWithoutUpdatesRequest(r)` when `_no_updates` is enabled, and on `FloodWaitError` stores `request.CONSTRUCTOR_ID` (`0xbf9459b7`, the wrapper!) while also popping entries with `diff <= 3`. If caller code catches `except Exception:` in a loop with `flood_sleep_threshold=0`, Telethon sends every subsequent iteration straight to Telegram during an active `FloodWait`.
3. **Per-call `flood_sleep_threshold` is ignored.** `UserMethods.__call__(self, request, ordered=False, flood_sleep_threshold=None)` forwards `self._call(self._sender, request, ordered=ordered)` without `flood_sleep_threshold`. Configure `client.flood_sleep_threshold` on the client instance and attach a transport guard around `client._call`.

## One-sided positive jitter and batch breathing pauses

```python
from pathlib import Path
import mtproto_guard as mg

with mg.SessionFileLease(Path("data/account.session"), profile="primary") as lease:
    guard = mg.MtprotoFloodGuard(lease=lease, inline_retry_max_seconds=10, jitter_max_ratio=0.35)
    guard.attach(client)
    try:
        await run_work(client)
    finally:
        guard.detach(client)
```

`MtprotoFloodGuard` enforces two rules at the lowest RPC layer (`client._call`), before exceptions reach caller loops:

- **Two-stage per-peer floor + positive-only jitter.** Mutations reserve a per-peer slot first (`5.5` s for message/chat/admin edits and pins, `1.5` s for sends/forwards/stories/votes, `1.0` s for deletes, `1.5` s global for `ResolveUsername` / `ImportContacts`, `0` s on reads) and a `0.35` s global write floor second, so a 5.5 s wait on Channel A leaves Channel B unblocked. Jitter is strictly additive (`base * (1 + uniform(0, 0.35))`, plus `+0.5..2.5` s on short retry backoff) so intervals never fire at a zero-variance robotic cadence and **never dip below the safe floor**.
- **Immediate circuit breaker + batch breathing pauses.** At most one short wait (`<= 10` s) is retried inline; any second `FloodWait`, long `FloodWait`, `FROZEN_METHOD_INVALID`, or `PEER_FLOOD` writes `cooldown.json` immediately and latches the session breaker so remaining loop calls fail locally with `0` network packets sent. For personal DM batches to known contacts (`mg.batch_pause_delays`), prepare peers sequentially (no `Semaphore` bursts), pace sends at `2.5..5.0` s, and insert a `20..35` s breathing pause every `10` sent messages.

**Honest anti-spam boundary:** positive jitter removes robotic timing signatures on legitimate personal and admin operations. It does **not** defeat sliding-window volume counters (`420 FLOOD_WAIT_X`) when average throughput exceeds a bucket, and it will **not** protect cold outreach to strangers, identical copy-paste texts with links, or recipient "Report spam" clicks (`400 PEER_FLOOD`, `420 FROZEN_METHOD_INVALID`).

## ToS red lines and offline AST preflight

- **User consent and client integrity ([API Terms § 1.4](https://core.telegram.org/api/terms)):** never act on behalf of a user without their explicit knowledge and consent, and never tamper with read, online, typing, or self-destruct mechanics ("ghost mode").
- **Zero scraping for datasets or AI ([Content Licensing](https://telegram.org/tos/content-licensing), [Bot Terms § 4.3](https://telegram.org/tos/bot-developers)):** scraping public or private chats/channels to build datasets or feed AI/ML models is prohibited.
- **Zero rate-limit circumvention ([Bot Terms § 5.2(f), § 10](https://telegram.org/tos/bot-developers)):** sharding broadcasts across proxy/user-supplied credentials to bypass limits is prohibited and risks permanent termination of both the app/bot and the owner's personal Telegram account and channels.

Before running a Telethon script on a live account, lint it offline (stdlib only):

```bash
python3 skills/tg-mtproto-ops/scripts/check_telethon_safety.py path/to/script.py
```

Exit code `1` flags `except Exception` blocks that swallow `FloodWaitError`, `asyncio.gather` bursts on a client, single-item `unpin_message` / `delete_messages` / `get_entity` loops, ignored per-call `flood_sleep_threshold=...` kwargs, and interactive `client.start()` calls.

## Sources

- https://core.telegram.org/api/errors
- https://core.telegram.org/api/errors.json
- https://core.telegram.org/api/auth#frozen-accounts
- https://core.telegram.org/api/datacenter#parallel-sessions
- https://core.telegram.org/api/peers
- https://core.telegram.org/api/files
- https://core.telegram.org/api/takeout
- https://core.telegram.org/api/terms
- https://telegram.org/tos/bot-developers
- https://telegram.org/tos/content-licensing
- https://docs.telethon.dev/en/stable/concepts/entities.html
