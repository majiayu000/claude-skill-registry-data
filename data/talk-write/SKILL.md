---
name: talk-write
description: General dialogue for everyone in one drafted place of the new world - its talkers, one speaker brief each from the place's people source, the place record, its region and culture, the story database and the place's echo window, then their lines by dialogue-write. Use per place once place-people has given its people their identities.
---

# Talk for one place

**When.** A place's general lines are written as soon as its people (place-people) and their spots (place-npcs)
are committed, so that no place stands silent while it waits on the owner; the finalise chain's `talk` step
(`tools/places/finalise.py`) makes the briefs (loop step 3) and starts one headless `dialogue-writer` per person
still without a lines file (loop step 4), eight at once (a headless chain shares the machine; by hand, the loop's 20); a writer that fails leaves its person without
lines and the others have theirs; `python -m tools.places finalise <place> <save> --retalk` writes the rest. The
echoes and reader passes (steps 5 and 6) follow by hand over the written lines. Quest lines are the quest's
(quest-write, "Hand on", step 3).

`P` is a drafted place of the new world (`outpost-m6-m66`, Teel-Fen Weir). Its inputs are records alone: the
people source `newworld/sources/people/P.json` (place-people), the placement `newworld/places/P/people.jsonl`,
the exterior refs `newworld/places/P/spaces/exterior/refs.jsonl`, the quest spots `newworld/places/P/quests.jsonl`,
the quest records `newworld/story/quests/`, and the new world's database (`newworld/story/data`: place, place
notes, region, culture, gives, travel). `tools/argonia_world/talk_place.py` reads them; `talk_check` enforces the
rules it can.

**Who is covered.** Everyone the player can walk up to in the place: every living person of its people source, and
every quest person a quest places there. A quest person's lines come from the quest record (quest-write); a place
person who is also in a quest's cast says nothing in their own talk that the quest's lines contradict at any stage.

## The rules

1. **Directions are routes, told the Morrowind way** (dialogue-write, "Directions as Morrowind gives them"). They are checked on paper against the world's data, never walked in the game. `talk.directions` answers what a stranger would ask this
   person the way to: the place's head and those who serve (trade, beds, food), and the ways out. The brief gives each as a route from the place's way in (`approaches.json`): the fixed things passed
   in order, what the person is by or the room they stay in, the road or water a way out follows and where it leads
   (a far place no way leads to is left out). Its landmarks carry the names the place gives them: a building by the
   name its door shows, a station by the one who works it ("Okeeh's cooking fire"), a landmark of `approaches.json`
   by its name there. The writer tells each as dialogue-write sets out, with no "from here" (the speaker moves) and no list of everyone's bearing. The brief's route from the way in is the writer's map, never the words: the answer is heard anywhere in the place, inside a house too, so it sets each thing by the fixed things beside it and where each road leaves ("the market is south of the Weir-Warden's House, down by the jetty"; "the camp's path leaves from the fire"), never as the walk in ("you reach the town by the north road", "the path comes up from the south"). A person gives directions only where they know a way of their own (the ferry from the ferryman); the place's shared answer
   gives the rest, and anyone it names by name gets their own answer, told from their own spot (dialogue-write section 4, "A line makes sense said by this person, here, now").
2. **Address follows standing.** Topic replies are said to a stranger: neutral or cool by temperament. Greetings
   follow dialogue-write section 2, split at relationship rank 1 into `talk.greet-stranger` and `talk.greet-friend`
   (Skyrim's Hello way). At most two warm address terms in all of a person's lines, none to a stranger.
3. **Facts are the place's.** A person under an Owing, or who set or bought one, gets their own sentence from the table by dialogue-write ("A line about an Owing"), and the number and misdeed are added to their row in the place's people source so every line agrees. A line states only what the brief contains: the place record and notes, the person's
   own notes and ties, the named things near their spot, the gives, the quests. The writer adds no fact (dialogue-write, section 1); a line that needs one goes back to the record (place-people, the place record or the quest record), and the brief is rebuilt.
4. **Names** (`story/design/quests/35-cast.md` §54, `86-never-reuse-names.md`) are place-people's; talk_check enforces them: at most a third of a place Verb-the-Noun, an image (water, reed, root, stone...) once a place, no
   canon or never-reuse name for a nobody, nothing Nordic.
5. **One owner per fact; a topic only where there is something to say** (dialogue-write section 1). The place is one
   echo window, and `talk_place` assigns each told note of the place to its owner, spread over the people.
   `talk.place`, `talk.work` and `talk.directions` are written for a person only where they have something of their
   own to say. The rest of the place gives the **shared answer**: `newworld/story/talk/<place id>/_place.tsv`, one entry per
   topic (no greetings), plain and short, said by anyone of the place's town faction or its guards who has no entry of
   their own and no pool's.
   A city's many people share **pools** as Skyrim's townsfolk do: `_<faction>.tsv` (`_guard`, `_household.<id>`, a
   faction of the place's `formids.json`), one entry per topic said by that faction's people who have none of their
   own; a pool member has their own greetings and `talk.self` and needs no sheet. A city gives its own lines to the
   people a player deals with or hears of (traders, services, quest people, those who carry news, the heads), about a
   third, and pools the rest by quarter (household) and trade (the levy).
6. **Rumours are retold.** A quest anchored at the place that none of its people is cast in is carried
   as a rumour by at most two people, each from where they stand, in their own words (quest-write 1b). A rumour line is the quest's: the writer puts it in its own file beside the lines (`<person>.rumours.tsv`), and
   it goes into the quest record's `rumours` rows (quest-write 1b); the place's talk store carries none.
   A quest's ask-around topic (blocks.md "Ask around") is the quest's too: a newly drafted place within reach of a
   place a quest sends the player to gets the topic for the people the rule picks (`python3 -m
   tools.questform.askaround pick <record> <stage>`), written as that quest's lines.
7. **Magic as the people know it.** The brief carries the culture's row of `newworld/sources/magic/magic.json`
   (what its people cast, sell and teach, its hostiles' magic) and the place's `communion` row. People speak of it as folk practice: a tree is heard, a healer mends, the Naga spit sludge. Only foreigners say
   "school" or "Mysticism" (`story/lore/topics/magic-practice.md`). The minder alone tells the deed.
8. **The place's idea is the frame.** Every person's lines sit inside the record's `idea` and `conflict` notes
   (the brief quotes them). Each person's `news` notes are theirs alone, told under `talk.news` (menu "Local news")
   in their own voice, from what they saw or were told; news never starts a quest (that is a rumour, rule 6). A person
   speaks of their ties (friend, rival, debt) as their own notes say. A quarrel is told as dialogue-write, section 1, sets out; the two people of the record's `arrival` note carry
   it in their greetings, so the player hears it from either.
9. **No shared formula.** No opening or closing phrase is used by more than two people of a place (the friend
   greeting most of all), and no "ask X" closing recurs across the place (`personality gimmicks` flags both).
10. **Who runs the place, as each speaker sees it.** The brief's "Who runs the place" gives the record's influences
   (place-design, Who runs it), the speaker's own membership and rank, and their sheet's `runner` stance
   (place-people, Members of who runs it). Where the design's call shows it (place-design, Who runs it), people speak
   of their rulers as Skyrim's townsfolk speak of their jarl: under `talk.place` or `talk.self`, in their own stance and for their own reason (a member
   with pride or caution, a trader of what the tolls cost, a tree-minder of what the council asks of the trees, a
   young speaker with the joke the lore gives), every stance true to the body's lore; a speaker with no stance says
   nothing of them beyond plain fact. As many speak of them as the call gives, no two in the same way, and never one
   line dealt to all; where the call shows none, nobody is made to. The `_guard` pool says whom the watch answers to and
   speaks the place's own law (dialogue-write, guards); members answer a player of their own faction, a friend's
   or a rival's apart where a line is gated on it (dialogue-write, section 2). The place's `the_state` entries
   (place-design, The state here) say what the Xeech-Leel and the Toh-Reel-Ka are here; a person of the order
   speaks as their cover to a player outside it, and their lines for a player of the order are gated on the
   player's membership, rank and the main quest's stage, never before the main quest's own reveal.
11. **A heard name and the place's services are standing topics.** Once a line has said a person's name to the
   player (any place's talk, a scene, a quest's line), that person's topic, `talk.name:<person id>` with their name as
   its prompt, opens with the place's people: the build sets `ARG_Heard_<person>` as the line ends and gates the topic
   on it, so nothing is written for that but the answers. The answers are the place's shared one in `_place.tsv`, the
   person's own ("that is me", and where they are found) and an own answer for each teller with a tie to them (kin, a
   partner, a friend, a rival, the head of their house). Each says who the person is in a clause and where they are
   through the day, by the names the doors show, true at every hour of their routine. A hearing's outcome is never
   written by hand: once the scene's `outcome` row stands (or changes), `python3 -m tools.argonia_world.talk_names
   hearings --place P` writes it into the store. Every answer about a party is then told two ways, gated on the
   hearing's quest at stage 20 and its opposite; after the hearing it opens with the party's `told`, and in either
   party's own file with that party's `own`. The hall's guards (role guard, at work in the hearing's room) tell
   `decided` on a topic named for the thing (`talk.<place>-<scene id>`, its prompt the outcome's `topic`), and each
   party tells their `own` on it. A party's own line that speaks of the hearing as still to come (their work, their
   day) is written two ways by hand: gated `!stage:<the hearing's quest>:20`, and its answer for after the hearing on
   the gate itself (`talk_check` fails one left ungated). Write the
   person's answers before running it, so the tool splits them; the store check fails while the store and the
   outcomes disagree. A `told` line is said by everyone who answers about that party, so it names nobody but the
   parties and the elder (say "the herb stall", not its keeper, who is among the tellers). Echoes and gimmicks read
   each answer as it stood before the hearing and pass over the copy the tool writes for after it.
   `talk.services` ("Services") tells each service of the place: what it is, who gives it, the building, its hours and
   travel fares, from `people.jsonl` services and the giver's work hours. It is the place's shared answer, and each
   giver has their own (their service first, then where the others are). Services take the traders, beds, food,
   healing and travel out of the shared Directions answer, which keeps the ways out, the head and the landmarks.
   A city's services are many, so the shared answer gives each in a short clause (who, what, the building, the hours)
   and stays inside the length every answer keeps (below).
   A trader's own lines (self, work, services, and a quest person's "Who are you?") name only wares in her stock
   rows (`newworld/sources/stock/places/<place>.json`, traders) and only a pot, fire or stall the place really has;
   the wares are read from those rows, never from the place note or a tie's prose.
12. **An answer is at most eight responses.** The build makes each sentence a response, packing short ones together
   up to 120 characters; no answer of Skyrim's own carries more than eight, and a longer one is offered in the game
   and never said. A longer answer is split into a second topic, or its facts go to the person they belong to (fares
   to the operator's own lines); a fact a player needs is never dropped to fit a count. `talk_check` counts each
   answer as the build splits it and the build refuses one over eight.
13. **A walk asks only what the talk gives.** A walk row whose stand has the player ask someone a topic ("ask a
   guard 'Services'", "ask another townsperson 'Jeshun-Tal'") names a kind of speaker the talk deals that topic to:
   a guard has their own entry, the `_guard` pool's or the shared answer; a townsperson their own, their household's
   or the shared answer. `talk_check` fails a stand no speaker of that kind can answer. A walk row asking the walk to
   hear rewritten talk or scenes is a check of the place's talk card (`faults add --earlier talk:<place>`), never a
   card of its own.
   They are lines like any other: the prose linter, echoes, gimmicks and the reader pass read them, so the where-by-hour
   clauses are said a different way by each speaker and in each answer, never one frame for all.
   `python3 -m tools.argonia_world.talk_names briefs --place P --out DIR` writes the briefs: one per heard person, and
   the services brief. `talk_check --place P` fails a heard name with no shared answer, a shared or tie answer that makes a
   speaker name themself (their own house is "my house"), and a service giver with no Services answer of their own
   whom the shared one leaves out.

## The loop

1. **Talkers.** `python3 -m tools.argonia_world.talk_place talkers --place P`: every person with the facts they tell, and the quest people placed there. A place whose people the records make always hostile (its `place_danger` disposition is `hostile`) has no talkers and no talk: the tool says so, and `talk_check` fails any lines written there. People hostile by default but friendly once the player joins a faction keep their talk, written for the friendly state.
2. **Names.** `python3 -m tools.argonia_world.talk_check --place P`: 0 problems; a name fault goes back to
   place-people.
3. **Briefs.** `python3 -m tools.argonia_world.personality check --place P` reads 0 faults first: every person
   has a sheet (place-people gives it). `python3 -m tools.argonia_world.talk_place briefs --place P
   --out out/talk/P` (one per person; `brief --person ID` for one). Each brief contains who the person is, their
   sheet (situation, attitude, cares, register) and their voice card, the place, the facts they tell and those they leave to an owner, where they stand, the directions they can give, the story here and their
   part in it, the place's idea and quarrel from its record, the news they tell (`talk.news`), the topics they answer
   (both greetings and `talk.self`; the place, their work and directions where they have their own to say; the news where they have some; a rumour where they carry one, for the quest record), and **Already said near you**. The
   shared answer, `_place.tsv`, is written once by the lead writer of the place from the record, after the people.
4. **Lines.** `export ARGONIA_PRIVATE=/home/ubuntu/argonia-private` (the Morrowind corpus, for corpus-find). One
   `dialogue-writer` agent per person, started as dialogue-write section 3 says, all in parallel (they run inside the one Claude process, which held every running agent in 0.6 GB on 2026-12-07, so the only limit is the memory free then, `free -g`), each given its brief and an output path
   (TSV `<topic>\t<text>`); each runs its own find step (dialogue-write section 3) and lint with `--race` (the very
   basic faults only; the reader in step 6 judges the rest).
5. **Echoes.** Within the place no two people share a fact, a seven-word run or a greeting's opening, and no one
   says a seven-word run in two topics: `python3 -m tools.argonia_world.echoes place --place P` reads 0 clusters;
   reword the later person's line.
6. **Lengths, gimmicks and reader.** `python3 -m tools.argonia_world.personality gimmicks --place P` reads 0
   faults, and `lengths --place P` flags no kind. Then one
   `reader` pass over all the place's lines in the order a player meets them (style guide, bans, personification and noun-against-noun (B01, B24, B25) by id), asked: does everyone sound the same, in
   length, rhythm or way of answering? Does anyone read as a gimmick or a caricature? Does any line squash too much
   into too few words, so a stranger could not say who does what to whom and why? Then the variety read of
   text-review (step 4) over the whole place. Fix, and rerun steps 5 and 6.
6a. **The review off the game, person by person.** Talk is never judged by hearing it in a walk: each dialogue shape
   is proven in the game once, and every person's lines are reviewed here. `python3 -m tools.argonia_world.talk_check
   --place P` reads 0 problems (its names, each file's person, and no answer dealt to a person that speaks of them by
   name, the fault of a shared answer that names one of the people who say it; the lane check runs it on every talk
   change). Then `talk_check --place P --sheet DIR` writes the place's sheet: each person's people row (role, trade,
   household, home, work spot, shift, services) and the answer the game deals them for each topic, their own or the
   pool's or the place's (a pool answers for a person with none of their own; `_guard` before `_household`). Reader
   agents read it, a third of a city each, with the rule of dialogue-write section 4 ("A line makes sense said by
   this person, here, now"): is each line true said by this person at their work spot or home, to a stranger, of
   their trade, household and tribe as the people row and the place record give them? A pool or shared line that is
   not true of one person it reaches is answered by giving that person their own line for the topic, never by
   rewording the pool for them alone. Questcheck's vanilla-talk check (`ArgoniaPlugin vanillatalk`) reads what Skyrim's
   own lines reach the same people. The review changes only which general lines a person carries and their words:
   never topic order, a core exchange's holds, a quest's lines or a greeting that opens an exchange.
7. **Build.** The lines are kept at `newworld/story/talk/<place id>/<person id>.tsv` (`<topic>\t<text>`, several lines
   of one topic are its responses in order; the topics and their menu prompts are `newworld/story/talk/topics.json`).
   `bash tools/ArgoniaPlugin/plugin.sh scenes` (`tools/ArgoniaPlugin/Talk.cs`, `Talk.Place`) turns them into one INFO
   per person and topic (a response per row, shown one at a time; a greeting's rows are alternatives, one Random
   INFO each) in the running quest `ARG_PlaceTalk` of `ArgoniaScenes.esp`, the plugin laid after
   `ArgoniaNWPlaces.esp` (the speakers are its people), gated GetIsReference to the person's placed ref
   (`actor:<person id>` of the place's `formids.json`); the shared answers of `_place.tsv` are gated GetInFaction to the
   place's town faction (`fact:town`) OR its guard faction (`fact:guard`) and laid after every person's own entry of the topic, so a person's own answer
   is said first; a pool (`_<faction>.tsv`) is gated GetInFaction to its faction and laid between the two; greetings go in one Hello topic by `GetRelationshipRank` (below
   1 stranger, 1 or more friend). A person with no placed ref, or a topic outside `topics.json`, stops the build, and
   the written plugin is read back against the store to zero differences. `ARG_PlaceTalk` is Start Game Enabled, so the
   build writes the plugin's SEQ file (`out/SEQ/ArgoniaScenes.seq`; without it a new game never loads the quest's
   dialogue, though the quest reads as running) and `ArgoniaPlugin talkreach` refuses talk the engine would not offer:
   a start-enabled quest with dialogue missing from the SEQ, a greeting outside a Misc-category Hello topic, a player
   topic no answer links to that starts no top-level branch, a speaker of no master. `ArgoniaPlugin talk --selftest`
   and `talkreach --selftest` prove both on fixtures. The places deploy builds and sends the plugin and its SEQ
   (`infra/gpu-box/places_deploy.sh`).
8. **Progress.** Each stage of a place's talk is marked `start` as it begins and `done` as it finishes, for the
   time-left dashboard, committed with it: `python3 tooling/work_status.py done talk:<place id>:<stage> --evidence "<commit or job>"`, the stages
   `sheets` (lines kept, done by itself once the place's folder is committed), `rewrite`, `built` (the scenes build
   read back at zero) and `seen` (an agent saw the lines spoken in the deployed game).
