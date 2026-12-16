---
name: quest-write
description: Write or rework one Argonia quest as a record in the story database (truth, cast, things, placements, stages, objectives, lines, who must live) that compiles to the quest form inside the ceiling, routed to the design principles for its shape and line, then build its dialogue briefs. Use for each quest of a line from its story-line outline, for a minor quest from a premise, and to rework a quest after review or a paper playtest.
---

# Writing a quest

Before this: [quest-system](../quest-system/SKILL.md) (the ceiling, the order of work) and, for a quest of a line,
its outline from [story-line](../story-line/SKILL.md). After this: [quest-review](../quest-review/SKILL.md), then
[quest-playtest](../quest-playtest/SKILL.md) on the designed form, then the briefs for
[dialogue-write](../dialogue-write/SKILL.md).

A quest is one **record**: a quest of the new world is its YAML view (§6 step 1), every other quest rows in the
story database (`story/data`), each edited through its YAML view ([quest-record.md](quest-record.md)) and compiled to the quest form
([quest-form](../../../docs/design/quest-form.md)), which the generic builder turns into the game. Read the database
only through `python3 -m tools.argonia_world.db query "SELECT ..."` or `db show <table> <id>`. Worked records at the
ceiling, read from the database so they are current: `python3 -m tools.argonia_world.quest_record export
quest.main.mq03` (a main quest: two ways through by Speech, Lockpicking, Pickpocket and Alchemy) and `... export
quest.local.lq25` (a local predator quest: a fight by three skills, a twist and a choice between people).

One recipe serves every kind of quest: the form is the same for all, and what differs by kind (a theft, a hunt, a
dispute, an induction) is what the drama turns on, which the shape routing in section 2 supplies.

## 1. Start from the outline, or from the foundation

- **A quest of a line** starts from its outline in `story/design/quests/lines/<line>.md`: its people, places, things,
  ways through, stages, choice and endings are given. Build them; invent nothing the outline does not give. A gap goes
  back to the story's author (story-line §6, "Hand on").
- **A minor quest with a row** (most places already have quests as premises: `db query "SELECT id, code, premise
  FROM quest WHERE settlement = '<place id>'"`) starts from it: `python3 -m tools.argonia_world.quest_record export
  <quest id> -o <quest>.yaml`, read its entry in `story/design/quests/50-side-quests.md`, and build on its premise,
  cast and beats.
- **A communion deed** starts from its tree's row in `newworld/sources/magic/magic.json` (`communion`): the minder
  gives it, the deed and its things are given, its blocks are listed, and it ends with `learn_power` at the scar
  teaching the row's power (the spell record of the magic patch). A deed marked "found at its site" starts on the
  take or the kill there and its journal points to the tree. Write it as a minor quest at the tree's place when that
  place is drafted; a deed that needs a block not yet proven waits for its station (quest-build, Proving a block).
- **A new premise** with no row: export a small worked quest of the same group (`quest.local.lq25`) as the shape to
  fill, and give it a new id and code. The code is two capitals and two digits: take the prefix the place's quests
  already use (`db query "SELECT code FROM quest WHERE settlement = '<place id>' ORDER BY code"`; the longest run
  of one prefix) and the next number free in the whole `quest` table (`... WHERE code = '<code>'` returns nothing); a
  local quest's id is `quest.local.<code in lower case>`, its `line` `quest.line.local`. A code or id is never
  reused (look again just before the commit, since other lanes take codes too); the title and every name the
  quest adds are checked against
  `story/design/quests/86-never-reuse-names.md`. Where a place's design shows hooks of the bodies that run it, some of
  its minor quests start from them (place-story, Hooks of who runs it), given by their people, as a jarl's steward and
  court give Skyrim's hold errands.
- **Shapes**: the primary shape is what the player's central act is (a cure to find is CONTAMINATION, a quarrel to
  settle is DISPUTE); up to two more are secondary, from the sixteen in `story/design/quests/index/README.md`.
- **`foundation`** says in the present tense what the quest is built on (the outline, the old design, or the premise
  alone) and what it carries over.
- **Read the world it stands on**: the place's facts (`fact` by `place_id`, in `ord` order), its people
  (`place_person`, `npc`, `npc_faction`), their stance (`stance*`), the culture sheets they chain (`culture_*`), the
  other quests at the place and its neighbours (`quest` by `settlement`), the lore in `story/lore/` and
  [province-vibe](../../../story/design/province-vibe.md). A room the place lacks is added by place-rooms from one
  other source.
- **Cast**: a recurring person from `story/design/quests/36-cast-roster.md` under `35-cast.md`; a placed person is
  an `npc` row; a person in neither, nor placed in one of our places, is an `invented` persona to add.
- **Novelty**: scan the other quests of the line and at the place. The quest collides if it shares its primary shape with
  a quest of the same region packet, faction line, reversal or resolution; then differentiate it, merge it or drop it.
  Declare `touches` (shared people, places, numbers, things). No primary shape over about a fifth of a line, nor in
  consecutive larger quests (a departure goes in `budgetExceptions` with its reason).

## 2. Route to the principles

Read [shapes.yaml](shapes.yaml): always [principles/general.md](principles/general.md) and
[principles/actions.md](principles/actions.md), the group's file, each shape's file (primary first), and
[principles/choices.md](principles/choices.md) when the quest has a choice or more than one ending. The principle
files are the quest design research (`docs/research/writing/`) and the owner's bar distilled at the ceiling; each
principle ends with its source tag (the key to the tags is in general.md). Every principle binds this record; a minor quest
reads only the "Local quests" bullet under "Line types" in questlines.md.

| File | What it contains |
|---|---|
| `principles/general.md` | what a quest may use and how each dramatic job is done at the ceiling; the owner's bar as craft; truth, trail, world, choices and rewards |
| `principles/actions.md` | the player's skills, patterns of uses, the action plan, the profiles |
| `principles/questlines.md` | a whole line: how it hangs together, what carries between quests |
| `principles/investigation.md` | MURDER, MISSING, RECKONING, and a THEFT or FRAUD to solve |
| `principles/crime-and-deceit.md` | THEFT, FRAUD, SMUGGLING |
| `principles/social.md` | DISPUTE, NEGOTIATION, SUCCESSION, BONDAGE |
| `principles/threat-and-journey.md` | PREDATOR, CONTAMINATION, EXPEDITION |
| `principles/otherworldly.md` | HAUNTING, RITE, WONDER, Daedric and oddity quests |
| `principles/choices.md` | a choice or several endings: what each outcome gives and costs in play, the outcome table, what builds each kind |

Each shape lists the `shapeData` sections the record carries (`shapes.yaml`), each described under "Record additions"
in its file (a THEFT first sets `theftMode`, `commit` when the player steals and `solve` when they find the thief,
which picks its sections): what the drama turns on (a theft's prize, where it is kept and who carries the key, the ways in by
skill, what goes wrong, who pays afterwards).

## 3. Design at the ceiling

Every step uses only what [quest-system](../quest-system/SKILL.md) lists; a step that needs more is rewritten with
general.md's table of dramatic jobs, not scripted.

1. **Skills win the steps.** Each stage that asks something of the player lists the skills it uses (the list is
   general.md's principle 1); climbing and swimming are movement, not skills. A way
   through can go wrong as Skyrim's own systems make it go wrong: a check with a fixed threshold, a lock level, a
   theft or pickpocket the crime system sees, a fight that can be lost. A main quest has at least two ways through on
   different skills; a faction quest leans on its faction's skills (`profiles.yaml`). Hearing the task, handing over
   and reporting carry no check; every way forward a check guards has at least one other way on a different skill, a
   price or a fight (general.md principle 20 aims at three), and the refusal line says so. A failed check may stay
   closed until the player returns stronger.
1b. **How the quest begins.** One of three ways. *A giver*: the record's `start` is 0, stage 0 is `hidden`, and the
   giver's opening topic, open at stage 0 and gated on the giver alive, sets the first shown stage (the build makes
   the quest run from a new game, waiting at stage 0, and starts it with the game; nothing is listed by hand).
   *Another quest*: `startWhen` is that quest's stage. *Speaking first*: the giver's opening line is the quest's
   one speaks-first line (rule 8). The place's talkers (talk-write) point at a quest that can start through their rumours:
   the record's `rumours` rows, one each (`place`, `person` by people-source id, `text`), which the build gates on the
   quest's start window. A rumour never tells how the quest ends.
2. **A stage moves only by an allowed trigger**: a line the player picks, a named thing taken, a named thing used or
   read, a named person dying, another quest's stage, the player's arrival in an arrival zone (7a). To have the player
   find a place, put a named thing there to use, read or take, a person there to speak to, or an arrival zone. A person who must be elsewhere next is switched off while the
   player is in another cell and on where they are found, and their line says they went ahead.
3. **A hand-in is gated on the thing held**, however it was got. Taking a thing writes only a journal note; a thing
   held before its step opens moves the quest as the step begins (`set_stage` `if_held`).
4. **Several ways at once: one working stage.** Where the player may do a quest's parts in any order, the quest sits
   at one working stage; each part's result is a stored number, a thing held or a person dead, not a stage of its
   own; the lines that carry results to the person waiting for them set the stages, in a stated order where two
   results are true at once.
5. **Who must live.** List only the people the quest cannot go on without: their death fails it with its own journal
   entry, over the window of stages where it matters (from the first shown stage at the earliest); a main or faction
   quest also shows its kind's message, a minor quest does not. A person needed only until a stage (until the player
   has what carries the quest on) has the failing `failForward` on each stage below it and, from it on, a
   `failForward` on their death to a stage of its own, or none; the two never share a stage (`death both ways`). A
   window opens at a stage every way through passes, not at one pick of several. Every other line reads sensibly with any named person
   dead, gated on who is alive; where either of two people alive is enough, neither is a who-must-live row.
6. **Deaths.** A death moves the quest only for a person the player is asked to fight (`hostile`, at a fixed level,
   with a reward in proportion), a who-must-live person, or a killing marked the player's choice. A confrontation is a
   line whose result turns its speaker hostile, or a person placed hostile.
7. **Switching a person or thing on or off** is the result of a line, a take or a use only, for a reference in
   an interior other than the speaker's or the thing's, or across the line between interior and exterior, or, both
   outdoors, at least 18,000 units from it (a town's streets are one exterior: a person who "went ahead" waits in an
   interior). Nothing appears or vanishes in view, except behind a fade to black (`fadeToBlack`, or an
   `endingScene`'s `before`), where a person may go or come beside the player.
7a. **The other moments a stage can stage:**
   - `killNpc`: a person is killed (their who-must-live row closes at the stage before).
   - `showChoice`: a message box after the line has ended, one button per choice, each with its `when`.
   - `setPlayerName`: the character menu.
   - `placeEntered`: the player arriving at a place moves the quest; the arrival's trigger box gets its spot at the
     place, across the way he comes in and clear of where he stands as it opens, so he walks into it.
   - `spellCastNear` [school, person] on a topic's `when`: the line waits for a spell of that school cast at the
     person; only spells that land on them count, not a self-cast.
7b. **Scenes.** A place's arrival moment and its town scenes are the place's scene data
   (`newworld/story/scenes/<place>.yaml`), each built as its own small quest by `tools.questform.scenes`
   (`docs/design/town-character.md`); they are not quest records. A quest that needs a scene of its own writes it
   here, as `scene` lines. A hall's hearings are a quarrel between two named people of the place over a thing, a
   debt, a stall or a right, put to an elder who decides it (two or three speakers), each heard once in a game, in
   the file's order, only by a player in the hall (how the court plays them: blocks.md, the court). Each
   hearing's elder has a sitting in the hall in her day, at her own seat (a stop whose `ref` is her bench or mat),
   where the court brings her as the hearing starts. The first
   hearing names as `enter` the hall's door from outside (every door of the room that leads out must lie in its box,
   which `scenes check` holds); no hearing has a `start` or an hour of its own; each hearing's walk row says to come
   in by that door within its elder's sittings, and to come back two days later for the next.
   Its lines, like every
   overheard scene's, are written for a listener who knows only the place (a quest's overheard scene: that quest and
   its journal) and pass the listener test (dialogue-write, "An overheard exchange is written for its listener", and
   section 6): the first line says who brings what quarrel and why it matters, each reply answers the one before, and
   the elder's ruling gives its reason. The listener can see both sides,
   and some judgements are doubtful (a rule that goes against the one in the right, a winner helped by whom they
   know). Its `outcome` changes something a player can touch at its end: a valuable put into a locked, owned chest in
   the winner's house (a container that does not respawn: a merchant chest restocks, so nothing put there stays), a
   trader's stock or gold turned on or off for good (`{stock: <trader>, item, count, now: on|off}`, a levelled list in
   the trader's chest under a global the hearing sets; an `off` count is at most what the trader's stock row holds),
   and a grudge (`[loser, winner]`, a number a later quest reads) shown in the loser's own telling; it has a
   `topic` named for the thing, what was `decided` (the hall guard tells it), and each party's `won`, `told` (the
   town's telling, said by everyone in the place, so it calls no one but the two parties by name: "the elder who
   judged it", "her household's stall") and `own` (their own). Its items are the game's or ours: the scenes load after no other mod. A hostile place, where nobody can be spoken to, may
   still be heard: an overheard scene (`kind: overheard`, `while`, `within`: two of its people at a spot while the
   quest sends the player there, heard by a player who comes near unseen; blocks.md, an overheard scene). Nothing in
   such a place is a teller, a quest-giver or a rumour.
8. **Whoever the player expects to take the initiative leads.** One who sent for the player, one the player is
   brought before, a guard who stops them, one reacting to what the player carries or did: their line opens the
   exchange and the player's first prompt answers it. Go through the stages
   and write down who leads at each; every one of them gets a row, a speaks-first topic or a leading greeting, since
   a person with neither waits silently for the player; mark the first topic of each such exchange `leads: true`,
   and the form check refuses it while no speaks-first line or greeting of his is open at its stage (`leads`). One person may speak first (the quest's one force-greet),
   with a marker on them: a person the quest places stands a step from the door the player arrives through; a
   place's own person (`<place>:<formids key>`) greets from where his routine has him, across his space; a held
   person (a captive in a cage) speaks first where she stands, on the player coming near, since the cage's bars block
   her sight of him. The speaks-first topic is their opening line alone, not copied as a topic, and it always leads
   into what follows: its `replies` are the exchange's next topics (the choice it puts), so the conversation stays
   open; they move the stage, and the opening does not. Only a threat before a fight, with nothing to follow, is marked
   `passing: true`. Anyone else who leads does it by a greeting gated to that stage, which their first topic answers.
8a. **Core exchange first.** Mark `core: true` on each of a person's topics that make up an exchange the player must
   finish for the quest to make sense: a first meeting the quest stages, the naming, the offer, the choice, the report
   back (a question that only leads into the hand-in is part of it). At those stages give that person no other topic:
   their general topics (who they are, the place, the lore) open at the stages after, and at the quest's endings
   where they still make sense. Inside a core exchange, one step opens the next: a step that reaches a new stage
   opens the next by that stage; steps that share a stage are a chain, each the `replies` of the step before (the
   hand-in, then the question about it; the report, then the jar, then the choice), so the player is offered only the
   step after the line just said. A reply that follows a line which moves the stage carries the stage it lands on.
   A step the player may be unable to say (the jar, when he has no jar) is gated on what it needs; the build then
   offers the steps after it once it is said or when its gate fails, so neither the optional step nor the step after
   it is ever offered alone or out of turn. Write nothing to silence the rest of the person's talk: while a core
   exchange is open the build silences, for the person and the rest of the quest's cast, their place talk (Directions,
   This place, rumours), the game's services and training, place greetings and other quests' topics. A person with no
   open core exchange is unaffected.
9. **Every check is its own line with its fallback**: the line that passes, then the line said when the check fails,
   gated on everything but the check; a refusal says what would change it. The compiler adds the check's label to
   the prompt (`(Persuade)`, `(Alchemy)`, `(20 gold)`); a label written by hand must be that one, with no
   threshold.
10. **One stage, one step.** Every shown stage has an objective with one or more targets switched on at it, and the
    entry says, first person and past tense, what the player has just done, been told or seen, and a varied call to
    action for the one step owed ("I should", "she asked me to", "I need to"), with the place by a name the player can
    see. The entry gives that step only, an event that happened, and facts the world has already told (§3a.2).
    Objectives are imperatives with a full stop ("Speak to Wuleen-Sei in the barge's hold.").
11. **Placements are measured from the world.** Every person, thing, door and marker the quest uses is a
    `placements` row: an existing reference by its form key from the census, or a new one with its base and its
    anchor. A door is always the place's own, by its form key (`<place>:door:<key>`), never a new one: a door the
    place lacks is the place's to add (place-doors), and the set check refuses a quest's new door (`door-new`). At a place of the new world the anchor is `{place, rule, need, room?}`: `need` says in words where it
    stands and what it stands by, as a spot the place shows (a named room, a piece, a door, a person, "the far end"),
    and the record gives no position; `room` is the interior cell it stands in, by the exact name its door shows (the place's `room_names`, article and all: "The Boatmen's Lodge"), and a part of a cell behind a named inner door (the Runners' Room of the Xanmeer) is said in `need`, with `room` the cell that holds it; after adding or changing one at a drafted place, run the place's
    `draft quests <place_id>` stage, which drafts its spot from those words for the owner to move, and see the spot
    stands on open floor as place-story (Quest things get first spots) sets it. The writer decides
    what each placement is and what the play needs of it: a foe the place's record promises, at a fixed `level`; a
    body to be found; a thing of ours and the item it is made on; a thing picked from a plant; a container's lock, key
    and owner, and the line that gives its contents; a thing carried to be pickpocketed; an enemy switched on at the
    stage that needs it; a captive held in a cage whose key a named person carries, and how she leaves when freed; a
    person who waits for the player to come back. How each is put on the world, and the fields that say it, are
    quests-on-a-world §4 ("Edit the world lightly"); what each builds as is its block's row in blocks.md.
12. **True of the built world.** Every place, person and thing the record or a line mentions is a placement or stands
    there in the census; a place is called what its building reads as; a person's work is work they are seen doing.
    A cut or a move is a search (§7 step 4).
13. **Simple and active.** At most two real choices and three endings; about 8 stages for a middle-sized quest, 12
    for a large one. Action, danger and discovery drive it; law and procedure are background, never the climax.

## 3a. What the player is given, and when

A player with only what the game shows must always know what is going on, what they are expected to do next and
what options they have. The writer works this out stage by stage, before the stage's words are final, and writes it
into the stage's `information` (quest-record.md §1) and the quest's `terms`:

1. **For each shown stage, say what the player must have from here on**: `going` (who they work for, what has
   happened, why it matters), `next` (the one step owed, and where), `ways` (each way through by skill, and any
   choice with what it gives and costs).
2. **Give every point a channel on the path**, and list it in `carriers`. The channels are the journal entry with its
   objective (written by the steps below) and:
   - *a marker* on every person, door, container or thing the step needs, and on the place when it is far;
   - *a line on the path* (a speaks-first line, or a topic the step moves through) for every fact the plot needs:
     who sent them and why, what the thing is, what the person wants;
   - *names the game shows*: a door's destination ("Vosh-Leera's House"), a container's owner ("Dralin's
     Strongbox"), a person's name and a named thing ("Jar of Hist Sap") so the player can tell them on sight;
   - *a message box* for what happens off screen or in a vision, and *a note or book to read* where the fact is
     written in the world.
   An optional topic is never the only channel for something the next step needs.
2b. **Writing the journal entry and its objective**, in order:
   1. Every fact in the entry has another carrier at or before that stage (rule 10), so nothing is learnt first
      from the journal.
   2. Write the entry to [dialogue-write](../dialogue-write/SKILL.md) section 4 (Voice rules, B01, B24, B25); it applies to
      `claim` and plot prose too.
   3. End with the call to action of rule 10; "I'm to" at most once a record (lint B19).
   4. The objective (the toast and the quest list) follows rule 10.
3. **Plan when each fact lands.** A fact comes at the step that needs it, told once in the world; the journal
   records it there once. A reminder of a central fact is an optional topic the player can ask whenever they
   like. Where the plot leaves a question open on purpose (a mystery), the plan says the player knows the question,
   and the journal writes it down.
4. **Give the thing, the place and the obstacle; let the world show the ways.** A journal entry says what must be
   got or done, where, and what stands in the way (guarded, locked, watched, deep water) and lists no menu of ways
   ("fight them, shoot them from the bank, or sneak up"): the player chooses for their build, and lint B22 flags
   the menu. The ways are shown by what stands there (guards, a lock, a trapdoor) and by people's lines; a way the
   player could not guess (a back door, a key someone carries) is recorded once in the entry as a fact they learnt
   ("the key is on Jeeta-Sakka"); where the quest has another route (a back way in, a second entrance, a person who
   could be asked), the entry may say once that there is one, without the how ("Ah-Zish spoke of an old adit"). Every such
   mention has its carrier (a line, a thing seen, a note read) at or before the stage whose entry says it (step 2).
   The entry is specific enough that a new player can say what to get, where, and what is in the way. The marker points at the obvious main route (the person with the key, the
   front door); a sneakier or side way is only mentioned, for the player to find. Every quest has a way for a player
   with no stealth (a fight, Speech or gold, magic), stated. Every sneak way says what happens if the player is
   caught (who sees, what they do; how the quest still goes on) and whether its doors and hatches are locked (lock
   level, where the key is), and the placements build that: an owner under a place's law (the default for a person at a
   drafted place) is in its crime faction, so a seen theft is a bounty and nothing of ours makes a fight; owners the
   record says fight a thief they catch, and anyone it says can be fought without a crime, are a `band`
   (quests-on-a-world.md, "A band outside the place's law"; unproven in the game, so the promise is checked at the
   quest's first walk). A `goesWrong` that promises a fight on being caught is refused (`caught`) until its owner
   has the band.
5. **Give every new term a gloss and a topic.** Each Jel word, name, faction, rank or piece of lore met here is a
   `terms` row: told plainly on the path at first use (a few words beside it), and a topic the player can pick to
   hear more: what the Jel word means, the faction's history and name, the person's backstory. Those topics stay
   open to the end of the line wherever their speaker stands, except while that speaker's core exchange is open
   (rule 8a).
6. **Hand over between quests.** The last stage says where the next quest starts and why, with a marker on the
   person or place; a report back is written out as the lines that say what the handler makes of the find and where
   the player goes next. An ending also says what it has closed (a trader who will no longer deal, a door shut).
   Where the next quest, its place or the way there is not built yet, the last stage ends the line where it stands:
   the lead is told, and the handler sends word when there is a way, so no line, journal or fact sends the player by a
   travel, to a person or into a quest the game does not hold; the send is written with the next quest.
   The next quest's `startWhen` names this quest's completed endings (each of them, where there are several), never
   a failed one: a failed ending of a main or faction quest starts nothing, its journal says the quest is over, and
   the mortal watch's message tells the player the story can no longer be finished.
7. **Bring the line's centre within reach.** The line's aim and central things (in the main quest the Eye of Argonia
   and the Root) are told once where they matter; a topic with the line's handler restates the whole aim and stays
   open to the end (outside a core exchange, rule 8a), for the player who forgets. A late quest that turns on something told long before (a twist on
   the rulers' history) glosses it again where it is used.
8. **Make every step reachable from what the player does there.**
   - A stage moves on any line the player could pick to do the step (every way to talk a guard round), and a report
     line moves the stage itself; no stage waits on a reply the player may not choose.
   - A thing the player is to look at, not carry off, moves the stage by use or read; a thing to take is a thing,
     and a container is `kind: container`, so nobody walks off with the chest.
   - A person who stands in a room comes with the door to that room (its `placeName` the room's name), in every
     quest that sends the player there. A home is locked to strangers while its household is out or asleep: send
     the player into one only while someone of the household is there and awake, or give him its key.
   - An objective on a person with a day is open only for the hours they keep at its spot, or its marker is on the
     person's alias, so it follows them where their day takes them (Skyrim's way); one inside a home sent to while
     the household may be out comes with the home's key, as above.
   - Every thing and person a stage needs is found by play: a player following the journal, the marker and the lines
     reaches it on foot, sees it from where he comes and gets its prompt, not under grass, behind a wall or out of
     reach. A spell or item a step asks for is the one the player is given, by its key in the base index.
   - The journal gives the name of the person each objective marks, and before any choice says what each answer gives and
     costs.
9. **Out of sequence and too soon.** The opening sends the player to one place at a time. For every person the player can reach early and every step that can be done out of order, the record says
   which applies: allowed to skip ahead (the quest jumps forward cleanly, the journal coherent) or refused in the world
   (the person says why and sends the player to the right step).

## 4. Write the record in order

The sections are those of [quest-record.md](quest-record.md) §2.

1. **Action plan**: `python3 .claude/skills/quest-write/action_plan.py --profile <line key: a faction's key in profiles.yaml, `main`, or `local` for a minor quest> --shapes <SHAPE,...>
   --band <D0..D5> --line <dir of the line's records>` (the band is the place's danger, D0 a safe town to D5 the
   worst country, `story/design/quests/20-world-provisions.md`; for a first or minor quest `--line` is an empty
   folder); drop any proposed use the place cannot host (a creature it has no ground for), then choose or adapt
   the uses the quest is built round
   ([skill-uses.yaml](skill-uses.yaml), weighted by [profiles.yaml](profiles.yaml)) and the `centrepiece` tag.
2. **Premise** and **truth**: numbered physical events, written so the planned actions follow from them; then the
   plausibility pass, person by person (change the truth, not the person).
3. **Facts** the truth creates, each `from` a truth event, a place fact or a culture-sheet entry.
4. **Cast and knowledge** (registry ids; `persona` only for what the registry lacks).
5. **Things** and **placements** (§3.11).
6. **Conclusions and clues**: three clues per conclusion, in two forms at least.
7. **`shapeData`** for each shape.
8. **Stages**: journal, objectives with targets (an objective is done when the quest leaves its stage; its
   `completeWhen` at this quest's stage N, where N is a next stage, keeps it open through a step below N on the way,
   as "Get the jar" stays open while the jar paid for is still in the pack), `successors` and `failForward` with their gates, `onEnter`,
   `ending`, `actions` or `approaches`, `learns`, `directions`, `hidden` for the stage the quest waits at before its
   opening line. A stage that sends the player to another place carries `sends` (quest-form.md, "Directions"),
   listing the giver's topics in `lines`; how a way is told (the way on foot, the network's way, the rootworm, "ask
   there") is dialogue-write section 4 (Directions). Walk the
   journey first: `python3 -m tools.questform.directions facts FROM TO` gives the usual way and the way with most
   walking, each leg with what a walker meets in order; open the studio's look view where a leg needs seeing. The check of a way is this paper walk and the fresh reviewer's, never a walk of the directions in the game. A road
   or way out the way relies on that has no sign at its spot is a signpost owed (a world patch, listed for the
   world-build lane). A send by paid travel gives the fare as a result of the line; the ride comes up at the destination's stop, beside its operator, who sends the player back for the same fare, so the lines may say where the player comes up and that the way back is the same. Choose the way a sensible
   traveller would take, write it into `sends.routes` as your notes, and write the journal entry and the giver's
   intent from it; a travel way alone carries `why`. Where a minor place is sent to a major one, the major place's
   people get the ask-around topic (blocks.md "Ask around": tellers by `python3 -m tools.questform.askaround pick`);
   vary it across a quest line: some told at once, some only for Speech or a bribe (with a way round that is not
   Speech), some by the giver giving only a town to ask in. Every person the quest sends the player to at a place gets the ask for
   a person block (`python3 -m tools.questform.findperson add <record> <stage> <person>`). A place not drafted yet
   that makes a good landmark may be mentioned; promise it (`python3 -m tools.questform.routes promise PLACE CODE "<seen
   from>"`). Conditions and actions only in the terms the compiler accepts (quest-record.md, its opening paragraphs; a use or a
   read is a `thing_hook` row there); a term the compiler refuses is outside the ceiling.
9. **Endings**: two or more, each with its outcome table ([principles/choices.md](principles/choices.md)): what the
   player gains and loses in play, who pays and where the player sees it, and the record's `world` and `rewards`
   actions that build each row; fixed rewards.
10. **Journal text** is each stage's `journalText` in the record, its one home; it is worded by dialogue-write from
    the journal brief, under its voice rules, the owner's writing rules and its lint, and a rewrite is written back
    there. With it, each shown stage's `information` (§3a). `python3 -m tools.questform.directions check
    <record>` passes (its bookkeeping: `sends`, a journal entry and every teller's line written).
10b. **Terms**: the quest's `terms` (§3a step 5).
11. **Topics**, per person and stage window, in the order the player meets them:
    - prompts follow dialogue-write section 4;
    - a line about a village's sick Hist follows place-story "Quest states";
    - the `intent` says in plain words every fact the line gives (quest-record.md, the topics section);
    - lines follow dialogue-write section 4 (a line that moves a stage never refuses; a question has a reply topic
      per answer);
    - every person the quest places answers "Who are you?" in each window the player can reach them, true of where
      they stand then; from the first stage at which the player has spoken with a quest person, that person has a
      greeting of the quest's for every later window, the ending's among them, gated on the quest's stage (as
      Skyrim's quest Hellos are), so their place greeting for a stranger never answers a player they have dealt with:
      list each person's meeting stage (the first stage a line of theirs sets) and give them a greeting whose window
      covers every stage after it, the endings included; the quest gate (`python3 -m tools.questform gate`, the
      `acquainted` rows; `python3 -m tools.questform acquainted <forms>` for one quest) fails a met person with a
      stage after the meeting where no greeting of theirs is open;
    - one teller per fact per window (dialogue-write section 1); warm and cool wordings only after a regard change.

## 5. Check it against the lore and the vibe

Every lore source read goes in `recordSources.lore` (`"<path> §<section>"`); every claim's verdict in `review.findings`
as `id: L<n>`, `severity: lore`, with `answer` `sourced: <file §>`, `gap: <QA id>` or `changed: <what to>`.

1. **Lore.** Every person, role, place, institution, object, custom, belief and price against `story/lore/` (first
   `extrapolation/argonia-4e201-state.md`, `settlement-register.md`, `gap-register.md`) and province-vibe. Each is
   sourced, a gap (the least inventive reading of what is sourced, added as a `QA<n>` row under the gap register's
   "Quest assumptions", status `ASSUMED`; take the next free id and re-read before commit), or changed.
2. **Society.** Each role exists in this settlement and culture in 4E 201 (province-vibe §3 and §4); information,
   authority, trade and debt move as §5 says for the place.
3. **Motifs only where §9 puts them.** Couriers, letters, ledgers, tallies, clerks, officials, permits, papers, fines
   and prisons appear only where province-vibe §9 places them, and the `L<n>` entry says where; no stage is won by
   delivering, filing, counting or reading a record.

## 6. The writer's own loop

Run until all pass, before anyone else reads the quest:

1. A quest of the new world is its YAML view, `newworld/story/quests/<line>/<code>.yaml`, and nothing else: every
   reader (the compiler, `brief.py`, the paper game, the stage walk) takes it by its quest id through
   `quest_record.load`. `python3 -m tools.argonia_world.quest_record import <quest>.yaml --dry-run` checks it against
   the view's fields: an unknown field, a wrong type or a string the YAML parser split at a colon (quote it) is a
   fault of the record. The writers' words that have no rows (a placement's `need` and `room`, a base's `about`, a
   cast member's `name` and `persona`) and the terms the compiler reads from the view itself (`hooks`, `rumours`, a
   topic's `replies` and `grants`, an ending's `gives` and `costs`) are fields of the view (`VIEW_ONLY`).
2. `python3 -m tools.questform compile <quest id> --out out/<lane>/questform`: each refused term is printed with
   where it stands and a hint; re-author it rather than work round it. A topic's `grants` actions (`raiseSkill`,
   `setFlag`, `addCounter`, `takeGold` and the rest of the stage vocabulary) are what saying its line does besides
   moving a stage: a choice the player makes several times over (choosing skills one at a time) is lines with
   `grants`, gated on flags and a counter, not a stage per choice.
3. `python3 -m tools.questform check --set out/<lane>/questform/<quest id>.json` with the forms of the quests it
   chains to (a quest another starts is judged with its starter's form): each failed rule is one line that gives the rule ([quest-form](../../../docs/design/quest-form.md) "The
   rules" says what each means). A `base-key` line means a load-order key is in no plugin or is the wrong kind of
   record, or an item's name is not the one the game shows (`python3 -m tools.questform.baseindex <key>` says
   what the key is). Take the key and the name from the index, not from memory.
4. `python3 -m tools.playtest reach out/<lane>/questform/<quest id>.json` (with the forms of the quests it waits on):
   every stage and ending reached.
5. `python3 -m tools.argonia_world.adaptation_check | grep <quest id>` and `make questtext`: no line for this
   quest (the hidden stage 0 a quest waits at is expected).
6. A quest listed in `story/data/questform_owed.json` that now fits: `python3 -m tools.questform owed --write`.

## 7. Hand on

1. [quest-review](../quest-review/SKILL.md) by a `quest-reviewer` agent that has not seen your reasoning. Answer
   every finding in the record's `review` (fixed, or why it stands); set `recordStatus: reviewed`.
2. [quest-playtest](../quest-playtest/SKILL.md), moment 1, on the designed record, with `--know` the notes of the
   line's quest before: grade it against the stages' `information`, answer every miss in the record's channels, and
   play it again with a fresh player until a run passes on every way through.
3. The briefs: `python3 .claude/skills/quest-write/brief.py <quest id> <out dir>` writes one brief per person with
   topics in the record (every person the quest places has at least "Who are you?") and a journal brief. It writes nothing while the record is not whole
   (a missing reference, vocabulary term, `shapeData` section or ending, a step with no skill, a form that fails its
   rules). Then [dialogue-write](../dialogue-write/SKILL.md) per brief, by one `dialogue-writer` agent per person
   started by the lane as dialogue-write section 3 says.
   The lane puts the returned lines into the quest's lines file (quest-record.md "The lines file") and compiles
   again: the lines replace the gists. A writer's fact request comes back here: add the fact to the record and rebuild the briefs.
4. **A fact lives in one row; a cut is a search.** To change or cut a thing, `grep -rn` its id, name and words over
   `story/data/` and change every hit in the same commit.

## Finishing a change

As [quest-build](../quest-build/SKILL.md), "Finishing a change".
