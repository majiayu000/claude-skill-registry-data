---
name: place-law
description: A place's law and its watch - the sentence the place's law sets (a jail of a foreign law, the native Owing), the jail stage, the stolen goods chest, the guards' talk and voices, who the guards answer to and where the ruling body's officers work, and the members' doors of a hall. Use when a place's law, jail, Owing, guards' talk or a ruling body's hall is made, judged or changed; a guard's bed and day are place-npcs'.
---

# The law and the watch

Part of step 7 of the place path ([place-system](../place-system/SKILL.md)), after the people stand on their spots
(`place-npcs`). Stage: `jail`.

## Who runs it: officers, guards and members' doors

The design's call on who runs the place (`place-design`, Who runs it) sets which bodies have people here; this
section sets where they work and sleep.

- **The state and the order.** A person of the place's `the_state` entries works where their job or cover puts
  them: a warden at the toll or the fort's gate, a councillor at the seat, the order's handler at the cover's own
  work, never at a post that marks them.
- **Officers at their hall.** A body's members (place-people, Members of who runs it) work by day in the hall the
  design gives it, as a jarl's court sits in the longhouse, and sleep in its quarters where the hall has beds,
  else at home; its head is in the hall through its open hours.
- **Guards are the ruler's.** The place's guards belong to whoever rules it, by the design's call: the governing
  body's people, or the `guards` body where the records give a reason the watch is someone else's (hired guards
  at a camp) (`guard_body` in the people source); they share the one guard faction and the place's crime faction (The law, below), wear its issue
  (`place-stock`, the guards' issue) and say whom they answer to in the `_guard` pool (talk-write, rule 10). Where a
  hall has its own wardens (a council's house by night), they are of the place's guard faction and stand at the
  hall.
- **Members' doors and beds, small.** A body's own hall may give its members a perk, as Skyrim's guild halls do: a
  bed or a chest owned by the faction (its members may use them, anyone else is trespassing or stealing), an inner
  door locked with a key its members are given. Only the hall's inner rooms: the hall's front door, the city's
  streets, its shops, inns, temples and every ordinary door stay open to everyone, whatever the player's factions. A
  body the player cannot join owns its rooms and things for its own people, and gives the player no perk.

## The law

The sentence follows `place_law` (`docs/design/law.md`); the `jail` stage builds it (`draft jail <place_id>`) once the walks and doors stand.

- A guard's shown name is place-people's (step 5): "<Place> Guard" in a town or city, who they are at anything smaller.
- Guards hear only our arrest talk: in IsGuardFaction and, where the place has a sentence, our guard talk faction of
  its law (`GUARD_TALK` in `tools/places/people.py`), whose quest says our challenge, shouts, pay, the Owing or the
  cell, and resist in the place's law (`tools/places/arrest_talk.json`, written by dialogue-write); never Skyrim's
  GuardDialogueFaction (its lines name the Jarl and the hold) nor a GuardVoiceTypes voice (MaleGuard,
  MaleNordCommander, FemaleNord: Skyrim's guard chatter). The build's `jail` check fails a guard either way.
- Only pay, the Owing or the cell, persuade and bribe clear a bounty, each by its vanilla fragment. The never-mind
  answer clears nothing, as Skyrim's: its words let the player go and say the debt is still owed, never a pardon.
- No law: no sentence; guards speak no arrest lines.
- A foreign law jails, in the copied room holding the jail kit; the tools place the prisoner's bed, the jail marker,
  the release point and the two evidence chests. Look at the cell (`look at`).
- A native law has the Owing (labour served in place of a jail, `docs/design/law.md`): a work spot where the place's labour is done with a bedroll, a return spot at least
  384 units off on a street, the stolen goods chest, our Owing line and resist line for the
  place's guards, who must share one guard faction (`<place>.guard` in `people.jsonl`). Look at both spots.
- The stolen goods chest keeps what the law takes from a thief: the goods go back to their owners, and a player who
  dares may break in and take them back, as Skyrim keeps its stolen goods chest in each hold's jail room. Give it a
  spot before the `jail` stage runs: `place.json` `draft.owing_chest` `{space, pos, rz?}`, in the room of whoever
  keeps the law (the elder's house, the council hall, the guards' post), on its floor against a wall. The stage
  lays it there, locked and owned by the crime faction, and refuses without the spot.
- Only a chest nothing in play opens by hand (a merchant's stock) stands under the floor, out of sight, at Skyrim's
  depth (60 to 320 units); its row carries `unseen: true`, which the studio labels "hidden stock chest (not seen in
  game)" and the place map leaves out.

Enforced by the build's `jail` check and `draft check`.
