---
name: hall-music
description: Make a place's hall music and tavern music - what a seat of rule and a lodge or inn play inside, as Skyrim's jarls' halls and inns play their own music types while their city plays the town's - from the place's own piece by Skyrim's measured room-to-town relationship, with Fal, picked by measure, and wired onto the rooms. Use when a place with a hall-class building or a lodge is drafted (its promise list and `tools.newart.at_draft` show "Hall music" or "Tavern music to be made by the hall-music exercise"), and whenever a place's own piece, its hall or its lodges change.
---

# Hall and tavern music

Skyrim's walled cities play one music type outdoors and in every house and shop, another in the jarl's hall and a
third in the inn, each set on the room's interior cells. Ours does the same: a hall and a lodge each play pieces made
from their place's own piece so they stand to it as Skyrim's hall and tavern tracks stand to its town tracks. The
measured relationships are in `docs/research/skyrim/hall-music.md`, their numbers in
`newworld/sources/music/hall_relation.json` and `tavern_relation.json`; the records are in `docs/design/music.md`
("Hall music", "Tavern music", "In game").

## Which rooms

A **hall** is the seat where a place is ruled or its elders sit, in a place that has music of its own:

- the place is a city (its own piece) or a town (its region's town piece); a village, camp or ruin plays the land's
  music in every room, its elders' hut included, as Falkreath's, Morthal's and Dawnstar's halls play the land's,
  unless its record gives it a true seat hall (an old xanmeer where its elders sit), as Winterhold's longhouse has
  the hall type;
- the building is where the place's rulers, council or assembly sit, hear and decide: a xanmeer, a council or
  assembly hall, a chief's or elders' great hall, a governor's or warden's keep; or the seat of a great order that
  rules itself there (Skyrim gives Jorrvaskr and High Hrothgar the same music). A barracks, jail, shop, inn, temple
  or house is not, even when it is large.

A **tavern** is a lodge, inn or eating house: a room that lets a bed or mat for the night and serves food and drink,
or, in a city or town, an eating and drinking house. Skyrim gives every inn its tavern type, a village's too. Food
sold from a door or stall is not one.

The place's design table names the rooms (`place-design`) and decides for a drafted place; their cells are the
place's `spaces/`.

## The exercise

1. **Measure.** The town piece is the slot the place's record gives in `newworld/sources/music/records.json`
   (`cities`, or `towns` by region; a village's hall or lodge takes its region's town piece). Fetch it from the bucket
   (`nw/music/ours/<slot>.mp3`) into the private folder and run
   `python3 -m tools.newworld.music.hall target --kind hall|tavern <file>` (the tools' venv, `~/.argonia/venv`; one
   file at a time, about 0.5 GB). It prints the target: length, loudness range, brightness, onsets a second,
   percussive share, and for a hall the high-register share, least bass share and mode, for a tavern the stereo width;
   and the loudness gap.
2. **Brief.** Add the pieces to `newworld/sources/music/pieces.json`, role `hall music` (two: `hall-<place>-1`, `-2`,
   as MUSCastle holds two) or `tavern music` (three: `tavern-<place>-1..3`, as a city inn's type holds three; a
   region's lodges share `tavern-<region>-1..3`), each with `place`, `region`, `town_piece`, `target_lufs` (the town
   slot's level plus the gap: hall -19.3, tavern -24.3 for a slot at -21.7), `brief` citing the records it is grounded
   in, `hierarchy` (game, region, own) and `pending: true`. Every piece names its own lead, different from the pieces
   round it; no piece is led by a high reed flute. The `axes` turn the target into words:
   - a hall: the length; the town piece's tempo; the relative minor of its key; "dark and low throughout: nearly
     everything sits below middle C"; a steady, dense low drum pattern; the low choir carrying the four-note call;
     low strings and the drone; "the level stays steady and only grows a little, with no quiet passage"; the room's
     mood from its design row; the key stated as the town piece's notes ("only the notes of B flat major,
     centred on G") and "the massed low drums stay as loud as the choir from the first bar to the last". A
     choir-led brief measures nearest; Lyria brightens what a conch or bowed strings lead.
   - a tavern: a few musicians playing in the room for people eating and drinking; the length; one steady level; a
     key, tempo and dance or song form of its own; the lead from what the lore gives Argonians (the Kothringi sinew
     bow-harp, log drums and chimes; the vossa-satl, frog pipes; songs carried by voices; the thumb piano and
     rattles); "no flute of any kind"; and `production`: "close and dry, three or four players in the corner of a
     small timber room, nearly mono, little reverb; the tune starts straight in and ends on its last chord", which
     replaces the score's spacious reverb in the prompt.
3. **Make.** `python3 tools/newworld/fal_pending.py plan` prints the requests (google/lyria-3.5, $0.10 each, two
   takes a piece). Copy them into `tools/newart/pending_fal.json` with `save_to` under
   `/home/ubuntu/argonia-private/nw-music/takes/` and hand them to the lead, who holds the Fal session. A submission
   key is used once: a second round takes new keys.
4. **Keep.** For each result: `python3 tools/newworld/fal_pending.py take <piece> <take> <request id> <url>` (or, with
   the file already saved, put its request id into `manifest.json` and copy it to `nw/music/round6/<piece>-<take>.mp3`).
   Then `python3 tools/newworld/fal_pending.py pick <piece>`: it fits every take against the town piece
   (`hall.py fit --kind`) and keeps the one with the fewest failing traits, then the nearest; its measures and fit go
   into the piece's `measured`. Where no take passes every trait, say which traits fail and by how much.
5. **Wire.** Set `"music": "hall"` or `"tavern"` and its `music_why` in each room's `space.json`. The world's music
   stage then makes `ANW_MUSHall_<place>` or `ANW_MUSTavern_<place>` (copies of Skyrim's MUSCastle and MUSTavernB
   holding the place's made pieces; it runs when pieces.json changes), the place build sets the type on those rooms
   (`Write.RoomMusic`; a room's music type is only ever set through this stage, run in the same change), and `python3 tools/newworld/music/soundtrack.py build` puts the new slots into the pack (40
   slots took about fifteen minutes).
6. **Check.** The place check's plugin row fails a hall or tavern room whose pieces are made but which does not play
   its type (`tools/places/room_music.py kind_faults`); `tools/tests/test_newworld_hall_music.py` holds the data.
   A room is an interior cell, where GetInWorldspace never holds: a track of ours that a room plays (and every track
   in Skyrim's combat, death, level-up and discovery types) carries the room clause `NewWorldMusic.Ours`/`Theirs`,
   never a bare world condition; the world read-back's interior rows (`readback.interior_rows`) fail a room type
   that is silent indoors or a default type that plays Skyrim's track in a room.
7. **Close.** Add the place to the `made_at` list of the `hall-music` or `tavern-music` row in
   `newworld/sources/art/at-draft.json`, so the promise list no longer shows it owed.

## Which places owe it

`newworld/sources/music/hall_sweep.tsv` holds the judgement of every place record (may it have a hall-class
building, the seat the record names and the words that say so); `tavern_sweep.tsv` every place whose record lets a
room for the night or sells food and drink in a city or town. Each yes is in the `match` of its row in
`newworld/sources/art/at-draft.json`, so `python3 -m tools.newart.at_draft <place>` (place-plan step 8) and the
place's promise list show what is owed until the place is in `made_at`. A new or changed place record is judged by
the same rules and its row added.

## Limits

Track ids run 0x090100-0x09013F (64 slots, one a piece), hall types 0x0901E2-0x0901F0 and tavern types
0x0901F1-0x0901FF (15 places each) in the idspace row `music`; a draft that needs more moves the music records to a
larger range in `tools/newworld/idspace.py` first.
