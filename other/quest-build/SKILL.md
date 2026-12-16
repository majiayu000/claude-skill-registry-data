---
name: quest-build
description: Take Argonia's quest records into the game - compile every form, check them as a set, seed the plugin with the one generic builder, round-trip it, read the built quests back and compare them with the designed forms to zero, run the quest and placement checks, recompile the generic scripts only when they changed, play the built quests on paper, post the owner's walk check and deploy when no stream is live. Use once a quest's lines have passed the intent check (dialogue-write section 6) and its designed record a paper playtest, and whenever a record that is already built changes.
---

# Building quests into the game

Before this: the written lines checked against their intents ([dialogue-write](../dialogue-write/SKILL.md) section 6). After this: quest-playtest on the built
plugin, then the owner's walk. The path is in [quest-system](../quest-system/SKILL.md); how a form becomes records is
[quest-form](../../../docs/design/quest-form.md) "How a form becomes records". No quest has a builder or a script of
its own: what goes wrong in a build is fixed in the record, or reported to the builder's lane. A change to the builder
(`tools/ArgoniaPlugin/QuestForm*.cs`), to a proving-ground station or the recorder's file grammar, or to a place's
people that a ruling sets, carries the tests that read them in the same commit: `pytest -q tools/tests -k "questform or
station or last_blocks or hostile"` runs them, and a test that guards the old behaviour is brought level with the new
in that commit, never left for the shared test to find. A change to which conditions the builder writes on a line, or
in what order (the core holds, a service's conditions), is proven on a built plugin before it lands:
`tooling/check_my_quests.sh` builds every quest over this tree's places and scenes, reads each back and compares it
with its design, and fails a line the read-back cannot read. Sections 1 to 5 run on the build VM, the machine the agents work on, where the game data and the staged
load order are; the seed and the deploy run under `tooling/job_guard.sh`.

## 1. The forms, as one game

1. `python3 -m tools.questform compile --all --world --out out/<lane>/questform` (`--all` is the story database's
   staged quests, `--world` the new world's, MN01 onwards, by their YAML views; a world quest that does not fit yet is reported and not written), then
   `python3 -m tools.questform check --set out/<lane>/questform`: each quest's own rules and the set's (each quest
   started one way, every stage another form refers to exists).
2. `python3 -m tools.questform.scenes check`: every place's scenes obey their rules, and each one's two speakers
   share an hour outdoors and awake at a stop whose own point is within 1024 of the scene's spot, the reach its start
   reads (a scene that never could is reported and left out of the game files; its cure is a speaker's day, asked of
   the place's agent by place-npcs).
3. `python3 -m tools.questform.directions check`: every sending stage has its `sends`, journal entry and written
   lines, and every teller topic its line (bookkeeping; the ways themselves were followed by the reviewer).
4. `make questform reach`: the gate's form check against `story/data/questform_owed.json` and every compiled quest
   walked to a completed ending. A quest that now fits leaves the owed list with `python3 -m tools.questform owed
   --write`.
5. Read each form's enemies (a creature, or a person the player fights) against quests-on-a-world §4, "Enemies a quest places" (`speaker_hostile` among them) before it is built. The read-back's `away`, `switch-cause` and
   `death-hostile` rules refuse the rest.

## 2. Seed the plugin

`tooling/job_guard.sh run seed -- bash tools/ArgoniaPlugin/plugin.sh seed`, then `tooling/job_guard.sh wait seed`.
The seed compiles every record that fits, builds every form into `plugin/Argonia` (Spriggit YAML, our source), and
makes every person of our places killable. `plugin/Argonia` and every other `plugin/<plugin>/` folder change only
through the seed or the builder that writes them; a header field changed by hand (`RecordData.yaml`: the author, the
description) is written as Spriggit writes it, plain unless the value needs quotes, and the plugin is built
(`plugin.sh build`, or `plugin.sh markers --check` for the map markers) before it lands. The proving ground's stations are not in it: they
are seeded alone into `ArgoniaProvingGround.esp` by `plugin.sh pg-test` and deployed only for a walk
([block-test](../../../docs/design/block-test.md)). The seed runs `python3 -m tools.questform proven` on every form:
a shape no walk has proven is reported, never refused.

- **The new world's quests are built apart**: `tooling/job_guard.sh run quests -- bash tools/ArgoniaPlugin/plugin.sh
  quests [ids]` compiles each record of `newworld/story/quests/`, lists every quest's refusal in one dry pass (fix
  them all, then run again), seeds `out/ArgoniaQuests.esp` over the new world's load order, reads it back, compares
  it with the forms to zero and runs the quest and placement checks and the proven set; a change to this step first runs `pytest tooling/tests/test_update_play_machine.py`, since the fast update (`QUESTS_FAST=1`) leaves after the read-back and a check added or moved belongs after that exit. A place's own ref (a cast
  person, door, key, or a thing the place already has, such as a Hist in a state) is written `<place>:<its formids key>` and not placed again. An item or a creature is given by its form key in the new world's load order, found
  in the base index (`tools/questform/baseindex.py`): a mod's weapon or creature is the copy `ArgoniaNewWorld.esm`
  carries (an asset-only mod's own plugin is never in the load order), a creature the ecology's base for that kind and
  level. A new person takes as its template a base the load order contains (a Skyrim.esm or ArgoniaNewWorld.esm NPC whose
  race, sex and kit fit), set at the form's fixed `level` and given the form's name; it takes no packages from its
  template; a template described in words is refused by the dry seed. Where the template's kit is wrong for the person,
  the placement gives its own `outfit` (an outfit the load order contains; a place's people wear `<place>:otft:stock:<person
  id>`, so a hired blade of Helstrom can wear what Helstrom's people wear) and `weapons`, set on the built NPC and read back. Where only the hands are wrong, `weapons` alone leaves the template's outfit and inventory as they are and adds the weapons given (and a bow's arrows, given as ammunition) beside them. A key is written `ID:Plugin` or `Plugin:ID`; the compiler reads both. The quest that opens the game gives its
  start ref as `opening`. A cast person stands where the built places plugin has them, indoors or out.
- **The places' scenes are built apart**: `bash tools/ArgoniaPlugin/plugin.sh scenes` seeds every place's town and
  arrival scenes into `out/ArgoniaScenes.esp` over the new world's load order (their speakers are
  `ArgoniaNWPlaces.esp`'s people, which loads after `Argonia.esp`), reads them back, compares them with their forms to
  zero and checks them; their form ids stay in `newworld/story/scenes/formids.json`. A scene is built only in the
  shapes Skyrim's own scenes use, which the read-back holds: one line a phase, no phase with start conditions (a false
  one skips its phase, so its line plays unheard or not at all), and a wait for the player only as the completion
  condition of a silent first phase. Every trigger box (an arrival, an entry, an overheard scene's) is the builder's
  one box (`QuestForm.Box`, reaching 600 each way and 450 up and down from its spot), which the read-back holds.
  A package that opens a talk (a force-greet) is current only while the player is within its reach, which the
  read-back holds for a held person: a force-greet left pending blocks every save and opens its talk from afar.
  Two lanes can be given the same new id. After a rebase, a seed that stops on "form ids: X is held by both" is cured
  by taking main's file as it stands (`git show origin/main:<file>`). The lane's new ids are given again past main's
  by the next seed, which is then committed.
- **The seed builds the whole tree**, so a lane seeds in its own worktree (main's quests and its own) and a lead
  seeds once more on the merged tree before deploy. Quests the lead has marked as being rewritten whole (`rewriting`
  in `plugin.sh`) are left out when refused; every other quest's refusal fails the seed.
- **A refusal** is one line, `questform <quest>: <rule>: <what>`, and fails the seed (the
  [quest-form](../../../docs/design/quest-form.md) "The rules" says what each rule means). Fix it in the record:
  a spot with no navmesh within 300 units is moved to a measured one (`bash tools/ArgoniaPlugin/plugin.sh inspect
  navnear:<x>:<y>:<z>`, `cellgrid:<cell>:<x>:<y>:<z>:<step>`), a `not-placed` thing at a new-world place gets its spot in the place studio's Quests layer (finalise writes it to
  the place's `quests.jsonl`, which the compiler reads as its `at`; an exterior spot on Aphon or Skeith Isle is
  written in the isle's worldspace at its numbers, by `tools/newworld/worldspaces.py`), a word that resolves to no record is corrected, then
  compile and seed again. `seed --refused-ok` only shows what else would build; nothing seeded that way ships.
- **The game files log** says where each person who speaks first stands and how far from the door, and lists each person who stands with no navmesh near and will not walk. Read both.

## 3. Read the game files back

1. `bash tools/ArgoniaPlugin/plugin.sh check`: the plugin serialised back with no difference from `plugin/Argonia`
   (the Spriggit round trip), and every override read back.
2. `bash tools/ArgoniaPlugin/plugin.sh questform-read out/<lane>/built`: every form-built quest turned back into its
   form from the plugin alone.
3. `python3 -m tools.questform diff out/<lane>/questform/<quest>.json out/<lane>/built/<quest>.json` for each quest,
   to zero differences. A difference means the game files or the design is wrong: fix the one that is.
4. `bash tools/ArgoniaPlugin/plugin.sh questcheck` and `bash tools/ArgoniaPlugin/plugin.sh placecheck`, and `plugin.sh quests`' start check (`queststarts`: every alias that is not
   Optional fills from the plugins the quest loads with, so the game can start the quest): 0 failures
   (every quest's stages, starts, endings, offers and doors; every person's alias filling alive or dead; every spell
   a quest teaches free of conditions tied to its own quest; every person on navmesh, its body clear of every piece's triangles
   however low and a body's width from every other person, every thing resting on its surface; a failing spot is
   moved as place-story's Quest things get first spots sets it). Questcheck also reads the shutdown (every quest of `shutdown.json` held off in the
   load order's winner) and, with `ArgoniaQuests.esp`, every vanilla line that could reach one of our people
   (`ArgoniaPlugin vanillatalk`). It judges whatever `Argonia.esp` the load order holds: after a change to
   `shutdown.json` or `plugin/Argonia`, run `plugin.sh seed` (or `build`) in your tree first, or the older game
   files' `Argonia.esp` reads as quests not held off.
5. `bash tools/ArgoniaPlugin/plugin.sh inspect silent`: every person the plugin places has a line.

## 4. The generic scripts

The scripts in `papyrus/` (`ARG_QuestStages`, `ARG_Effects`, `ARG_LineEffects`, `ARG_AliasEffects`) serve every
quest; a quest's results are rows in their properties, so a new or changed quest needs no recompile. The game queues
a stack for every event a script attached to a reference handles, whatever the handler then decides, so the script
every alias carries (`ARG_AliasEffects`) handles only events that come rarely (a death, a take, a read); an event the
game raises over and over (`OnMagicEffectApply`, which a cloak's pulse raises on everyone near the player about once a
second, or `OnHit`) lives in a script of its own put only on the aliases that listen for it (`ARG_AliasCastEffects`
for a cast; `ARG_AliasEntryEffects`, on a trigger box's alias, for the player coming in through it each time),
with a Busy state that drops a second event while one runs, and no handler waits or loops unbounded without such a
state (`tools/tests/test_papyrus_events.py`). After each update the new-game proof prints the Papyrus log's script
backlog in the update's summary. Recompile only
when a `.psc` changed (a new operation, a fix), and compile it in the same change that edits it: `make land` refuses a changed script that is not compiled. The compile step (`infra/gpu-box/records_jobs.sh papyrus`) starts the play machine when it is off; it is refused, sending nothing, while the owner streams or a walk is live (an open walk session, or the game running there): then the compile is owed, `make land` says so without failing, and the compile is run once the walk ends. First `python3 tooling/papyrus_compile.py check` on the build VM: it
compiles every script under `papyrus/` against the game's script sources in seconds and fails with the file, line
and error, so a mistake is found before the play machine is used (the gate runs it as `tooling/tests/test_papyrus_compile.py`
whenever `papyrus/` changes). A script that only declares our SKSE plugin's functions (`Function X() global native`,
in a script marked `Hidden` as SKSE's own are) is read there as an import, and its fixture is copied beside any
script a test compiles that calls it. Our SKSE plugin that steers a game menu for a quest (`skse/ArgoniaNaming`, the
opening's race menu) decides each act in its pure core (`core/*.h`, tested by `skse/check.sh`) and logs every act to
its SKSE log, so the walk reads what it did. A menu it closes is closed the game's way: a modal box over it (the
"Finish and name your character?" box) is closed by force first, the menu itself on the box's close event, and a
menu still open on the next UI frame is closed by force; the walk's log then shows the menu's hide. Every act a
key can take is taken by the key too, through the menu's own input to the game's box, never only by the click the
menu's movie handles (Done by R as by the button). The update of the play machine proves it: it starts a new game,
presses Done by its key and reads the plugin's log (the box closed, the menu hidden) and the game's state (no menu
open, the hour moving). Then `tooling/job_guard.sh run papyrus -- bash
infra/gpu-box/records_jobs.sh papyrus`, which compiles on the play machine with the Creation Kit's compiler and skips
an unchanged set; the compiler can exit 0 having written nothing, so the step fails unless every `.psc` has its own
non-empty `.pex`. A changed script reaches the game only in a new game: an instance already in a save runs its old
code and property values. A changed script drops out of the proven set the shapes of every station whose built records
attach it, and a builder change those whose built records it changed; `plugin.sh pg-test` rekeys the stations on the
new game files, and the stations it lists are walked again (below). A new operation gets its station in
`tools/questform/provingground/stations.py` (`stations write`, `stations check`, `plugin.sh pg-test`), and the quest that uses it is walked in the game.
A new result or condition word of the form's schema (`tools/questform/schema.json`) lands in the same change as its
paper-playtest handling: its entry in `RESULTS` or `CONDITIONS` of `tools/playtest/vocab.py`, saying what the
player sees (nothing, where the engine says nothing), and its sample arguments and effect in
`tools/tests/test_playtest.py` (`RESULT_ARGS` or `COND_ARGS`); `test_every_schema_word_is_handled` holds the three level.

### Proving a block

The quest's own walk in the game is the proof of its blocks. A proving-ground station
([block-test](../../../docs/design/block-test.md)) is made only to narrow down a fault a quest walk found and could not
explain.

1. **Before building a quest**, run `python3 -m tools.questform proven out/questform`. It reports each shape the quest
   uses that no walk has proven yet; it never refuses the quest. The quest's walk proves them.
2. **When a quest walk has passed**, run `python3 -m tools.questform proven --quest-walk <form.json> "<walk sheet>"`.
   After a station's walk, `python3 -m tools.questform proven --record <logs>` as before. Commit `proven.json`.
3. **For each FAIL**, read its first mismatch and every check of that step in the log, and fix the block at its
   source: the builder, a generic script or the form's rules. Never fix it in the station. Then run
   `plugin.sh pg-test`, and the seed if quests use the block. Never run a world rebuild for this. Post the one
   station to walk again on a new game.
4. Repeat until it passes. Then the quests built on that block are walked as usual (sections 7 and 8).

## 5. Play the built quest

[quest-playtest](../quest-playtest/SKILL.md) moment 2: a fresh player on the read-back forms (`--source built`), graded milestone by milestone.
Commit `plugin/Argonia`, the records and the runs together, by path.

## 6. Deploy

`tooling/job_guard.sh run deploy -- make deploy`, then `tooling/job_guard.sh wait deploy`. It sends the plugin, its
ini, its SEQ file (the start-game quests, which a new game starts only when a SEQ lists them) and the compiled scripts to the play machine, and refuses while a stream is live: wait for
the stream to end and deploy then. Stop the machines when done (`tooling/agent_stop.sh`).

The new world's scenes and quests go onto the play machine in two steps (`tooling/update_play_machine.sh` runs both):

1. `infra/gpu-box/places_deploy.sh --preflight` builds and checks the game files on the build VM and stores the green
   set, with its files' hashes, the main commit and the checks' results, under `~/.argonia/state/seals/<key>/`.
2. `infra/gpu-box/places_deploy.sh` copies the newest checked set onto the play machine as it is, whatever main has
   done since, checking only the hashes (`--seal=<key>` picks another set).

To put newer work on the play machine, run step 1 again first.

## 7. The agent's walk

The walker moves by console to beside each thing and walks only its last few steps and the act; whether a way exists on foot is measured by `python -m tools.places reach`, never judged by the walk (`place-walk`, "Reaching a thing").

A change to a quest made only of blocks already seen working in the game (a proven shape: its lines, stages,
objectives and stand-ins all of kinds walked before) is not walked: mark its card `python3 tooling/work_status.py
proven <card> --by "<the blocks>"` and it is done once on the play machine. A quest or change with a new shape is
walked: before the owner sees it, an agent walks it in the deployed game by hand, as
[agent-walks](../../../docs/design/agent-walks.md) "A quest's walk" sets out. The lane writes the walk plan from the
read-back form, one row per stage: the stage with its journal entry and objective text, the player's action, the
stand-in command that makes the game see that action (then the action itself done by hand), what must be seen on
screen, and what is read from the state. `setstage` is used only where no stand-in exists; that row says "untested:
setstage" and gives the trigger it skips. The walker moves by console to beside the thing a step needs, then does the last
few steps and the act itself by play: walking up, the prompt, the line, the take, the theft, the cage door, the
exchange in its order. Whether a way to it exists is settled in the studio with its route and collision tools before
the walk, and the directions a giver tells were checked on paper against the world's data (quest-write §4 step 8,
quest-review): the walk plan has no row that walks a way. The plan also lists the shapes no walk has proven yet (`python3 -m tools.questform proven`): this walk proves them. The lead orders the deploy and the walk; the lane never walks. A quest
waiting for its walk is a card of the session's one list (`python3 -m tools.ingame.walklist`, agent-walks "One
session checks everything"): the walker begins it with `walklist begin quest:<CODE>`, which marks the session's film,
so the quest's part is cut as its own film, filed as quest-<code>; the film reaches the progress dashboard's "Quest
walks" group and the Atlas page of the place the quest starts in when the session's film is cut. The cards of the
places on its route are on the same list and are judged as the walker passes them.

**What is walked.** A quest walk walks the quest's main line once, by hand. A route or ending other than the main line (a fight in place of a pickpocket, a failed ending) is walked only where it uses a block not yet seen working in the game; one made only of blocks already seen working counts as done by its blocks and is struck from the walk list before it is written. Before the walk plan is written, each other route's blocks are checked against what has been seen working (`python3 -m tools.questform proven` and the walked quests' records), and only a route with an unseen block gets rows.

Only owed quests are walked. A quest is walked from its own start: a new game, then the console lines of `python3 -m
tools.questform.startstate <quest>` (the earlier quests brought to the stage that starts it, and what the stages they
passed gave: the gold, items, spells, ranks and skills a player who took the first way of each choice holds, each
form id typed as the running game numbers it, from the load order the update saves; `startstate --check`, run by
the quest check, refuses a line the console would not take), and the walk runs from its first stage to its end and stops once the next quest is seen started (the
seam). Owed quests that follow one another may be walked back to back by one walker in one game; an earlier quest
is never walked to reach a later one. A walk again after a cure goes by console straight to the cured stage.

The walk is taken in first person (place-walk, "The camera"), and goes through the whole quest, start to end, as a place walk goes past its blocks (place-walk, "A block on the way"):

1. A fault that does not block is listed (`python3 -m tools.ingame.walkfilm fault "<what>"`) and the walk goes on.
2. A fault that blocks is listed (`fault "<what>" --blocking`), then passed by console (`setstage`, `startquest`,
   `additem`, `moveto`), each forcing written down with the state it set (`walkfilm forced "<line>" --why "<the
   block>" --state "<the state>"`), and the walk goes on from that state.
3. At the quest's last stage the walker records `walkfilm end`.
4. Each stage is judged in the session's record in its order (`walklist seen|reopen quest:<CODE> --stage N`); the
   quest's verdict goes to its card with its last stage, and a forced stage proves nothing it forced past. The
   faults are fixed and the stages not seen are walked again in a later session, each from its own start state by
   console, until every stage is seen with nothing forced. A crash or a stop mid-quest is resumed at the first stage
   not judged (`walklist resume`); no stage judged is walked again for it. The verdict on what was seen is the
   walker's, by eye.

The walk checks whether the quest was built as intended. Every fault of it, blocking or not, is written down and reopens the card it came from (the quest's own card, `quest:<code>`, or the earlier row or ask it belongs to), never a new one; so does a cure that fails in the game or leaves its card's intent unmet.

A fault the walk finds is a row of the in-game faults ledger, `python3 -m tools.ingame.faults add <place> ... --quest
<code>`. It is closed only when both are true:

Before a row is added, the card it belongs to is looked for first (the place's rows, `work_status.py list`): `faults add --earlier F0NN` reopens that row with the new still; `--earlier quest:<code>` (or `ask:<slug>`, `item:<issue>.<k>`) makes the row a check of that card, which it reopens, never a card of its own; `--earlier none` only with `--new stops-player|very-broken --why` (very clearly broken and of no earlier work) or `--later --why` (kept on the later list, outside the work), as place-walk sets out. A reopened row takes a still of the build that was walked, even from an older world file.

1. its cure is seen in the game, from a still of a build that contains the cure (`faults state ... seen`);
2. its class can no longer reach the next quest: the skill that owns the step where it could first have been
   prevented states the right way, and a check catches it before the game (a `check_my_quests.sh` row, a form rule)
   or the block is proven by a quest walk that passed using it. Record both with `python3 -m tools.ingame.faults teach
   <place> <id> --skill <the skill file> --check <the check>` (or `--block <the walk or station that proved it>`, or `--no-check "<why none can
   exist>"`).

`python3 -m tools.ingame.faults untaught` lists every seen quest fault not yet taught, and `faults churn` counts them.

What no check can see yet, the walker looks at by hand at each step that has it:

- that a cage's door hangs in its own doorway;
- that a giver's or core speaker's home is open to the player while he is there, with no trespass;
- that the act of each step is done by play, after the console move.

The rest is checked before the game: every quest thing and person is reached on foot from the place's way in, a
thing within the player's reach of a standing point and seen from there (`reach`); a hostile a stage switches on stands out of friendly reach (`hostiles at
switch-on`), the theft trigger's script and rows are read back (`matches its design`), and a step asks for the very
spell or item the player was given (`same-thing`, the form check of the set).

## 8. The owner's walk check

Add the check to the phase's walk file in [phases](../../../docs/phases/README.md) and hand its text to the lead, who
posts it on the owner's issue it comes from (`tooling/owner_inbox.py --post check --on N`). In plain English, assuming no context: whether a new game is needed, where to
go (the place by the name the game shows), whom to talk to and what to do, what passing looks like (the line, the
journal entry, the marker on the map and over the target, every quoted word copied from the read-back forms), and how to
reply. The walk is real quests only, the fewest that prove what was built: compute from the compiled forms which of
the generic scripts' operations, triggers and conditions each step makes run, choose the shortest walk that runs
every operation any quest uses at least once (a console `coc` to a cell or `setstage` to reach a far step), and end
the section with a two-column table, operation and the step that proves it, listing the operations no quest uses.
The rest rests on the read-back, the comparison and the paper runs.

## Finishing a change

A change to a quest, a quest form, a line, a proving-ground station or the quest builder is finished only when `tooling/job_guard.sh run <name> -- tooling/check_my_quests.sh`, run in your own worktree, shows every row ok: each quest read back and matching its design, and every check of the set green. The run gives
new form ids (`newworld/story/quests/formids.json`, `newworld/story/scenes/formids.json`, a place's `formids*.json`):
leave them in the worktree as the run wrote them, never discarded, and run `make land`, which commits them by path
when they are the only changes left (`land.sh` does the same), so the ids a change made land with it. It reads Argonia.esp made from your tree's `plugin/` (it makes it
when your tree has none or an older one): an Argonia.esp from before a change to `plugin/` would show quests it holds off
as still starting with the game. Past the seed every check runs and marks its row, a red one included, so one run
lists every red; read the whole table, never only its first red. A topic added to a person the quests also use (a
name topic, a place's talk) leaves their openings and their links to the answers untouched: give it no fragment on
an opening, or the speaks-first check goes red. The tests by kind of change are in docs/design/what-your-change-is-tested-on.md.

Every card your change fixes is named in its commit message, `Cures: <card>` (for example `Cures: fault:<place>:<fault id>, ask:<slug>`); the landing marks it fixed when it reaches main. A card you started that this change does not fix is named `Open: <card> - <why it stays open>`; A change that works on no card of the board says `Cards: none - <why>`. `make land` refuses a change that names nothing.
