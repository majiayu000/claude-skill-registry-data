---
name: security-audit
description: Reviews a UEFN island for cheats, client-side trust, exploit paths, save or score manipulation and information leaks between players, with server-authority fixes. Use when multiplayer rewards, inventories, leaderboards or private data can be influenced by a player.
---

# Island security review

## Result

A short list of abuse paths: what a player can tamper with, what the server currently trusts, the impact and the specific authority or validation change that closes it. It is a design and Verse review, not a penetration test of Epic's platform.

## When to use

- A reward, score, currency or inventory can be changed by a client event.
- A private lobby, code or player state must stay hidden from others.
- Players can trigger device logic directly, duplicate items or re-enter a round for profit.
- Before a publish where leaderboards or progression matter.

**When not to use:** fixing a normal logic bug (use `uefn-logs`), reviewing platform account security, or auditing an external web service.

## Workflow

1. List every value a player cares about: score, currency, items, progress, rank, access and hidden information.
2. For each value, name the authority that can change it. A client must request, not decide.
3. Trace every event that grants, subtracts or reveals the value. Check who can fire it and how often.
4. Look for repeated actions: re-triggering a reward device, leaving and rejoining, swapping teams, spawning items on top of each other.
5. Check timing: can a player send a request before initialization or after a round ends and still get a result?
6. Check hidden data: codes, upcoming spawns or other players' state must not be broadcast to every client.
7. Check failure paths: if a client disconnects or a message is lost, the server state must remain consistent.
8. Rank findings by impact: progression corruption, unfair advantage, information leak, nuisance.
9. Fix by moving authority, adding server validation and rate limits, or removing the trust from the client. Do not rely on obscurity.
10. Re-test with two clients and one deliberately hostile action sequence; record the server-side result.

## Errors (symptom, cause, remedy)

- **Client can grant itself items:** a device event was trusted without server validation. Move the grant behind an authority check.
- **Reward fires twice:** the event path has no idempotency or cooldown. Add a one-time guard keyed to the player and round.
- **Score changes after disconnect:** state was stored only on the client. Keep the authoritative value on the server.
- **Hidden info visible to all:** state was broadcast for convenience. Send only what each player needs.
- **Audit finds only theoretical issues:** no hostile action sequence was tested. Add a concrete two-client probe.

## See also

`verse`, `uefn-session-regression`, `tester`, `balance-check`, `security` rules in `uefn-agent-discipline`
