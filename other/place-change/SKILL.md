---
name: place-change
description: Change a drafted place narrowly - by hand in the studio scene or by the one stage that owns the change, on the place files as they stand, never moving what a hand placed; bring a place level after a world rebuild; and answer the owner's studio notes. Use for every change to a place after its first draft, and for the owner's notes.
---

# Change a drafted place

Step 14 of the place path ([place-system](../place-system/SKILL.md)). The agent that drafted the place makes its
changes (the lead continues it); a change is as narrow as it can be correct.

## By hand, or by the stage that owns it

A door or a way is moved for reachability only with `python -m tools.places reach` showing no route attached; an in-game walker's report that it could not get to a thing is no such measurement (`place-walk`, "Reaching a thing").

- A thing to move, turn, sink, prune, add or relabel is done by hand in the studio scene and `look commit`
  (`place-look`), by the recipe of the step that owns it (`place-site`, `place-adapt`, `place-story`).
- A raise or lower of a seated thing (a door on its house, a box on a deck) is the seat's own `dz`: the studio's lift
  handle and Up and Down buttons write it in every seat mode, so `python3 -m tools.places seat <place_id>` keeps it.
- A piece that must lean (a boarding plank from a dock to a deck, a fallen beam) is tilted, not sunk: select the piece
  (the Pieces switch on, or a second tap inside its unit), then Tilt forward or back and Roll in Move a little, or type
  Tilt°, Roll° and Turn° (the record's own X, Y, Z angles); the agent's hands are `look tilt|roll <piece> deg`. Set the
  turn first so its length points from one end's landing to the other's, then the tilt as asin(height difference /
  length), then the height so both ends rest on their surfaces; a section through it shows each end on its deck.
- A structure (a house with its porch and door, a ship with its masts, a tent with its bedding) is moved, turned or
  raised whole as its unit, one `unit.move` that carries its doors' arrivals, its people's spots and its quest spots
  (`docs/design/place-studio.md`, Units). A piece the unit rule leaves out or takes in wrongly is put right with the
  piece's `unit` (Add to this unit, Take out of this unit), never by moving the pieces one by one.
- A carried building's doors stay its maker's leaves at the maker's pose through every change: a move, turn, sink or
  scale takes them with the unit, a new room only re-points the pair (both ways), and no swap or prune removes one;
  what each change does to doors is [place-doors](../place-doors/SKILL.md), What a place change does to doors.
- A person's spot is moved by dragging the person in the studio (or the stop's Put on map): a stop naming a bed or a
  station moves that thing and every routine naming it follows; a routine is never edited to chase a moved bed. A
  person dropped on a raised platform, deck or stair stands at its height on the walking mesh there, not on the
  ground under it.
- A world tree that stands wrong (too high, sunk too deep, in the way) is moved by Move this tree, which makes it the
  place's row (the world's one cleared there); its note names its type and measured sink, and `notes` lists tree
  notes by tree type against the placement rule's sink. A depth the owner corrects on several trees of one type is a
  change to that type's sink, made by `python -m tools.places tree_rules --apply` (`world-build`), never a hand fix tree by tree.
- A way a person walks to a stop is drawn on the stop (People: Draw the way here, taps in order, Done; Clear the
  drawn way to give it back to the game's pathfinding); the build makes the walking mesh under it the preferred way.
- In the studio a thing slides along the ground by its middle handle, along one axis by E–W or N–S, up or down by
  Height alone; a nudge of 1, 10 or 50 units is the panel's Move a little.
- A rule's output is changed by its stage alone: `python3 -m tools.places draft <stage> <place_id>` changes only the
  rows the stage owns, leaves every other row byte for byte and prints the rows changed per file.
- On a place hands have worked on (any file in `agent-edits/` or `edits/`) a stage is narrow: it adds what is new
  and leaves every standing row as it stands, naming in one line per file the rows it would have changed. Give
  `--only <id,id>` to have those rows derived afresh, hand-set or not (a door named: its pair both ways), or `--whole` for the first-draft pass over every row (a row a hand
  placed still stands as the hand left it). `add` and `quests` prove their own rows and are always narrow (`streets` is gated like the rest); `refresh`
  runs `clearance` whole, as the world moved under the place. A second run changes nothing.

| Stage | Run it when | Skill |
|---|---|---|
| `clearance` | buildings or doors moved; the world's plants were placed again | `place-site` |
| `add` | `draft.add` changed | `place-adapt`, `place-rooms` |
| `names` | who lives or works in a room changed; `draft.room_names` changed | `place-rooms` |
| `people` | the people source or the promises changed; a person has no fit base | `place-npcs` |
| `jail` | the law, the jail room or its door changed | `place-law` |
| `lights` | a station was added; a room's lights changed | `place-dressing` |
| `stations` | the record promises a station the files lack | `place-dressing` |
| `hang` | trees round a Hist moved, turned or were swapped | `place-dressing` |
| `sap` | a Hist was added, moved, swapped or died | `place-dressing` |
| `bare` | a deck, stair, fire set, bedroll or sap pool was added, moved or swapped on the ground | `place-dressing` |
| `primitives` | kept or pruned pieces changed what a collision box touches | `place-dressing` |
| `quests` | a quest placement at the place was added or changed | `place-story` |

A place drafted before the carried method has further stages of its own until it is redrafted
(`docs/design/place-studio.md`, Stages kept only for drafts awaiting redraft).

Then verify what the change reaches (`place-check`): a hand change to a structure, a door or the ground is followed
by the build and its checks; a stage's counts are the whole change.
After each hand cure of one class of fault, `python3 -m tools.places check <place_id> --only <check>` (a streets, sight-line, parity or
overlap cure: the one check, not the whole) shows whether it is cured; the full check runs once at the end.

## Variants: drafts the owner compares

A place may hold other drafts beside it, `newworld/places/<place_id>@<variant>/`, which the owner opens, edits and
saves in the studio as places and chooses with "Use this version". `python -m tools.places variant list [<place>]`,
`variant use <place> <variant>` (the current draft becomes `previous`), `variant drop <place> <variant>`. A variant
never reaches the built plugin, a gate count or a page: a tool that reads every place's files (people, stock, records)
lists the folders with `tools.places.variant.place_folders` or `game_places`, never a glob of `newworld/places/*/`. A second way of drafting a place for him to compare is made as a
variant, never over the place.

## The place's map follows by itself

The studio's Map, minimap, Services and Ways in are drawn from the session's place as it stands (every move shows at
once) and from the place's map file (`tools/places/placemap.py`), which is rebuilt with the draft bundle when the
committed files change. Nothing is run by hand for it; `python3 -m tools.places placemap <place_id>` prints what it
holds when a change of rooms, people, services or streets needs reading back.

## A hand's placement is authoritative

- A row a committed agent edit (`agent-edits/`, place.json `agent_saves_applied`) or an owner's finalised save
  moved, turned, sank, dropped, added or edited stands as the hand left it after every stage. A stage that would
  write it otherwise logs one line per row (`<row> (<file>) is placed by hand (<whose edit>): kept as the hand left
  it; the stage would have ...`): look at the row and decide which is right.
- A stroke on an added thing rewrites its `draft.add` row, so the `add` stage places it there.
- The `add` stage places a new row and copies its room; over what stands it changes only what its row now says. A
  room it copied keeps every row as the hands left it (a row that newly drops or strips a piece takes that piece out;
  a row naming another cell or cut copies the room again; a row that newly leads into a room a hand added takes it on as it stands, only pairing its doors); a door's landing, heading and arrival set by
  hand stay (what a carried arrival must be is [place-doors](../place-doors/SKILL.md)'s, The arrival), and a spur path that stands stays (a line says where the stage would differ). It takes out only a row,
  room or spur whose id proves it made it from a `draft.add` row that is gone, by name. A rerun with nothing new
  changes no byte.
- `look <place> release <row id> [--space <space>] -m "<why>"` gives a row back to the stages. An owner's row is
  never released by an agent.
- An owner's row is changed by an agent only to answer him: his note asks for it ("you should fix ..."), or the lead
  decides it. Commit those strokes with `look commit --answers <note id>` (or `--lead "<decision>"`); the studio shows
  him each as changed in answer to that note. Any other stroke on his rows is refused.
- An edit made straight in a refs file is no hand: every placement goes through `look commit`.
- A whole draft on a place holding the owner's finalised saves is refused; it needs `--force "<why no stage can be
  correct>"`, once, with the reason in the commit. A whole redraft only when a narrow change cannot be correct.

## After a world rebuild or single-thing edits

The province's ground is a fixed base that no world rebuild regenerates (skill `world-build`), so a rebuild leaves a
place's ground as it stands; every change to a place's ground is the place's own patch (`land.jsonl`,
`paint.jsonl`, its carried ground), made here and laid by its build. Bring a place level only when
`python3 -m tools.places worldparts <place_id>` names world records that moved under it (a world patch in its
cells, plants placed again, a navmesh rule), in the order of skill `world-build`. `python3 -m tools.places refresh
<place_id> ...` (under the job guard) brings each named place level itself before it builds and checks: a place
whose ground the world moved under has its ground bundle extracted again and its `clearance` stage run. The stage
remakes its own rows and lets go every other clear row (an agent's or another step's, never the owner's) whose plant
the world no longer places within 64 units, naming each; the place's own carried copy of a moved plant stays where
the hand put it. Commit the clear rows it changed. When the shared test brought the place level on main, its
changed rows come to the place's agent as a patch (`~/.argonia/state/clearance-owed/<place>-<time>.patch`, the place's
red row "the world moved under it: clearance rows changed"): apply it in the place's lane, read the checks, commit. Then read the checks: a plant the world now puts in a building, a
walk or a doorway that the stage does not catch shows in the `clear`, `streets`, `doors` or `navmesh` check, and gets
its clear row by hand. A built plan of a place the world moved under that the refresh did not name is left out of
the plugin's write and named, until that place is refreshed. After edits of single placed
things, `tools/newworld/rebuild.sh plan` names each place they reach.

## The owner's notes and edits

The owner edits the place in the studio; his work is autosaved as he goes and stays his, open, until he chooses to
save and finalise it (finalise applies it, builds, checks and runs `place-lessons`). Saving and finalising are his
alone: an agent never saves or finalises for him, and nothing an agent does waits for either. His notes reach the
notes agent the moment he sends them, with no Save, and the lessons of his fault edits so far are drawn as he goes
(the studio's "Send lessons from my edits now", and each batch of notes he sends, run
`python -m tools.places lessons-now <place>`); each edit is taught once, and his later finalise teaches only the
rest (`docs/design/place-studio.md`, Lessons as you go).

0. Read what his browsers hold and the server does not: `python3 -m tools.places held [<place_id>]` lists the
   work each browser last reported holding unsent (changes and notes per place, and since when) and every batch kept
   in quarantine. Work in his browser sends itself when he next opens the studio, but until it does it is on no disk
   you can read: a place's notes are never called done while `held` names it. A quarantined batch (work whose frame
   of the world could not be told) is placed by hand from its file under `out/places/quarantine/<place_id>/`.
1. Read submitted notes with `python3 -m tools.places notes` (the studio's "submit for agent"; notes he has not
   submitted are his still). Answer each at once with a narrow change by the skill that owns it, landed on main at
   once, and close it with `python3 -m tools.places notes done <place_id> <note id> --reply "<what was done>"` in
   plain English. When the owner asks for his notes to be actioned whether sent or not (an owner issue), his unsent
   notes are answered the same way with `--asked "<where he asked, e.g. #96>"`, which the studio shows him beside
   the reply; without his asking, an unsent note is left alone. A question, or a change larger than a narrow one, is closed with a reply saying what it would
   take, and nothing changes. A note still open past its answer time is named by `notes` and fails `handover`.
2. The notes on his changes (the g-notes in his autosave, `notes --changes`) are answered the same way, at once, over
   his open session: work out the change on a copy of his autosave applied to the place (`edits.apply_save` in a
   scratch checkout, never his file, never committed as his), then land it on main as agent edits; a stroke on a row
   his session touched carries the note it answers (`look commit --answers g8`). When he reloads the tab his session
   replays over the new draft: an op of an answered note keeps the answer, any other op of his wins, on a row you
   answered or changed for any other reason (`edits._rebased`, the studio's mirror); only a row you removed stops
   his replay, so never remove a row his session moved. A change of his own that a check needs on main (a row he removed or
   moved off a way) is delivered the same way: an answer naming his note makes on the draft what his session makes,
   and his op replays as no change. Nothing is left owed until he finalises.
   - Work in your own worktree, never in the main tree the studio serves. His session is the autosave
     (`out/places/autosave/<place_id>.json` under the shared `out/`, read through the worktree's `out` link), which
     runs on past his last named save; his named saves and notes are committed in the place's `edits/` folder, so a
     worktree rebased on `origin/main` has them. Land the answer with `make land GATE_BASE=origin/main` in the worktree, then `tooling/land.sh <worktree>`; the studio
     takes it by itself and his open tab replays his session over it on reload.
   - An answer's row is the row as his session leaves it plus the fix. A row his ops touched under several notes is
     answered once per note (`look commit --answers <note>` each; the real change rides the last, the others keep
     the row as it stands), or his ops of an unanswered note replay over it.
   - A person's, path's, walk's or quest spot's row is answered with `look <place> op <file.json>` (the studio's own
     `person.edit` and kin, `before` the row as it is now), then `look commit --answers <note>`.
   - The studio shows the landed place files: what is on `origin/main` is what he sees once it lands.
   - Prove it: `python3 -m tools.places replay <place_id>` replays his autosave over the draft as the studio does;
     it must show no conflict and no row of his moved without an answer, and the rows changed by answers are
     exactly the ones meant. Look at the replayed scene (a scratch worktree with his autosave applied over the new
     draft), never at the draft alone.
3. What the owner changed stays as he left it, his ground paint (`paint.jsonl` rows `by: owner`) too: a stage never
   writes paint, and an agent's repaint is a new stroke over his, never an edit of his rows.

In the studio the owner paints the ground with **Paint ground**: a texture from the palette (pictures and plain names,
the most used here first), a brush (soft round, hard round, scatter, eraser) with its size, softness and strength,
pen pressure widening and strengthening the mark. Each stroke is a `paint.add` op, undone and saved like every edit;
the land in the studio and in `look` captures shows it as the build will lay it.

## Walk faults

A walk fault of the place comes with its trials file once the walker opens trials on it
(`newworld/places/<place>/walk-trials-<id>.md`, place-walk "Trials of a fault's cause"). On "trials open" the place's
agent starts at once from the files side, while the game is up: it reads the built records and the code that made
the thing, writes each reading into the same file (`faults trial ... --kind files`), sends the walker predictions to
test live and takes its results as they come. The cure starts from that file and its commit names it (`Trials:
<file>`); a cause closed `files-side` is cured with the live trial the next walk runs to prove it named in the commit.

## Finishing a change

`look <place> commit` seats again every door whose surround the session changed (a shell or doorway swapped, added,
moved or raised whole), each the leaf of the frame it now stands in at that frame's maker's pose, and fails naming
any door no maker's pair decides. A batch or a rebase never writes a door row from its own older copy: the draft
check fails a door row set back to what main had before it changed it; take main's row and make the change on it.

The order of a change's checks, cheapest first:
1. After each hand change, the rules it reaches, in seconds: `tooling/check_my_place.sh <place> --only seat,life,doors,glaze,floating` (any of them: seat heights, people at work and shops open, every door, the rooms' plain walls, nothing floating or buried), every red at once; mend them before going on.
2. When the batch is done, the scoped check of the rows it changed: `tooling/check_my_place.sh <place> --only <the checks those rows reach>` (minutes: Helstrom's doors and footing in about seven, which finds all but a few of a full run's faults); mend what it names.
3. The full check once: a change to a place's people, work stops, walks or outdoor pieces is finished only when the place has been made in your own worktree and all its checks run on it: `tooling/job_guard.sh run <name> -- tooling/check_my_place.sh <place>`.
4. Main taken in once, just before landing (`git rebase origin/main`), then `make land GATE_BASE=origin/main` and `tooling/land.sh <worktree>`; never a rebase between tries, which makes the full check run again for others' changes. Every row of the table it prints must read ok; a red row is mended before the change goes to main. The tests are listed by kind of change in docs/design/what-your-change-is-tested-on.md.

The commit-msg hook (every worktree; `bash tooling/guards/install_hooks.sh` installs it) refuses a message with a cure line missing, and prints the line to paste, including the verbatim `Caused-by:` quote; a place check on tooling behind main's is refused with `git rebase origin/main` before it queues.

Every card your change fixes is named in its commit message, `Cures: <card>` (for example `Cures: fault:<place>:<fault id>, ask:<slug>`); the landing marks it fixed when it reaches main. A card you started that this change does not fix is named `Open: <card> - <why it stays open>`: the board reads it fixed, unproven, waiting for the walk, from that landing on, so where more work of yours follows, mark it taken again (`python3 tooling/work_status.py start <card> --by "..."`) and it reads being fixed; where no change can come before the walk judges it, say so with `python3 tooling/work_status.py judge <card> --why "<what only the walk shows>"`; a change that works on no card of the board says `Cards: none - <why>`. `make land` refuses a change that names nothing. A walk row you add for what this change itself made (`faults add --unseen --origin new-scope --earlier <the card this change works on>`: a hatch, a door, a room for the walk to judge) is a check of that card, never a card of its own, and is fixed by the change that adds it: the landing marks it waiting for its walk, and nothing more is run for it. Name it `Open:` only when part of what it checks is still to be made.
