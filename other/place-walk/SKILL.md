---
name: place-walk
description: The agent's walk of a drafted place in the game, walked in a walk session the owner has asked for, after a full update of the play machine, the loop that cures what only the game shows before the owner sees it - what the game shows that the studio cannot, the route planned from the place's files, the stills to take on each way in, at each building and through each door, stills read tile by tile by an inspector with no brief, faults sent back to the place's agent in the order a player meets them, each fault kept as a row with the spot it was seen from and re-checked by a still from each of its stands, and the walk's honest tally. Use in a walk session the owner has asked for (`python3 -m tools.ingame.walklist asked`), after a full update of the play machine, for every place whose cards it holds, until its walk is clean.
---

# The walk in the game

Step 11a of the place path ([place-system](../place-system/SKILL.md)). Before: the place's checks green
(`place-check`). After: the owner's check of what only a person can judge.

## The loop

Every known item is fixed first; only then is the play machine updated once, with everything
(`tooling/update_play_machine.sh`); then one session walks every new-shape card the update carries (a card its owner marked a proven
shape, `work_status.py proven <card> --by <block or skill>`, is done once on the play machine and is never listed), and each card is kept open or marked done. Each fault's fix is started as soon as the walk records
it, by the agent that owns that kind of work; nothing goes to the play machine until the walk is over and every known
fix is in; then the loop goes round again. The play machine is off between; nothing starts it for part of a batch, and the walk agent never
waits on a reader: readers work while it walks the next place. The closing steps (the far view and the other final
tickets) come once, when every card is confirmed done, never in front of an update. The recipe for driving the game by
hand, its rules and its tools is [agent-walks](../../../docs/design/agent-walks.md), read whole before a walk.

## Plan the route

Write the route down before the machine starts, from the place's files: `approaches.json` (every way in and its
stations), the design's table of buildings (`place-design`), the rooms and their doors, the open items of the
walk sheet. One loaded game serves the whole route; set the hour by console where an item is about the day. Move by
console to beside each thing an item is about, then take the last few steps, the look and the act by play. Whether a
way exists (a walk, a door's path, a gap between pieces) is settled in the studio with its route and collision tools,
never by walking it in the game. A block on the route is forced past as "A block on the way" says. A quest walk that passes through the place takes
the same owed stills on its way (the place's cards are on the same list) and records them against the place's rows,
so a place's open items are kept current in `STATE.md` and the fault rows for any walker to pick up.

## One session, one list, one film

The play machine is started for a full update and then one session that checks every card on it; it is off between.
`python3 -m tools.ingame.walklist` prints the session's list: every new-shape card whose fix is in the game files the machine
holds (cured fault rows, owner items, asks, a place's talk, quests), each with where to stand and what to look for.
Its order is a suggestion: every card that needs a fresh new game first, together, in one new game; then place by
place; then each quest whole, start to end, from its own console start state, laid on a new game with
`python3 -m tools.questform.startstate <quest> --apply` and used only once it reads back whole (every stage, item and
value it set shows in the game; a line a mod's window cut is typed again, and a state that stays short is laid again
on a new game). The walker changes the order as it
goes wherever another order saves a new game or a journey, and judges each card as it goes: `walklist begin <card>`,
the look, then `walklist seen <card> --still N` (with `--also M` for its other angles) or `walklist reopen <card>
--still N --what "..."`. A card that cannot be judged this session is skipped with its reason (`walklist skip <card>
--what "<why>"`, or `--blocked-by <card>`); it comes back on the next session's list.

The walk's last act, before the play machine is stopped and before the walker returns, is
`python3 -m tools.ingame.walklist end`: it refuses while any step is todo or in hand and lists each; judge or skip each
and end again until it prints `0 todo`. A return without that line is not a finished walk. An open record left behind
reads as a live walk, stopping every Papyrus compile (`infra/gpu-box/records_jobs.sh papyrus`), for 120 minutes after
its last write and for as long as the play machine is up, and the tick owes it until it is ended.

## A session survives a crash

A session is planned for crashes: of the game, the play machine, the stream, the walker's own session or context, the
build VM, a timeout. Its work is saved as it goes and never held only in memory or only on the play machine:

- `python3 -m tools.ingame.walklist session` freezes the list into the session's live record on the build VM
  (~/.argonia/state/walk-session/record.json), each quest as its stages in order. The record is rewritten whole after
  every step: each step's state, its stills and words, where the walker last stood, the saves made, the film's part.
- Each still comes back to the build VM as it is taken (`hand.sh`); a step is judged (`walklist seen`, `reopen`, or
  `skip` with why it cannot be judged here) only once its still is here, and its verdict goes to its own ledger first,
  then the record. Judging a step again writes nothing twice.
- `walklist begin` makes a named game save at each place arrival and each quest stage, listed in the record.
- The film is recorded in three-minute pieces, each copied off after every judged step.
- A card put on the play machine after the session began (its fix found in the copy later) joins the open session:
  `walklist resume` (or `walklist session` on an open session) adds every card on the machine the record lacks as
  new steps after the last, touching nothing judged.
- Nothing reaches the play machine while a session is open: a restart (`walk_ready.sh`, `walklist resume`) starts
  the game with what the update put there, the hand plugin included, and builds or sends nothing; a compile owed by
  a change waits for the session's end.
- After any crash, `python3 -m tools.ingame.walklist resume` starts whatever is down (the play machine, the game, the
  film's next part) and prints the first step not judged and how to reach it: the save to load, or the console way
  from a new game (a place's stand by coc and position, a quest by its start state and the stage before). A new
  walker, or the same one after a compaction, carries on from `walklist next` alone. Nothing judged is done again,
  and nothing requires a whole pass in one run; a quest is still judged in its stage order.
- The session's first minutes are the crash drill (agent-walks, "The crash drill"), before any real work.
- Then the game's memory is read, before any card: on a fresh new game with no console line typed, the game's
  private bytes (`infra/gpu-box/run.sh ps '$p=Get-Process SkyrimSE; "{0}`t{1:N2}" -f (Get-Date -Format
  HH:mm),($p.PagedMemorySize64/1GB)'`) every 10 minutes for 30 minutes standing still and 30 walking the place on
  foot, once with the film recording and once with it stopped, and 20 minutes standing with the hand plugin idle
  (`tools/ingame/hand_off.sh on`, the game started again, readings by `run.sh` alone; then `hand_off.sh off` and
  the game started again before any card), each reading a row of
  `~/.argonia/state/walk-session/memory-<date>.tsv` (time, GB, what was done). The same reading is taken at every
  save load and every hour of the session after, so the play that grows it shows by its rows. When the walk stops, `walkfilm stop`
  keeps the session's Papyrus, SKSE and plugin logs under `~/.argonia/state/walk-logs/<session>/` with each log's
  size and most repeated lines in its `summary.json`.

The session is filmed whole: `python3 -m tools.ingame.walkfilm start --session --hours N` once the game is loaded (N is the round's length in hours,
sized from its cards; the disk room asked on each machine is N hours at the rate of past session recordings, twice over, and
a refusal says the number: lower N to the real length; default 8), before the
first move, and `walkfilm stop` at the end. The game is never closed inside a session: a fresh new game is taken from
the game's own menu, so the recording runs on; if `walkfilm status` says the recorder stopped, `walkfilm start --session --continue` starts its next part at once and the cut
joins the parts; it continues only a session begun on the play machine's present update, and after a newer update it
starts a session of its own, so one film is one walk. Every `hand.sh` move is logged by itself, and each `walklist begin`
marks the card's place or quest as a chapter; a place entered with no card begun is marked with `walkfilm mark
<place>` (a quest with `--quest <code>`). At each stand and each verdict the walker runs `python3 -m
tools.ingame.walkfilm note "<text>"`: one or two plain sentences for a viewer who knows nothing of the project,
saying what is being checked, what is seen and what is concluded (no ids, file names or tool names). A note is
written after its stills are read cold, while the walker is still at the view, and says only what those frames show
(the film puts a `--look` note over the view just before it when the next console move begins within a second of it,
and any other note over the view after it): the cure that was meant, a record or a
check's pass is never a caption, and a frame that shows a fault has the fault said, whatever the walk set out to
confirm. `walkfilm status` reads the recording's size and length on the play machine while it runs, and says whether
sound is being captured. `walkfilm stop` ends it and fetches the recording; that is the walker's last step. The
cut then runs by itself as a job (`film-cut-<session>`, every part joined): one film per place and per quest (each
caption's shot kept from its note to the next, everything uncaptioned dropped, captions at the bottom,
about 8 MiB each), with a chapter for each card begun in it. Every place and quest the session filmed on purpose (a
`walklist begin`, a `walkfilm mark`, a start naming it) gets its film from this session, replacing its last one
(`walkfilm index`): one film per place and per quest, always the most recent; only a place the stills alone found the
walker passing through keeps its older film. A walk the lead asks for is a card on the list like any other (a card
of a `seen` step alone needs no update first), so every check is begun with `walklist begin`. Each film is copied into the progress dashboard's film folder with the date it was
filmed, and the lead woken with the films that changed to publish and each film's contact sheets (a frame every
four seconds, nine to a sheet: `walkfilm sheets <film>`). The lead gives each place's sheets to an `inspector` with
no brief but the kind of place; its findings, with their film times, go to the owners of the cards they belong to,
never new cards by themselves, and onto the later list where no card holds them and no player is stopped. A session left uncut (a crash, a stop cut off) is
cut by the next `walkfilm start --session`. `walkfilm owed [<session>]` lists each place and quest the session filmed
with no film from it (exit 1 while any; the tick's readings print it); `walkfilm inspected <session>`, run after the
inspectors' read, deletes the raw recording only when nothing is owed, or with `--discard "<why>"`, written to the
session's log, and a session with that reason in its log owes no film (`owed` prints the reason and exits 0): run
`inspected` before the raw recording goes, so a film that can never be cut is never left owed. Nothing about the films is left for the walker to remember.

### A film the owner can follow

A caption opens a shot: each `walkfilm note` keeps the film from a second before it until the walker's next note
(or the next card; the last runs 12 s past its note), with the caption on screen throughout, and every second with
no caption falls out of the film. Inside a shot the cut leaves out by itself every console use of the walk's tools
(`hand.sh -Console`, the console key, and every tool that goes through `hand.sh`: doors, waits, `walk_ready.sh`) to a
settle after it, every still the console shows, and every span marked `walkfilm cut-out start "<why>"` to
`cut-out end`, and every dead frame (a view that does not change while the walker thinks, waits or loads) past each
caption's reading time. What it keeps: movement and action, talk whole for as long as a conversation or a trade
window is on screen, still or not, and a look: a note made with `--look` holds its still view on the thing under check
for its reading time and four seconds more. A caption whose shot opens on a console move is read on the view the move
lands on. Captions are drawn at the top of the frame, clear of the game's
subtitles, dialogue menu and trade window. A check is the run of captions from one `walklist begin` or console
move to the next: the cut keeps each check whole or leaves it out whole, never part of one, and a film over its size
leaves out whole checks and says which in `film.json`. `walkfilm stop` prints each shot's seconds kept and seconds the
view moves, says a shot over 60 s (caption again where the view changes), fails a shot whose caption says an
approach and whose view barely moves, and writes all of it into the film's `film.json`. So the walker, filming for a
viewer who knows nothing of the project:
- Films each check whole, from its first caption to its verdict, captioning every step of it, so the film never
  says "in we go" and cuts to another check; only idle, console and staring-at-a-wall stretches fall out. Fewer checks
  shown whole beat bits of many: a check it will not show whole it leaves uncaptioned.
- Writes a note at each view it wants in the film, once the view is settled and framed: the cell loaded, true first
  person, nothing pressed on the lens; then does on camera what the note says, and writes the next note when the view
  changes to the next thing. A stretch it does not want in the film it does not caption, or marks as a cut-out.
- Films each check whole and without a break: the opening caption, the approach, the act and its result, each
  captioned as the view changes, with no console move inside the check (a console move ends it). Fewer checks filmed
  whole are worth more than many begun and left.
- Opens each card on a framed view of its own place from a few paces off, captioned; walks the approach on foot,
  holding the movement key (`hand.sh <label> -Keys 'W:3'`) and turning by the mouse, never by a console jump, so the
  film shows the walk; the act last. A position set by console (`pos=`, `coc`) is a jump the film cannot show as a
  walk: it brings the walker to a few paces off, captioned only once the view is framed.
- Reads the still after every move. A frame pressed on a trunk, post, wall or door leaf, or taken at plank or ankle
  height, is stepped back from and framed again before it is captioned; no tool finds such a frame reliably, so the
  walker's eye and the inspector's read of the cut are what keep it out.
- Films a door from a few paces back with its frame in view, then through it. The lens is never on the leaf.
- Captions name only what the frame shows. A caption said by mistake is taken out with its span as a cut-out; a
  cut-out never covers a fault.
- Distances in notes and captions are written as `python3 -m tools.game_units <units>` prints them: units with
  their metres beside them.
- The free camera is never used. A wide or high view is reached on foot, or by a console move to a spot a player
  can stand on, and taken in first person.
- `walk_ready.sh --new-game` already turns god mode on, so the walker never types `tgm` after it: a second `tgm`
  turns it off.
- A showcase for the owner (`walkfilm start <id> --showcase`, 1080p at 30 fps) follows the same rules. Its shot list
  gives each shot's place, hour and weather (set by console inside a cut-out), what is played in it (a conversation
  whole, a trade with its wares on screen, walking, sneaking, a fight), and each caption sits beside the line of the
  place record or quest it comes from; a still view on the thing under check is captioned with `--look`. A wrongly hung
  sign or a known fault is never framed. Menus stay in the film; a shot that shows one is captioned with
  `note --shows barter|training|talk|book|container`, and the cut checks the stills of its moves show that menu (the
  hand plugin's `menus` once its build reports them; until then the walker reads the menu on its still): a training window captioned as buying is retaken. A filmed move that leaves a menu open has
  its pointer pushed into the corner by `hand.sh` itself. Before the film is cut, `walkfilm framecheck <walk>` puts
  the planned cut on numbered sheets (a frame every 2 s); an `inspector` with no brief marks each frame whose lens is
  on a wall, a body or the ground into `framecheck/bad.txt`, and `walkfilm cut <walk>` drops those spans, folds a
  caption left with no footage into the next, and writes into `film.json` the seconds kept and moving, the pieces
  planned and the frames marked, and `fit` with every reason it is not (no eye-check read, a shot failing its report,
  a menu not shown). A film is shown to the owner only when `fit` is true; an inspector reading the cut a frame every
  8 s is the last look.

The talk cards leave out every person who is always hostile: they need no dialogue and no check. One hostile by
default who turns friendly on joining a faction is talked to in the friendly state only, joined first.

## The camera

A walk is taken in true first person, whatever view the game starts in: `walk_ready.sh` ends with `hand.sh first`,
which sends view=first and reads the camera back until the game shows true first person (the camera at the eye, the
player's own head out of view). A view set while a menu is open is lost or leaves the camera inside the head, so after
a new game the walker runs `tools/ingame/hand.sh first` once the race menu and the name box have closed. While a walk
is filmed, a still not in true first person is refused, and the fault ledger takes no refused still: run `hand.sh
first` and take it again. The walker switches to third person (`hand.sh ... -Cmd 'view=third'`) only to judge
something that needs it (the player's body or gear, the view through a door or in a tight room), and back with
`hand.sh first` at once.

## The walker's judgement at each step

The walk is the walker's reasoning, step by step, never a route followed on rails. At each step it asks what it is
looking at and whether the look is fair, and it acts on the answer at once, in the game, without handing back.

### Before a verdict

Every verdict, a fault or a "good and done", is reached by one loop. The walker asks: is there any way I might be
observing or measuring this wrongly that would reverse my judgement? If no, the verdict stands. If yes, it asks what
simple thing would check it, does that check (or those checks), and judges again; a judgement that changed goes round
the loop again, until the walker is confident the thing is either done or a fault. The ways considered and the check
done for each are the verdict's `--doubt` (`faults add`, `faults state`, `walklist seen|reopen`; "none: <why>" where
no way could reverse it); a verdict without one is refused. The ways below are examples only: the walker reasons
from the thing in front of it and devises its own checks.

- The thing, or part of it, out of view: the camera is turned onto where the game says the thing is, never where it
  is assumed to be. A person is found by the still's own `people` row (their position and the furniture they use) or
  `getpos`, and the frame reaches about 42 degrees either side of the facing; a person heard but not seen is first
  faced, and `faults add` refuses a "not drawn" person no still of the row held in its frame. A list is read end to
  end (`hand.sh topics` for a person's dialogue: "Talking to a person"); a thing is seen from two more angles about
  90 degrees apart, nearer and further.
- The camera: inside something, clipped by a wall or a roof, pressed against the player, or standing where no player
  stands (a stored stand is where an earlier camera stood, never proof that a player can stand there; a console move
  onto a door's ref puts the player outside the room's walls, where they read bare). The walker looks round, takes a
  step, moves to where a player walks and looks again; a room is entered by its door, its arrival or `look <place> in
  <room> stand <thing>`, and the last steps walked. A room is taken by console with the line
  `python3 -m tools.ingame.room_entry <place> <room>` gives: `coc ANP_<room>` where the id has only letters, digits
  and underscores, else `player.moveto <hex form id of a reference in the room>` (the console's `coc` cuts an id at a
  dot or a space, quoted too, and a bare `moveto` moves nothing: it acts on a selected reference, so it is always
  `player.moveto`); `python3 -m tools.ingame.room_entry <place>` lists a place's rooms that need the second form, and
  `walklist` prints them under its cards. `door.sh` says on stderr which step stopped it on every non-zero exit.
- The game's HUD: a prompt, an E and a console `activate` are judged only on a still with the HUD up (the compass in
  the bottom right, the crosshair in the middle). A console move, or leaving a menu (the lockpicking screen among
  them), can leave a game with the HUD gone and no menu open, where nothing shows a prompt and E does nothing
  anywhere, until a `coc` or a load brings it back; the still's reads then say "prompt unreadable", never "prompt
  none". Seen there, the walker brings the HUD back and tries the act again before any verdict.
- Its own handling set the state it judges: a console move, a console hour, a person held still (AI off, `tai`), a
  quest or scene started by console. The judgement is repeated as a player reaches it: by the door or its arrival,
  by waiting instead of setting the hour, with the person's AI on where his routine has him, the quest started as a
  player starts it, the scene's start crossed on foot.
- The console toggles in force (`tgm`, `tdetect`, `tcl`, sneaking): each is named, and the judgement repeated with it
  off wherever it could matter (a person who will not talk or trade, a scene that will not start, a guard who does
  not react); an overheard scene in a hostile place is listened to with the people not detecting the player (the
  owner's way: a player sneaking up unseen), given by typing `tdetect` once until the console answers that AI
  detection is off, or the people fight instead of talking, and the note says so.
- Something that can vary (an event, a spawn, a line a person picks, a script that runs late while the game's
  scripts are backed up): tried again, and five times before it is called "never".
- The hour and the person's schedule; the weather; a fresh game against a saved one.
- A distance: the game and the tools give game units, written with their metres as the tool prints them, never
  converted by eye ([place-system](../place-system/SKILL.md), The working method); a distance far larger or smaller
  than the stills show is a misread unit until a tool's figure says otherwise.
- An absence read from a list: a list holds only what it was made to hold. The game's loaded-actor list has no
  critters made by spawners (bees, dragonflies, torchbugs and the like are activators that make their insects near
  the player, by hour and weather), and a place's own critters and animals are rows of the place, not of the
  ecology's tables. "Nothing here" of small life is judged by eye at the place's spawner spots and its own rows
  (`wildlife <place>` reads both), in the hours and weather they fly, never from the actor list or the ecology alone.

Never a fault, so never a row: fog, mist and haze, wherever they stand; a small flat banner or cloth sign hung on a
wall (the owner's look, 2026-12-05).

A fault seen only from a stand no player reaches is no fault: the row is closed `not-a-fault` with the stand's
measurement. Three tools back the walker's doubt, never in its place: `walklist seen|reopen` refuses a still whose
stand is on none of a room's floor; `python3 -m tools.ingame.stand_check <place> [<row>]` measures each stand of a row
against the place's walking mesh and the pieces round it (a card's stands are measured at its `walklist begin` and when
its row is added or judged; the session's list only reads those marks, in seconds), and `faults retakes` prints a
failing stand as "stand not a player's" for the walker to find a real one (`look <place> stand --for <thing>`, then `faults more`); `python3 -m
tools.ingame.walklist papyrus` reads the tail of the game's script log for a backlog.

While it checks one card, the walker reads the whole frame, not only the card's subject. A plain fault in view that
belongs to work already on a card is written at once against that card (`faults add --earlier <card>`); it is new only
by the owner's bar (stops a player, or plainly broken), else on the later list. Before it closes a place, the walker
reads its own stills of that place again as a stranger, the whole frame of each, and writes what it missed the same
way.

### Trials of a fault's cause

Once a fault is sure, the walker asks which trials in the game would show its cause, and runs them while the game is
up, so the owning agent's next cure is the right one rather than a round of fixes and walks. Each trial is written
before it is run, with what it predicts, and its result after:
`python3 -m tools.ingame.faults trial <place> <id> --what "<the trial>" --on "<whom or what>" --toggles "<tgm, tdetect,
tcl, sneaking: each on or off>" --predict "<expected>" --result "<what the game did>" --still N`. The rows go to the
fault's trials file (`newworld/places/<place>/walk-trials-<id>.md`). At its first row the walker tells the fault's
owning agent the trials are open, and that agent starts at once from the files side (place-change, "Walk faults";
quest-system, "How the skills learn"): the two keep the one file, each row a live trial (`--kind live`, the default) or
a reading of the files (`--kind files`: no still or toggles), each with its prediction or question and its result.

Some causes no trial in the game can show. To form a prediction, or to know what the game should hold before a trial,
the walker also reads, and never edits: the place's files, the built records (the plugin dumps and the read-back
tools), the tools' code and the skills. A dialogue's audio, say, is read in its topic's info stack before a day is
spent on trials of its conditions. It changes nothing in the repo but its ledger rows.

The walker reasons each next trial from the last result, and the set is thorough, never one inconclusive try and on.
The kinds below are examples to consider, with whatever else the fault's own situation suggests, case by case:

- ours or Skyrim's: the same act on a vanilla thing or person of the same kind (a control);
- the person or the place: another person of the same kind, here and elsewhere;
- this game or any game: a fresh game against the saved one;
- once or always: the act repeated;
- each condition involved, its live value read (`sv`, `getav`, `getfactionrank`, `getstage`, the package and the hour)
  rather than assumed.

A trial says what the game did, never that a way on foot is missing: that is `reach`'s ("Reaching a thing").

A visual fault's trials may also move, turn, scale, sink or swap the thing by console (`setpos`, `setangle`,
`setscale`, `disable`/`enable`, `placeatme` of an alternative), for about ten minutes a fault, to find a seating that
looks right. Before the first move the thing's `getpos`, `getangle` and `getscale` are written down (`faults trial
<place> <id> --move <ref> --cell <cell> --orig "x,y,z@ax,ay,az*scale"`; a thing placed is `--placed <ref>`); each
seating tried is a trial row with its values, a still from the fault's stand and one more. The seating that looks
right goes to the owning agent as proposed values in the place's own units, which it applies in the place files by
the place skills and confirms by the studio look; a door, or anything of a carried building, is never moved apart
from its building. Afterwards `faults trial <place> <id> --restore --then last-clean-save|fresh-game` puts every
moved thing back and deletes every placed one, and a still from the fault's stand proves it. Nothing judged after a
console move stands in that game: the walker saves nothing over it, loads the walk's last clean save or starts a
fresh game before going on, and `faults` refuses any verdict while a move is not restored.

The trials end when a cause is proven, by a live trial whose prediction came true, with its opposite tried or a
files reading that shows the mechanism (`faults trial <place> <id> --close proven --proven-by N --opposite M --why
"<the cause>"`); when the game can show no more and the cause is for the files side (`--close files-side --why "<what
the game ruled out>"`: the walker goes on, and the owning agent's cure names the live trial the next walk runs to
prove it); or when two rounds in a row give no new information and neither the walker nor the owning agent has an
untried idea (`--close not-found --why "<what is ruled out>"`). About 30 minutes of game time is spent on a fault's trials, longer only for a fault that
stops a player or where the lead says so. The lead is told in a few words at each close. The
owning agent starts its cure from the trials file, and its Cures commit names it (`Trials: <file>`).

## Reaching a thing

The walk agent moves by console (`player.setpos`, `coc`) to beside the thing and walks only the last few steps and the
act itself (E, talk, pick) by play; walkers are poor route finders, so the walk is never the evidence that a way
exists or does not. Whether a thing can be reached on foot is settled outside the game, from the place's built walking
mesh and the collision floor under it:

- `python -m tools.places reach <place> --from <ref|x,y,z> --to <ref|x,y,z>` answers yes with the route's length and
  steepest step, or no with the island A is on and where the mesh ends nearest B. The studio's `probe --mesh` and
  `playwalk`, and the navmesh and nif collision readers, give the same from the other side.
- A fault of the kind "cannot reach / blocked / no way to" is recorded only with that output:
  `python3 -m tools.ingame.faults add ... --route-evidence <file>` refuses it without. A walker's failure to find a way
  is a still to read, never a fault.
- A place agent changes a door, a stair or a way for reach only when the measurement shows no route; a route that
  exists is left as it stands, and the walker is shown it.
- `hand.sh --help` prints the rule.


## Doing the act

A walker never fights by hand: an agent cannot fight properly. Every fight, every killing and every fight branch of a
quest is passed by console: `kill` on the enemy (`prid <ref>`, then `kill`), or the quest's own console route
(`setstage`, a yield's stage); the command goes on the row (`faults add ... --forced`) and on the film (`walkfilm
forced`). What the walker checks is what follows the fight: the stage set, the message, the loot on the body, how the
people around react. No press of hand.sh is for fighting.

Every other act is pressed by `hand.sh <label>` with the thing or the person under the crosshair:

- a talk: E, then the topics by `hand.sh topics` or by `-Keys` alone (W, S, ENTER, TAB);
- a take, an open, a pick: E;
- an act that needs a held press and is not a fight (a lockpick turned, a lever held): `-Mouse hold:<ms>` for the
  left button, `-Mouse rhold:<ms>` or `-Mouse rclick` for the right.

While a dialogue or the map is open the walker sends no mouse move at all (no `-Mouse` turn, `park` or `menu,x,y`):
there the mouse turns the camera down onto the player's own body or drags the map. hand.sh itself makes no mouse move
after a call in either menu, and no head-in-view retry while any menu is open: a still refused for the head in view
inside a dialogue is taken again after the dialogue is closed, with `hand.sh first`.
## A block on the way

A walk does as much of what is owed as it can in one turn. Whatever stops it reaching the next owed item in the game (a
door that will not open, a stair that will not take the player, a person who will not let him by, any blocker of an
area, a building, a room or a person of the place) is a fault row (`faults add ... --forced "<console command>"`); the
walker passes it by console (`unlock`, `player.setpos`, `coc`, `moveto`), the command written on the row, and checks
everything owed behind it in the same turn. A look reached through a forcing records what it shows and is never a
row's `seen` (`faults state ... seen` refuses `--forced`): a cure is seen only on a look reached with nothing forced.
The rows found go back as one list and are cured as a batch. A block is a fault of the game's play, never a finding
that no way exists: that needs `reach` (above).

## The stills

Each still is taken standing where a player stands, with `python3 -m tools.ingame.look <place> <from> <at>` (it
waits for the game to settle and refuses a still that did not); the first look at a thing starts from `stand`, the
stand the studio chooses on walked ground with the thing in sight (`look <place> stand <ref>`). By hand:
`tools/ingame/hand.sh`.

### One call, one stand

Hand-driven means every look and every verdict is the walker's own, one at a time, reasoned before the next. The
mechanics between two looks carry no judgement, so they go in one call: getting to a stand (the console move, the
settle, the facing, the wait for the cell) and the stills of that one stand from its planned headings are
`tools/ingame/hand.sh stand <label> --at '<console line to the spot>' --face <deg>[,<deg>...]` (at most four
headings). The walker then reads those stills and judges the stills themselves first: whether each shows its subject
whole, from an angle and distance that can settle the question, with nothing in the way; where one does not, the next
call is a better stand on the same subject, as many times as it takes, before any verdict on the thing. Only then does
it reason about the thing and decide the next stand from what it saw. A call never
spans two verdicts: never two stands, never a list of stands, never a loop; `hand.sh stand` refuses a second `coc` or
`player.setpos` group. A thing that needs a second direction 90 degrees round is a second stand, so a second call,
made after the first stand's stills are read.

- Right: `hand.sh stand hut-front --at 'player.setpos x 1200|player.setpos y -340|player.setpos z 88' --face 90,135`,
  then the two stills read and judged, then the next call chosen from what they show.
- Wrong: a script or a loop that walks the stands of a card (or of a place) and takes every still, read afterwards.
  That is a scripted still-taking run, which the walk never does (CLAUDE.md, Never).

A recorded or planned stand is a starting suggestion, never a constraint. The walker reasons about each stand as it
goes: it faces the thing, checks the heading and the pitch, frames the thing whole with what it rests on, and takes
a second angle where one view could hide the fault; where the stand does not frame it well it moves, turns, steps
back or goes round to another side, and takes the still from where it judges best. The still it judges by is the stand
the row records, and the next look at that row starts there.

1. **Each way in**: from 60 m out, a still every 20 m to the threshold and two steps past it, looking on along the
   way.
2. **Each building**: a still facing it from the street at eye height, its door and front in frame.
3. **Each door**: `tools/ingame/hand.sh door <place> <door>` takes the five stills of a door used as a player uses it
   (the door and its prompt; inside on arriving; turned round; the room's door back out; outside again). A door
   inside a room is stood at from `look <place> in <room> stand <door>`, square on to its leaf and within the game's
   reach of it; a door's leaf can stand hundreds of units off its origin, so a stand by its coordinates proves
   nothing about its prompt. A locked door is unlocked by the console before E (the door tool does this, says each
   unlock in its output and keeps the unlock's still, which the walk's tally counts as a console stand-in); a door a
   quest needs picked by play is walked with `hand.sh door --by-play`, which stops at the lock instead. A caption's
   pointer marked "the console's pick" is what `prid` selected, not what the crosshair rests on.
4. **Each room**: the cold look from three views (the door, the far corner, the hearth or counter close up), as
   `place-look` (The cold look) says.

5. **Its wildlife**: at the place, its insects and birds by day: `python3 -m tools.ingame.wildlife <place>` at the
   arrival reads the critter spawners within 80 m against what the place and the ecology placed there; it fails when
   a placed spawner is absent or disabled. Calm animals are the countryside's between places, never asked of a place:
   `python3 -m tools.ingame.wildlife <place> --spot country` reads them on the roads out, each animal's base, race,
   aggression and whether it flees, ignores or attacks, and fails when the benign animals read are under half of
   those placed or a benign animal attacks the player. A fleeing kind reads hostile and in combat while it runs; its
   growing distance, and the stills, show it running away.
   A fault whose cause resists while the game is up is reasoned through live: the walker tries every reading and act
   it can think of in the game before handing it back.

**A thing is judged in 3D, from as many stands as its shape needs; the walker decides how many.** A flat sign or
banner read face on needs one still. Anything with depth (a post meeting the ground, a piece through another, a fire
in a burner, a floating or sunk piece, a door in its frame) is looked at from at least two directions about 90 degrees
apart and, where height matters, once from low or from above. A thing can look wrong from one angle and be fine, or
look fine and be wrong from another, so one still never decides it. The first stand is one a player would use; the others
are added with `--also`.

A quest's walk covers its main line once; its other routes and endings are walked only where they use a block not yet seen working in the game (quest-build, "The agent's walk"). No place or quest is ever walked whole for its own sake: each card is judged once, from the session's record, and a re-check is a still from each stand the row was judged from.

A still counts only once settled and only if it shows its subject; a refused or failed capture is never evidence of
anything and is retaken.

## What only the game shows

The studio is the place to build and to judge shape. The game adds what a studio still cannot stand in for, and a
walk looks at each:

- things fading in as the player nears them, and grass and ground cover as the game grows them from the ground's
  textures (reeds on a street, grass through a doorway);
- physics settling at cell load: a loose thing on a slope rolls, a sign whose model is not a fixed body falls;
- light: the cell's template, sun and leaf shadows, a glow with no fixture, a dark room, and windows: each room's
  windows against the building's outside, wall by wall, and daylight with no window to cause it;
- the music that plays and whether it changes at a threshold, read from the state's `music_track` (the track the
  engine picked) and `music_can` (every track of the type whose conditions hold), never from `music`: that is the
  music type, and Skyrim's types (MUSCombat, MUSSpecialDeath, the level-up type) hold Skyrim's tracks and ours
  together, so a type's id never says whose music played;
- the text a door, a sign or a person shows under the crosshair, and a door's lock and owner;
- each door: the maker's leaf where the maker set it, and its pair taking the player into the right room and back
  out to the right place ([place-doors](../place-doors/SKILL.md));
- night critters (torchbugs and moths at a Hist or a sap pool): each spawner makes its three insects once per load,
  only while the player is within 4,000 units, between 20:00 and 23:00, with no rain or snow; arriving later by
  console, or changing the hour or the weather after arrival, can find none. So the walker arrives beside the Hist
  before 19:30 in clear weather (setting both by console on arrival, never after) and stays, letting the hours pass
  by waiting. They are small, fly round and blink, so the walker then stands off the Hist on each of its four sides
  in turn, the camera on the tree and its pool, and takes three stills some seconds apart from each side, each read
  enlarged. Where none is seen, the walker selects the spawner in the console and reads its script variables
  (`sv`): `iCurrentCritterCount` 3 with `bLooping` false means they were made; 0 with the loop still running means
  a condition is unmet. Still none with them made, the walker films a slow full orbit of about a minute round the
  tree, the camera on it, under the walk's film name, so the owner can look himself, and says so in the row.

## Reading them

Every still is described cold and read tile by tile. The tile read is not done in the walker's own context: each
stand's stills are cut into six enlarged tiles (`python -m tools.ingame.tiles <still>`) and handed, with one line
naming the kind of place and nothing else, to a new `inspector` agent each time (small, thrown away after), which
returns in words a table per tile: each thing, what it rests on or hangs from, its fault. The walker reads into its
own context only the stills a verdict needs, at the size the verdict needs, and opens a still or tile itself to
question a finding before it is recorded: a fault the table missed or invented is named. The walk sheet
(agent-walks.md, The walk sheet) holds one row per item with its stills and tables.

## The state note

The walker keeps its state in the walk's ledger as it goes, never only in its context: after each card's verdict the state goes in the session record by `walklist seen|reopen|skip` plus one line in the walk sheet (cards judged, the card under way and its next stand, faults open,
what is owed next). A successor walker takes the walk up at the next card from `walklist next` and that line alone.

## Output the walker reads

Every command the walker runs prints only what its next decision needs: the still's path, a verdict line, a count,
the matching lines or a tail; a long output goes to a file in the walk's scratch folder and is read only where a
decision needs it. A console reading (`getpos`, `sv`, `getstage`) is read for the value asked, not pasted whole.

## Talking to a person

A walk never hears a place's people to judge their lines. Each dialogue shape (a greeting, a topic, a pool, a
speaks-first opening, a service) is proven in the game once; every person's talk is then reviewed off the game, as
talk-write's loop says: what the built plugin deals each person, read against who they are, where they stand and
what the player knows, by readers and by `talk_check --place` and questcheck's vanilla-talk check.

What a walk does check in dialogue (a topic offered, a sale or a barter, a service, a quest's line) it checks on the
whole topic list, never on one still: the game shows only three or four topics either side of the selection, so a
still with the list's top or bottom cut off says nothing of what is there. With the person under the crosshair, his
AI on where his routine has him, `tools/ingame/hand.sh topics <label>` is the one act: it opens the dialogue (E),
pushes the selection to the top (the list never wraps, so W held past the top leaves it there), takes a still, steps
down one topic at a time with a still at each, pushes to the bottom for a last still, and closes the dialogue (Tab,
twice where a subtitle shows) and levels the camera (pitch 0), which a talk leaves looking down at the player's body;
it knows the dialogue is open by the state's `dialogue` field, since a talk does not pause the game. A race-menu still
(the state's `race_menu`) is the game's own third-person preview and is taken as a look. A still is named to `faults`
by its full stem (`17718-menu-look`), never by its number alone, which `faults` refuses where two stills share it. The walker reads the stills in order and writes every topic, top to bottom, with
`python -m tools.ingame.topics fill <record> "<topic>" ...`; a list longer than the steps taken is read again with
`--steps` raised until the last step's still matches the bottom one. A topic, a sale or a barter is called absent only
from that record: `faults add` refuses such a row without `--topics <record>`, whose top and bottom stills and
written topics it reads.

## Faults back to the place

A fault is opened only once the walker's doubt (The walker's judgement at each step) has been worked through and a
second angle agrees with the first. A still that shows the backs of a door or of wall planks, dark slats or rods
with nothing round them, was taken from inside a wall; the stand is moved (`look <place> stand --for <thing>`, then
`faults more`) and the thing judged again from there.

A walk checks whether the work it walks was done properly: each owed row is seen from its stands and closed or reopened, and every fault of that work, blocking or not, reopens the card it came from: `faults add --earlier <card>`, where the card is an earlier row (`F012`: reopened with the new still, no new row) or a work-pile card (`ask:<slug>`, `quest:<code>`, `item:<issue>.<k>`, `talk:<place>`: the row is a check of that card and reopens it, never a card of its own). A row of no earlier work is `--earlier none` with `--new stops-player|very-broken --why "..."` (its own card) only for something very clearly broken by the owner's bar: it stops a player going on, or is plainly visually broken (a door not attached to its building, a thing sunk in the ground or hovering, people clipping through each other or walking through walls, an obvious artefact such as grey planes blocking the screen); anything else new is `--later --why "..."`, kept on the later list (docs/later.jsonl), outside the work and its lines. A look a lane writes for the walk to make (a scene to listen to, a hatch to try) is added the same way, as a check of the card whose work it looks at.

A fault is a row of the place's ledger (`python3 -m tools.ingame.faults`); its log holds only events, each with a time
and a state, and anything else said of a row goes in its note (`faults note <place> <id> --text "..."`). A row holds the still and tile, every other still of
the thing from its other stands (`--also`, repeated), the thing, where it stands, the spot and heading it was seen from (read from the still), and its origin. The origin is found before the
row is added, by `faults propose` on the evidence it prints: `regression` (a change since the place's previous walk
made it: the commit, and the row that commit cured), `missed` (there at the previous walk too), or `new-scope` (an
owner ruling since); the row is added with `--origin` and `--origin-evidence`, and a person overrules it with `faults
origin`. A cure that did not hold is not a new row: it is the old row reopened. A cure is judged by the original row's intent: a fix delivered but not meeting that intent (a door added but badly seated, for a row about getting in) reopens the row too. Before a walk, its record holds the
build it sees (`faults walk <day>-<place>-<label> --stills A-B`: one record a walk, its id unique and changed only
with `--amend`; the plugin and world hashes come from the stills' sidecars, where `hand.sh` wrote the hashes of the
files the running game holds at capture, and the commit the bench built it from, which the bench keeps by the
plugin's hash; no hash is typed). A still of an earlier bench build of the place stands while nothing the build
reads changed within a cell of its spot, so a cure made after a walk sets aside only the stills near it: those are
retaken. A still stamped with a places deploy's hashes (each deploy records them: `faults deployed`) proves that
build from any worktree. A fault found in the records with no still yet is entered with `faults add --unseen` and
its evidence, and seen later. A still with no stamp, or a stamp no bench build or deploy of the place made, is refused by `faults add`, by `faults
state ... seen` and `... reopen`, and by `faults walk`: take it again on the current build; a walk that saw another build has its judgements voided (`faults void-walk <day> --build
<commit> --why`), which keeps the judgements of cures in that build and flags its new rows for a retake.

The rows go to the place's agent ordered by how soon a player meets them: the way in first, then the fronts on the
main street, then each door, then each room. The agent mends each at its cause, by the skill that owns it
(`place-check`, A failure). Its cure is checked by the walking agent by hand: `faults retakes` lists the row's recorded stands (the first and each
further one of every cured, open or reopened row, from the stills it was last judged from), and they are where the agent
starts; a stand in a room carries the room's entry line (`coc`, or `player.moveto` a reference in it) in the same line, so each line takes the player there from
anywhere. It makes each move itself
with `hand.sh`, looks at each still as it comes, and moves again (another side, nearer, lower, another hour) until it
can judge the thing in 3D. A planned stand from files is only a starting point and proves nothing by itself; no step
takes stills in bulk without an agent looking between them. A cure is seen only
when no angle shows the fault. A row with one stand on a thing with depth gets more before the round
(`faults more <place> <id> --at ...`). A
fault the owner saw that has no walk still gets its row when its cure lands, with planned stands
(`faults stand <place> --owner-item N.K --note "<the cure>" --at x,y[,z]@heading[,pitch][,hour] ...`, two or more
directions, each tried in the studio at eye height first, a deck's z its floor, a scene's stand at the scene's hour),
so the walking agent starts from them after the deploy.

After each round, `faults churn` says per place whether the cures are making progress: progressing, churning (it
opens as many as it closes) or circling (its own cures make its faults). A place churning or circling gets no more
cures of the same kind: the lead reads its regression rows with the commits that made them, and the next round
changes the method (a narrower change, a check in the studio that catches the class) before any cure lands. A row
cured twice and open again is listed by `churn` with the order to measure its cause first (its stand, the piece at
the spot, what each cure changed there); no third cure of the same guess lands before that measurement.

Each fault class the game showed that a record or the studio could have shown gets a check there (a test, a place
check, the studio drawing what the game draws), named in the hand-back, so the machine is kept for what only the
game can show.

## The tally

Keep it honestly on the walk sheet: machine minutes, minutes per fault found and per fault closed, stills taken and
retaken, tool faults, what waited on what, and what was looked at twice. A place's walk stops
at 45 minutes of machine time; what is left goes to the next round or, where the tools are the fault, to a tool lane.
When walks stop settling items, the lead stops them and hands the remaining checks to the owner, said plainly.
What goes to the owner is only what an agent cannot judge (how it feels to play, sound balance) or could not make
work on a walk, each named with its reason.

A recipe section is proved only by a walk of the class it owns. When `faults state ... seen` prints that the row's class is
still unproven, read the class's demand (`python3 tooling/skill_lessons.py report` lists each with its newest seen row); if
the still meets all of it, run `python3 tooling/skill_lessons.py proved "<class>" --evidence "<date, session, what was
looked at, still numbers>"`; if the demand is wider than the row, write what remains with `skill_lessons.py demand
"<class>" --text "<what remains to be seen>"`. The flag is never edited by hand.
