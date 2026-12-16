---
name: quest-system
description: The map of Argonia's quest skills. What a quest of ours is (the ceiling, the one quest form, who can die, markers, truth of the built world), the order of work from a story line to the owner's walk check with the skill for each step, who writes what, how review rounds converge and how the skills learn. Read it first, before writing, reviewing, playtesting or building any story line or quest.
---

# The quest system

Every quest skill is one step of one path. This page is the path; each step's skill has the recipe for that step
and points to the step before and after it. An agent entering at any step reads this page first.

## What a quest of ours is

**Data in one fixed form.** A quest is one JSON file in the quest form
([quest-form](../../../docs/design/quest-form.md)): its stages and journal entries, objectives with targets, the
people and things it places, its lines with their conditions and results, its triggers and who must live. It is
compiled from the quest's record in the story database, built into the plugin by one generic builder, read back from
the built plugin into the same form, and played on paper from that form. No quest has code of its own: a handful of
generic scripts, written once and proven once, carry out every result.

**The ceiling** is Morrowind's level of scripting: a journal number moved by talk and a few simple happenings, and
talk that depends on that number ([morrowind-level-scripting](../../../docs/research/writing/morrowind-level-scripting.md)).
It is a closed list, and the form has no field for anything outside it:

| Kind | A quest may use |
|---|---|
| What moves a stage | a line the player picks (a topic, or an answer to a question); taking a named thing; using or reading a named thing (a door, a container, a book, a body); a named person or creature dying; another quest reaching a stage; the player arriving at a place (`placeEntered`, an arrival zone) |
| What gates a line or a stage | a quest's stage; a stored number; faction and rank; a thing held, or gold; a skill; a person alive or dead; a person's regard for the player; the player's race or sex; who is speaking; whether they have spoken before |
| What a line or a stage does | the next stage, its journal entry and its objectives with markers; give or take things and gold; change a stored number, a faction or rank, a regard; switch a named person or thing on or off away from the player (quest-write rule 7); lock or unlock a door; give the player a container's contents; show a message box; start a quest; (a line only) turn its speaker hostile |
| A person speaking first | one person per quest, with a marker on them (quest-write rule 8) |
| Who leads, and core exchange first | whoever the player expects to take the initiative opens the exchange, and a person's core exchange (`core: true`) comes before their general talk (quest-write rules 8 and 8a) |
| The world per quest | people placed standing where they are needed, at fixed levels; things on a measured surface or in a container (with a lock, a key and an owner where the play needs them); doors locked or unlocked |

In a quest's record a line moves a stage, and its `grants` and the stage it moves to do everything else
([buildable.md](../story-line/buildable.md) §2). Nothing else exists: no stage moved by walking into an area other than an arrival zone, the clock, waiting or being seen; no scene; nobody who
walks, follows, leads or works to a timetable for a quest; nothing appearing, vanishing or moving where the player can
see it; no music or weather; nothing built or moved in the world; no script of a quest's own. A step that seems to
need one is rewritten: [principles/general.md](../quest-write/principles/general.md) "What a quest may use" gives
the way each such dramatic job is done inside the ceiling.

**Every block is proven in the engine by a walk.** The quest walk in the game is the proof: a shape counts as proven
when a quest walk has passed using it (`python3 -m tools.questform proven --quest-walk`). A proving-ground station
([block-test](../../../docs/design/block-test.md)) is made only to narrow down a fault a quest walk found and could not
explain; a station that has passed proves its shapes too. Nothing refuses a quest for a shape no station has walked:
`python3 -m tools.questform proven` reports them.

**The added blocks, all built and open to any quest** once each is proven by a walk
([blocks](../../../docs/design/blocks.md), "Blocks approved, all built"):

- a choice on a message box's buttons, each button setting a stage;
- a named ally called to the player's side by one power and sent away by another;
- a stage that kills one named person;
- an objective with no marker until the player reaches its place, the journal then saying they guessed right;
- a sick Hist's bark darkened by our recolour tool;
- the player's name set from a conversation;
- a fight that ends in a yield;
- a visitor who wakes the player from rest;
- the player's first theft starting a quest;
- a fade to black after which a person is gone;
- a spell cast in front of a person as a test;
- a potion the player made, handed in;
- a defence with an hour to prepare;
- a hearing after a fade;
- a place that changes after a line ends;
- an ending with no speakers, and an ending scene with speakers.

**One added block for one use only**, the main quest's three ending visions and nothing else: one staged ending
scene (a fade to black, the ending's music and the trees shown changing, then messages).

**Anyone can die.** No person of our places, placed by us or carried from a source mod, is made unkillable (what the place build takes from a source base and drops: `place-npcs`, The base). A quest lists the people it
cannot go on without; if one dies the quest fails with a journal entry. Quest-write rule 5 gives the windows, the
message of a main or faction quest and the person needed only until a stage.

**Every objective has a marker**, save a riddle side quest's place before it is found (the block above: an objective with no marker until the player reaches its place).
Directions in words are given as well, and every stage that sends the player to another place carries `sends`
(quest-form.md, "Directions"; quest-write §4 step 8), which the reviewer follows on the world's data (quest-review).

**Everything said is true of the built world, by how it is made.** A quest never describes a world; it is written
onto one. Each step takes its facts from what exists at that step and passes on only what the next can use:

- *A story* refers to places by what the world's data says they are. Anything physical it needs that the data does not
  list (a locked house, a shrine, a wreck, a pen of beasts) is not written into the story as fact: it is listed as a
  **need of that place**, in words a place can be built to (story-line, "What each quest needs of its places").
- *A place's record* takes those needs as promises, and the place is built to them; the build checks each promise
  is there and reads as what it is called (`place-story`). A need the place cannot meet goes back to the story,
  which changes.
- *Reads as* is judged from the player's side and tested by sight, as story-line "What each quest needs of its places"
  words it (how the player will know it).
- *A quest record* is written only for places that are built, with every person and thing placed at a spot measured
  from the built place.
- *Dialogue* is written from the speaker's surroundings sheet (dialogue-write section 1).
- *The truth reader* (text-review) and the paper player's `look` are the last check, not the method.

So a story may be written before its places are built; a quest's record and its words may not. Journal entries follow
quest-write rule 10.

## The order of work

| # | Step | Skill | Leaves behind |
|---|---|---|---|
| 1 | The story of the main quest or a faction's line | [story-line](../story-line/SKILL.md) | a line story read on paper: each quest an outline with its sketch, passing `python3 -m tools.questform sketch` |
| 2 | Each quest as a record that compiles to the form, with what the player is given at each stage | [quest-write](../quest-write/SKILL.md) | the record (quest-write §1 says where it lives); its form passing `check` and `reach` |
| 3 | A fresh review of the record | [quest-review](../quest-review/SKILL.md) | findings; nothing blocking left |
| 4 | The designed quest played on paper, milestone by milestone, until a run passes | [quest-playtest](../quest-playtest/SKILL.md), moment 1 | a passing run per way through; its notes carried to the next quest |
| 5 | The quest's dialogue, then its review | [dialogue-write](../dialogue-write/SKILL.md), [text-review](../text-review/SKILL.md) (its style reader, and its truth reader against the speaker's measured surroundings) | lines in `story/data/quest_lines/`; review hits applied |
| 6 | The written lines checked against their intents | dialogue-write, section 6 (a reader, not the writer) | a row per topic: intent, delivered yes or no; every no answered |
| 7 | Records into the game | [quest-build](../quest-build/SKILL.md) | the plugin seeded, read back, compared to zero, checked |
| 8 | The built quest played on paper | quest-playtest, moment 2 | runs recorded |
| 9 | Deploy, the agent's walk, then the owner's walk check | quest-build sections 6 to 8 | deployed when no stream is live; a walk sheet; an owner check posted |

- **A minor quest** (one place's people, no line) starts at step 2 from a premise; steps 3 to 9 are the same.
- **A whole line** runs step 1 once, then steps 2 to 8 per quest in the line's order, so each later quest is played
  with what the player knew at the end of the one before (`--know` its passing run's notes) and its state
  (`--after`).
- **Going back.** A finding goes to the step whose output contains the fault (quest-playtest says whose each finding
  is), and every step after it is run again only where what the player meets changed.
- **A place's talk** (general dialogue for everyone a player can walk up to in a drafted place, not only a quest's
  people) is [talk-write](../talk-write/SKILL.md), per place; a quest's people get their lines in step 5, and
  talk-write makes a place person's own talk agree with them.

## Who writes what

- **Fable writes the overall story** of the main quest and of each major faction (step 1), knowing the ceiling, so
  nothing undeliverable is written.
- **Lanes build quests from it** (steps 2 to 8), one quest or one line per lane, each in its own worktree. A quest
  writer turns an outline into a record without inventing; a gap in the outline goes back to the story's author.
- **Readers and players are fresh agents** who see only what their step allows (quest-review: the record and the
  world; paper players: the game; story readers: the story as a player meets it), without the author's reasoning.
- **The owner judges look and fun in game**; an agent's hand walk (quest-build section 7) checks that the built quest works.

## How rounds converge

Every review step (story readers, quest reviewers, text readers) runs in rounds, and rounds never chase each other:

1. In one round every reader reads **the same version**.
2. The author gathers **all** their findings before changing anything.
3. The author makes **one coherent set of changes** that answers them together, inside the ceiling; no change is made
   for one reader's taste alone.
4. The next round's **fresh readers judge the set whole**.

Readers are evidence, not votes: agreement across readers is a finding, one reader's preference is not, and a
reader's call on look goes to the owner instead. A round ends the loop when it raises nothing blocking and nothing
new the author agrees with.

Paper players are not readers and give no opinions. Each run is one fresh player who says at every milestone what is
going on, what they will do next and what options they have; the writer grades the answers against the record's
information plan, answers every miss, and plays it again with a fresh player until a run passes
([quest-playtest](../quest-playtest/SKILL.md)).

## Where the bar and the research live

- Read `docs/design/consistency.md` before any work: one world, told the same everywhere, and which side changes when two disagree.
- [owner-bar](../../../story/design/owner-bar.md): what the owner wants quests, story and writing to be. Every
  writer and reader reads it first.
- [province-vibe](../../../story/design/province-vibe.md): the province's mood, cited to the lore; `story/lore/`:
  the lore and the agreed extrapolation that every world call cites.
- **The quest design research** (`docs/research/writing/`: open-world RPGs, the Elder Scrolls, quest lines, actions
  and skills, five quest shapes) is distilled into [quest-write/principles/](../quest-write/principles/general.md),
  routed by quest shape ([shapes.yaml](../quest-write/shapes.yaml)). Each principle ends with its source tag, so it
  can be checked against its note; story-line, quest-write and quest-review all read the same files.

## How the skills learn

A finding from a paper player, a reader, a walk or the owner changes the work at once, and changes a skill once a fix
has cleared it. Then the class of the fault is written into the step where it could first have been prevented (a
principle file for a design fault, quest-write for the record, quest-review for what a reader must ask,
dialogue-write for a wording fault, place-story for a spot, quest-build for a build fault), by rewriting the section
it belongs in, so each rule is stated once, in the skill that owns the step, as plain recipe. A walk's fault closes
as quest-build "The agent's walk" says. A quest fault the walker opens trials on is worked from both sides at once, as
place-change "Walk faults" says for a place: the quest agent reads the built quest and the code that made it into the
same trials file and sends the walker predictions to test live.

Each walk's lessons go the same way, into the skill that owns the step. When a skill has grown past one job, it is split into sub-skills this map routes to, and the lesson goes into the sub-skill that owns the step; a skill is never lengthened by appending.

## Working as lanes

- One lane per quest, line or tool change, in its own worktree, landed by the lead.
- A lane puts its scratch in a folder of its own (under the worktree's `out/`) and deletes only that folder, since
  lanes share the session's scratch space.
- Long jobs (a seed, a set of paper runs) run under `tooling/job_guard.sh`.

## Recording progress

Each step of a main quest is marked in the work pile the time-left dashboard reads, `start` as it begins and `done`
as it finishes, so its real duration times the next like step: `python3 tooling/work_status.py done <item> --evidence "<commit, job or walk sheet>"`, committed with the step's own
change. The items are `quest:<MN0N>:<step>`, the steps in order `fit` (the record fitted to the built places),
`dialogue` (written by dialogue-write), `intents` (lines checked against their intents), `built` (quest-build's
read-back at zero), `deployed`, `walked` (an agent's hand walk in the deployed game, judged by eye with captures on a
walk sheet) and `confirmed` (the owner's word on his issue); and `quest:plumbing`, the builder's own run on the
new world. A station of the block proof is done when `proven --hand` records it. A step found broken again is marked
`open` the same way. `python3 tooling/work_status.py list quest` shows where each stands.

## Tested on

Every quest, form or station change faces the tests in docs/design/what-your-change-is-tested-on.md. Read the section for the change before starting it, and run its command before the change joins main.
