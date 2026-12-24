---
description: Add a multiplayer feature to Unreal C++ - replicated properties, server RPCs or a replicated component - with the server having the final say, every client request checked, and tests with several players.
argument-hint: "<what should work in multiplayer>"
---

# Add a replicated feature

Request: `$ARGUMENTS`

For persistent inventory or account progression, plan `/ecu:add-backend-service` for the durable record. Replicate only the view needed in the match. Keep transient match state here.

1. Find the project and its modules (`node "${ECU_ROOT}/scripts/ue-env.mjs"`). Read `${ECU_ROOT}/skills/unreal-standards/references/networking.md` in full.
2. **Agree the design** with the user, in a few lines, before any code:
   - the net mode: dedicated server, listen server, or both;
   - the state, and who owns it: Unreal replication, an online service or a backend. One owner per piece of state;
   - each request a client can send, and what the server checks before accepting it;
   - who needs to see each value: everyone, only the owner, or everyone but the owner.

   For anything bigger than one component, use `ecu:ue-planner` and wait for the user's OK.
3. **Tests first** (`ecu:ue-test-writer`). Put the rules (damage, cooldowns, limits, what a request may change) in plain C++ with no networking, and test them directly. Include the cheating cases: out-of-range values, requests made too often, requests for things the player doesn't own.
4. Write the networking layer, following `networking.md`:
   - replicated properties are push-based, changed only through setters that check authority and mark them dirty;
   - `GetLifetimeReplicatedProps` calls `Super` and uses conditions to send less;
   - server RPCs are named `Server…`, live on an Actor the client owns, and call the rules, which check everything;
   - `Reliable` only where the message must arrive;
   - nothing cosmetic on a dedicated server;
   - `NetCore` added to `Build.cs` if push model or `FFastArraySerializer` is used.
5. Build (`${ECU_ROOT}/skills/build/SKILL.md`). New replicated properties, RPCs and `UFUNCTION`s change headers, so this is a full build: from a terminal, or a handoff inside the editor.
6. **Check it in the editor** with the Unreal MCP (`${ECU_ROOT}/skills/unreal-mcp/SKILL.md`):
   - run the tests;
   - ask the user to play with 2 or more players as clients, then as a listen server, and to try it from a client that isn't the host;
   - read the log for `LogNet` warnings.

   Follow **Multiplayer evidence** in the networking guide. Use an authorized test harness when available. For interactive play, tell the user which roles to start and what to observe.
7. **Review** with `ecu:ue-cpp-reviewer`, and fix CRITICAL and HIGH findings. A server RPC that trusts a client value is CRITICAL.
8. Report: the replicated state and its owner, each RPC with what the server checks, the tests, and what the user should try in multiplayer.
