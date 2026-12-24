---
name: gamedev-craft-coop
description: "Build or diagnose multiplayer authority, session continuity, reconnects, seat ownership, shared rewards and late joins in cooperative games."
---

# Restore a player to a consistent shared world

**New mode.** Establish the authority model, identity available across reconnects, seat reservation policy and which progress belongs to the player, party or session. Define what the remaining players can do while someone is gone. For couch co-op distinguish a disconnected device from leaving the party.

**Existing mode.** Trace a single interruption across the last acknowledged action, authority state, disconnect detection, rejoin decision and first accepted input. Use anonymous test identities and a private test session. Capture relevant state versions and item counts without collecting tokens.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Deterministic rules.** Step on a fixed clock. Take randomness only from a seeded generator and never read the wall clock, devices or renderer. Commands and a seed go in; state and events come out; saves are plain data. Run solo as a session with no guests so there is one code path. Fingerprint the build from a hash of its sources and refuse a mismatched peer.
- **Host authority.** Guests send inputs at a fixed rate, about 30 Hz, repeating the last few in each message. Number presses so none is lost or applied twice. When a guest goes quiet, repeat its held state, such as movement, aim and holds, for about a quarter of a second, but never repeat a press. Predict the local player and draw others about 80 to 330 ms behind. This trusts the host, which suits co-op. Competitive play needs a trusted server.
- **Fair evasion.** Hold a hit on a guest until the host has that guest's inputs from the moment they saw the attack, within a bound of about two thirds of a second, and judge it where the guest stood then.
- **Bandwidth.** Send diffs every few steps on the fast channel and a reliable full snapshot about twice a second that carries low-priority state. Thin the diffs for a player over budget. Measure per guest.
- **Return.** Prove identity with a per-session key, never a name. Reserve a dropped seat for a while, about 120 seconds, and stop a stale client, such as an old browser tab, without saving. On a goodbye the longest-present guest takes over at once; on silence, after a few seconds. Cap inbound messages by size and rate per type. In a browser, put a join code in the URL fragment so it is not sent with requests.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: ten minutes of inputs with loss and no press lost or doubled, an evasion in time on the guest's screen judged in time, and bandwidth under budget. Then run the checks in the last section and return the change with its evidence.

## Define the rejoin contract

- Bind a seat through the project's trusted identity flow. Treat names, controller ports and transport IDs as temporary. Decide how to resolve duplicate connections, expiry and a legitimately occupied seat without evicting an unrelated player.
- Keep a single owner of input for each seat. Invalidate the previous connection generation when ownership changes. Reject stale commands even when a delayed client resumes.
- Restore a consistent snapshot with a revision, then apply subsequent ordered changes or take a newer snapshot after a gap. Reconcile inventory, health, quest flags, actor position and local UI before enabling input. Respect the project's prediction and rollback model.
- Record reward entitlement separately from delivery. Repeated delivery of the same transaction must have one effect. Define eligibility for events during absence. Avoid rolling the whole party back to one client's save.
- If host loss cannot be recovered, offer an explicit safe outcome and explain which progress survives. Do not promise migration the system cannot provide.

## Exercise interruption boundaries

Test disconnection before and after a reward commit, during a transition, after seat expiry and with the old client still sending input. Compare authority and each client after settling. Check that teammates can continue where intended, only one actor responds and currency totals reconcile. Return a state table and distinguish simulated participants from a real network test.
