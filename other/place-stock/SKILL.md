---
name: place-stock
description: Stock one place of the new world (a city, a village, a camp, a ruin, a wreck) with what is in it - each person's possessions, each container's contents, the loose things and the traders' lists - on the one fixed scale, every thing with its reason, every promise of the place record delivered. Use after the place is drafted (place-system) and place-people has given its people their identities, and again for the rows a recast person or a changed fact of the place touches.
---

# Stock a place

You decide what each thing is and why, from the tools' measurements. Everything you author goes into the place's stock source,
`newworld/sources/stock/places/<place_id>.json`. Who each person is comes from the skill `place-people`
(`newworld/sources/people/<place_id>.json`); you read it and never rewrite it here.
The contract (file shapes, tables, what the build and its check do) is `docs/design/place-studio.md`, section Stock.
Nothing is random and nothing is levelled (decision 0035). Set dressing (food, crockery, cheap clutter, furniture) is placed
by hand in the scene for each household (`place-dressing`, Furnishing a room); everything significant is authored here. Never write mod record content into a source: ids, counts
and reasons only. Where this step sits in the work on a place is in the skill `place-system`.

## Inputs

- The place's facts: `db.open("newworld")`. You need `place` (kind, status, importance, culture, siting),
  `place_danger` (its disposition, strength inside and reward band, each with its reason:
  `python3 -m tools.newworld.place_danger show <place>`),
  `place_note` (above all `economy`, `hooks`, `people`, `present`), `place_give` (its promises), `place_wealth` (band, ceiling: the highest tier the place holds, open tier: the tier of what lies unlocked, reason), `place_good`, `person` and `household` (its people), and the roads.
- The scale, `newworld/sources/stock/scale.json`: tiers and their materials, gold, locks and value limits; the
  wealth bands; security, effort, owner and provenance rules; budgets; traders' gold and list values; the split.
- The drafted place as a bundle, `out/places/bundles/draft.<place_id>` (`python3 -m tools.places draft-bundle
  <place_id>`), and its place files: rooms, containers, beds, who lives where.
- Vanilla's yields as a check: `docs/research/skyrim/stocking-yields.md`.
- The lore for every world call (decision 0032): `story/lore/` and the place's own notes.

## 1. Be sure of the facts first

1. Every person has an identity: `python3 -m tools.places identities check <place>` shows 0 problems. If it does
   not, the skill `place-people` comes first. A place without people (a ruin, a wreck) skips this.
2. Read `place_wealth` for the place (`python3 -m tools.newworld.wealth show <place>`) and its `place_danger`. If a
   band reads wrong for what the lore says the place is, say so to the owner with the reason. The owner overrules
   wealth with an `owner` block in `place_wealth.json` and danger in `newworld/sources/danger/owner.json`; you never
   edit a derived value by hand.
3. Fill the place's `goods` in its stock source from its economy note: what it makes, trades and needs, each with
   the words of the note that say so. Provenance is computed from these rows.

## 2. Run the split, and look at what it catches

`python3 -m tools.places stock classify <place> --json <scratch>/classify.json`

The split sorts from record data, never by eye. Read its list before anything is taken out. Note the source's
own best things (an enchanted blade on a guard, a unique lying loose): every one of them is taken out unless you
author it back with a reason.

## 3. Derive the measurable part

`python3 -m tools.places stock derive <place> --to <scratch>/<place>.derived.json`

It writes a first stock source: a store per household by the head's band and the household's size, bodies' few
things, each person's tool or weapon, the guard's gear, jewellery and carried gold by band, and each trader's gold and
list, all with reasons. It also lists what it leaves open. Treat it as a draft: read every row against the facts and
change what the facts say otherwise. A trader's list comes from the trade's kind alone, so set it beside what the
seller is said to sell (the place record's give, the person's trade and talk) and make the list hold each thing
named there and nothing a reader of those words would not expect.

## 4. Materials: who holds what

Everything of gear is made of a material of ours, and the material decides where it may be held and how often
([items](../../../docs/design/items.md) explains the model; the facts are in `materials.json`, `item_material.json`,
`regions.json`, `kits.json` and `scale.json`). Work from the province down to the person:

1. **Province.** Each tier has its own Black Marsh materials for each slot (`scale.json` tiers `weapon`, `heavy`,
   `light`, `shield`). An item's tier is its power (`items.json` `stock_tier_id`), never its keyword. Wood, bone,
   flint, hide and leather are common. Bog iron, scale, shell and chitin are uncommon. Obsidian and bronze are rare.
   Imperial gear, bonemold and Shadowscale gear are situational. Relics, Ayleid elven, glass and ebony are ruin
   finds. Daedric and dragon gear enter only through the ledger. Dwarven, Orcish and decision 0006's list are never
   stocked.
2. **Region.** Read the region's profile (`region_profile`, `region_people`, `region_material`, `region_good`).
   Prefer its local materials and its signature goods, carry traded materials in more thinly and at a higher price,
   and hold nothing it marks absent. Give each region something a player would notice: Murkwood's fellrunner down and
   sap jars, the Valley of Storms' chitin and saltrice, a Skeith Isle pirate's mixed hoard.
3. **Place.** `python -m tools.places stock mix <place>` gives the expected mix and names the rule behind each share:
   the class target, then the bends for the region's peoples, the place's culture, its trade and its metal. Stock
   to within about 15 points of each share. A tribal or Naga camp holds organic gear only. A material whose reach the
   place does not meet (an Imperial piece where the record gives no reason, glass outside a ruin) has no place there.
4. **Household and person.** Each person takes their trade kit (`trade_kit`, matched by their trade or role) and
   their race's overlay. The kit says what they carry, what they wear, what their store keeps, the food in the house,
   and what they would never own. A household's store follows its head's kit. Where the facts call for something
   outside the kit (a dead husband's sword over the door), keep it with an `exception` on the row that gives the
   reason in words. A tribe's signature weapon is its kit's first weapon slot: the made weapon where
   `newworld/sources/art/weapon-stand-ins.json` names one as `made`, else the held stand-in it names.

Worked examples:

- **An Argonian fisher in a village** (an eel-trapper at Teel-Fen Weir, W2). Kit `fisher`. She carries a T1 flint
  fishing knife (Saxhleel Fishing Knife) and a bone harpoon (New Armory Argonian Fishing Harpoon) and wears hide
  wraps. The hut's store holds dried fish, twine and traps (river-fish, reed-weaving), with saltrice and eggs as food.
  She owns no metal two-handed weapon, no heavy armour and nothing rare.
- **A Dunmer holdout's household** (a gang-master at Ashgate Landing, a stone-grey place that bonemold reaches).
  Kit `overseer` with the `dunmer-household` overlay. He carries a bonemold sword (Bonemold Weapon Pack) and wears
  chitin. The store holds saltrice and the work's stores. He keeps no Imperial issue without a reason.
- **An Imperial clerk at a levy post** (a toll-keeper at a Warden Marches fort, where Imperial gear reaches through
  the culture crimson-red). Kit `clerk` with the `imperial-household` overlay. He carries a Legion Pugio (HTBM, T1
  Imperial), wears plain clothes and no armour, and keeps the post's ledgers and Cyrodiilic goods. He owns no
  bonemold and no relic.

The derive puts the smithing ingredients on the traders' lists. A smith sells every recipe ingredient whose good
the place makes (five of each) or its region lists (three of each). A general trader sells the leather and wood
among those. Both sell leather strips (six). Keep these rows unless the facts say otherwise.

`python -m tools.places stock reach <place>` flags every row that breaks one of these rules, naming the rule
(`material reach`, `region`, `place class` or `kit <id>`) and the record text it read. Bring it to zero before
hand-over, by changing the row or by giving it an `exception`.

Gear is decided for our place, never copied from what the source held: any item of the ladder may be given to a place
whose region, culture, kind, wealth and the holder's kit allow it, whatever plugin it is from.

## 5. Author the stock source

Write `newworld/sources/stock/places/<place>.json` from the draft and the facts, with the place record's `idea` beside them:
a trader sells first what the place itself makes, and each household keeps the tools of its trade. For each kind of holder:

**People's possessions** follow from who they are: role, household, wealth band, fixed level and backstory.
- The baseline is the archetype of role × band × culture: the band's carried gold and clothes, a tool or weapon
  of the trade, and jewellery from W3 up.
- Each person's gear follows their trade kit and their region (section 4).
- No two people of a place wear the same clothes, unless the place record or its people source says why a group
  shares a piece (a uniform, a local style, a trade's sign), the reason written on each of their stock rows;
  otherwise each person's headgear is their own, and headgear that hides the crest and horns is on at most half of
  them (`faces` reports `same_dress` and `hidden_face`). People who share a piece still never look alike.
- Dress and arms follow the wearer's people and office (`item_material.json` `dress`, each rule with its lore source):
  Naga clothes, leathers and flint weapons are worn only by the people of a place whose record says they are Naga (a
  tribeless camp), Kothringi dress only where a record says so (the Chime-Keepers), mage robes only by mages; every
  other piece is neutral. With no wearer (a container, the ground) a people's piece is held only at that people's own
  places. No Naga place trades, so a player reaches Naga make by taking it from Naga bands and their camps' chests (at
  the camp's reward band), or buying a few pieces second-hand from a general trader or fence of a place whose record
  says Naga visit it or are fought from it (the people's `secondhand` row in `item_material.json`), priced as
  carried-in goods, the list row's `why` saying second-hand; never new from a smith, never from a Naga seller. Where a kit's material has only a people's make (flint knives are the Naga's), the next material serves
  (bone, wood), and a hand pick follows the same rule. A new piece whose make names a people or office is tagged.
  `dress.misdressed(<place>)` lists every breach of the committed stock; it must be empty (tested).
- A guard's worn issue may stand above a poor place's ceiling, up to the guard faction's issue tier (T2): the levy
  issues it, the place does not buy it. Everything else a person holds stays within the place's ceiling.
- Guards carry the guard's issue, a table of ours (scale.json `guard_issue.table`, which the derive applies and
  `stock reach` checks): the first row that fits the place's kind, culture, holder and ceiling. An Argonian city, town,
  fort, keep or prison of ceiling T3 or more issues BM&V's Argonian scale armour; any other settled Argonian place of
  ceiling T2 or more, Saxhleel bone-and-leather with the Saxhleel Tribal Bracers for gauntlets (the row's
  `slot_pieces`: a worn piece is issued only when the worn-mesh audit, `assets_audit worn`, passes it); a Dunmer holdout, bonemold; an Imperial post, Imperial issue; a tribal
  camp, hide and flint; anywhere else the plain issue (T2). Every guard also carries one plain torch to light the way
  after dark. Each reason names the row. A place that keeps another issue by choice gives the rows an `exception`.
- Differences come from the facts: a net-maker carries a knife and twine, a feather-dresser a fine blade, a
  household's elder the family's old ring. Draw them from the person's trade, household and backstory.
- A notable person is written by hand: the leader, the richest household, anyone the record's hooks name.
- Read what the source outfit leaves once its significant pieces go (armour, anything enchanted). When it loses its
  only body piece, give a plain worn garment of the person's station (set dressing), so that every person is dressed.
- `worn` on a weapon means it hangs at the belt: the build carries it and the person draws it. Only armour and
  clothing make the outfit.

**Containers' contents** follow from what the container is, where it stands and whose it is.
- A container is keyed by its space and its ref: houses copied from one source share ref ids, so each row names its `space` and one row is written per space.
- A household has one store, its best-kept container, at the head's band. Its other containers keep their set
  dressing only.
- Value and protection agree. What lies open is ordinary. Each tier above the open tier is kept behind one more
  step of security. The lock is the lock of the best tier inside.
- A lock whose keeper the record or the people source names gets its key: the row's `key` {name, who or what holds
  it, why}, named for the container ("Strongbox Key") and held by that person (`person`), in another container
  (`in`) or at a spot (`pos`). The build makes the key, sets it as the lock's key and places it; a lock nobody keeps
  stays keyless, to be picked.
- The owner is a person, a household or a faction, so that taking it is stealing. Only bodies, the wild and the
  ruined are nobody's.
- On wild ground the tier follows the place's reward band: the way in is stocked one tier below it, and the
  hardest spot at the band's own tier. The boss's chest holds the band's tier and twice its gold. A loot promise
  names the store and where it is; its tier is always the reward band's (`docs/design/danger.md`).
- An encounter near a settlement (a fight with `setting: nearby`) keeps its reward with it, outside the settlement
  and nobody's: the loot give marked `nearby` is stocked at the highest reward band of the nearby fights that name
  it (`place_encounter`, in `place_danger show <place>`), never at the settlement's ceiling.
- Locks follow the place's wealth: a village's best store is S2 (Novice or Apprentice), a town's S3 (Adept), a city's S4
  (Expert, a guarded or private upper room). A capital (P5) holds at least one S5 store, a Master or key-only lock
  that someone guards, holding goods of its ceiling tier and gold at that tier's range, two to four things, beside an
  S4 strong room; its key has a holder among the place's people (`key` above). `python3 -m tools.places.stock.spread
  <place>` reads the best store against the band (`reach.json` `security_reach`).
- Each container stays within its budget: its tier's `value_max` times its owner's share. A container the owner asks to hold more
  carries `owner_exception` {ruling (his words, where and when), why} in its row: the tier and value rules pass it by
  that ruling, and every other rule holds.

**Loose things** follow from what the place is and its record: an offering at a shrine, a lost pack in the reeds,
tools at a bench. Each lies on a ref or at a position, with an owner where people live.
- Decide each significant loose thing of the source one by one. To keep it, write a row whose `id` is its ref
  (no `on`, no `pos`) with an owner and the reason. To replace it, keep none and add a new row. Anything without a
  row is not built; list it under `removed` with the reason.
- A thing in a home is the household's: give `owner_faction` the household's id. A thing in a shared room is the
  town's (`<place>.town`). A thing in a body's hall (place-design, Who runs it) is the hall household's; its
  members' chest and its officers' things say whose they are by what they are (the council's sealed jars, a warden's
  spare spear), never by a document.
- Gear follows who runs the place: the guards' issue row is chosen by the place's holder (`guard_issue`, above),
  and a body's members wear its own gear where its page gives one (a warden's scale, a council elder's fine robe at
  their wealth band); everyone else wears their own.
- **Goods on show.** What lies on a trader's stall, counter or rack is that trader's own goods, laid as Bethesda
  lays Warmaiden's counter: real items (weapons, armour, ingredients, books, scrolls) from the keeper's own trader
  row, never a display model. A source's look-alikes of gear (a `1stPerson` static, a general store's weapon set or
  armour rack) and any piece of another trade or land on the stall (Elder Scroll racks on a feather stall, food on a
  spell seller's) are taken out (`look delete`), and the keeper's goods laid in their place:
  1. Take each item from the keeper's row; a smith's arms of the marsh's own make (King of the Murkmire's Saxhleel
     arms) are added to the row first where the row lacks them. The loose row names the keeper as `owner_person` and
     the item as it stands on the row, so the stock checks judge it as a ware (no kit's `never`). The place's gear mix
     moves with it: where the place is pinned in `tools/tests/data/stock_six_places_pin.json`, its pin row is
     rewritten from `reach.mix` in the same commit, and `tools/tests/test_stock_ladder.py` passes before it lands.
  2. Check the item is in our game: it has a copy in the world file (`newworld/sources/world_formids.json`,
     `copy:<id>:<plugin>`), and it shows a model (section 7).
  3. Lay it by hand on a stretch of the counter clear of what already stands there, the spot chosen from above as
     `place-dressing` chooses one (Lay each thing as it rests: Seat each thing on the real surface), a blade along
     the counter's length (`look <place> in <room> place <base> x,y,z --kind clutter --why`); then `interiors <place>
     settle --space <room> --ids ...` until a `--dry` pass finds every one "already seated" (`place-dressing`,
     Settle the seats). It lies as its shape rests (`tools.places.rest`), and `look probe <it>` shows `crosses`
     empty.
  4. Give each a loose row in the place's stock source with no position, its id the ref's and `owner_person` the
     keeper, so taking one is stealing; then `python3 -m tools.newworld.refresh` (the tables and the story digest
     made from them) and commit the source, the tables and `story/design/world/` together by path.
  The draft check (15g, `python -m tools.places.displays <place>`) names every display model of gear at a trader's
  stand and every gear item there that is not in that trader's list. Goods lie only where a seller keeps the stall
  in its hours; a stall no one keeps carries nothing and is not placed (`place-design`).
- What lies open in a street is the open tier. A place of band P3 or above shows one to three fine things owned and
  in plain view (a case, a rack, a mantel) at one tier above its open tier, in reach to steal and watched by a person
  or a lock; a source's display of such things stays where it fits that place.

**Food and drink** in a house, a store or on a table are the place's own: by far most of them grown, caught or
gathered in its region (the region's goods, the kit's food), food travelling least; a carried-in food or drink marks a
trader's house, a port or a border family and says so in its `why`. Drink travels further than food, but a few
drinks only are known across the province. Both carry wealth: a labourer's drink in a poor house, a fine one sparingly
and in rich ones. The dishes they are served in follow [room goods](../../../docs/design/room-goods.md). Each is set dressing seated by hand (`place-dressing`, Furnishing a room); never a whole province's
larder in one room.

**Books** are content, not decoration. Each is chosen for the room: what its owner would read or keep for their
trade, faith or story, never a book that fits no one there (a history of the Empire in a reed-cutter's hut). A home
holds one to three common books; a bookseller, a library, a scribe, a temple or a council hall holds many, still one
copy of each unless the work is meant to be widely kept and the place is its home, and even then each copy is placed
differently. Never a whole series outside a bookseller's or a library. A skill book only where its keeper has the
skill (a trainer, or someone whose story gives it), most rooms none, the exceptional room one, and never the same one
in a nearby place. `interiors <place> check` names two copies of one book in a room and more than three in a home.

**Unique and quest things** stay where their story placed them: never a source's unique or another quest's thing in a
room of ours. The split takes them out, section 2: an item whose maker attached a story script (a book that sets a
Skyrim quest stage when read, a letter, a treasure map, a Hearthfire building piece) is significant whatever its
value, so it leaves every room, container and body unless a row authors it back; only the scripts listed in
`scale.json` `split.harmless_scripts` (a sound, a living ingredient's look) stay as dressing. Read the split's list for
`carries its maker's story script` and record each such loose thing under `taken_out` with its reason. A thing of our
own made for the room (a named ledger, a household key) is a new row with its reason, named for the place.

**Traders' lists.** What a seller offers is chosen for the player and for the seller together:

- **Of use to the player.** The large majority of a list, three rows in four or more, is something the player uses:
  worn or wielded, shot, eaten or drunk for its effect, read to learn a spell or a recipe, crafted or brewed with,
  cast, filled, or wanted by a quest or a recipe (the row's `use` says which, where its record type does not show
  it). Plain goods of no use are a small remainder. `python3 -m tools.places.stock.useful <place>` gives each
  seller's share; the stock check fails a seller under it.
- **Fits who the seller is.** The list follows the seller's people, faction, origin and trade: an Argonian mage of
  the order of magic sells its spells, scrolls and reagents; an Imperial merchant in Gideon, Cyrodiilic goods and
  Imperial gear; a Dunmer trader in Archon, Morrowind's trade goods; a Khajiit caravan, Elsweyr's. Where a person's
  trade yields only goods of little use (a potter, a net-mender), the person is given a trade of use that still fits
  them (`place-people`), never a padded list or a useless one.
- **Of our province.** The large majority of goods are authored as Black Marsh's own, by region and place
  (section 4); imports from Morrowind, Cyrodiil and Elsweyr and old relics appear where the seller's origin or the
  place brings them. Things made here come first and in number; carried-in things are rarer, by road distance.
- **What a settlement offers.** A city or town offers armour, light and heavy, at one seller at least, within its
  ceiling and its region's materials, as it offers weapons, food, potions and spells (`place-design` sets which
  building sells what).

A list is fixed: a trader's merchant chest restocks to its own list and nothing else; nothing on it reads the
player's level, so a dear thing is seen early and bought later. The gold is the scale's vanilla figure times the
place's band, so the player cannot sell a dear thing back at once. The open sale reaches the band's tier, never
stopping short of it (`reach.json` `traders.reach`; `python3 -m tools.places.stock.spread <place>`): a camp's T1, a
village's T2, a town's T3, a city's T4, and a capital's T5 at three sellers or more (its smith, a jeweller or fence,
its spell seller or enchanter), a few units of each at the item's own value, so its dearest thing costs thousands.
Those top lines stand beside the band's list value, which budgets the rest, fewer of each tier upward. A capital of
an Argonian people sells its high tiers of Argonian kind: gear of the province's top materials, spells of the
Argonian magic (`magic.json`, tiered as `docs/design/items.md` says), potions of the top grades, alchemy ingredients
and the potion-making apparatus the game has. Services are tiered as goods are: a trainer's cap follows the band (a
village's to Journeyman, a town's to Expert, a capital's to Master), and spell and enchanting sellers stand in
cities. A place also offers its goods by the other ways the province uses, as its record and its quests give them:
owned things on show, locked and guarded stores, a named person carrying a fine thing, a faction's rank rewards, a
quest's reward, and the hoards of the ruins and lairs round it at their own reward band. A line a hall's hearing turns on or off (a `stock` effect in the place's scenes file) is
not written into the row by hand: the build takes an `off` line's count out of the row and puts it, like an `on`
line, in a one-entry list at level 1 under a global the hearing sets, so the trader's row is written as the stall
stands before any hearing.

Price every choice by its **provenance**. Something made here is common. Something carried in counts against the budget at its value times the scale's `cost`, and is stocked at the made-here number times the scale's `count`. The derive's reason gives the distance.

**The exceptional** (a unique, anything of T6) goes in only by story. It needs a row in
`newworld/sources/stock/unique.json` naming the story that puts it there, and the game-wide count stays within
`ledger.caps`.

A reason or note at the tier `OWNER_STATED` is the owner's own words: never change or remove it. The derive keeps
such rows as they stand and lists where it would differ (`owner_kept`); raise a difference with the owner if the facts
argue for it.

Give every row a `why` that names the facts it stands on. Add `cites` where a holder takes them from the record or
the lore.

## 6. Deliver every promise

`python3 -m tools.newworld.stockdb promises <place>` lists each `place_give` row and what delivers it. Loot,
treasure and gold-hoard promises are yours: deliver each with a container or loose thing at the right tier, and a
`deliveries` row naming it. A promise whose spot is not in the place files needs the spot built: never improvise
the spot or its foes. Look for it in the drafted extent and in the database (a place of its own nearby); if it is in
neither, write the delivery `open` with a `why` that says what is missing and what would deliver it (the
drafting pass (`place-story`), the placed people at a fixed level, the container at its tier), and put the choice to the owner:
build the spot, or edit the record. Editing the record is the owner's call. When the owner rules it, change the
record, mark the delivery row `dropped` and name the edit in its `why` (the record's own narrow change is in the skill `place-research`).

**Magic in stock.** Every spell a player can cast has a way to the player, in Skyrim's shape: sold, found or taught by a
quest, never levelled to the player. The table that says which is `newworld/sources/magic/distribution.json`, generated
(never edited) from the spell tomes of the load order, the spells `magic.json` takes (`mods[].lines`), our authored spells
and powers, and the sellers' sheets.
- A spell seller's list is derived: `stock derive` gives each `trader-spells` give the tomes `distribution.json` lists for
  its place and seq, one of each. Never write a seller's tomes by hand.
- A seller is a row of `newworld/sources/magic/sellers.json`: the give's place and seq, `schools` (each school to the
  highest tier sold: Novice, Apprentice, Adept or Expert, never Master), `spells` (names the give's detail names beyond
  the schools, each a spell `magic.json` takes) and `why` (the give's detail). A sheet of a school sells every tome of that
  school up to its tier; Skyrim sells no Master tome at any vendor.
- Adding or changing a seller: edit its row, run `python -m tools.newworld.spell_ways run`, then `check` (it exits 1 listing
  each spell with no way and each name of a sheet outside the set), then `stock derive` for the place and carry the
  seller's rows over narrowly (section 9).
- A Master, or a spell no sheet covers, is found: its site class is in `magic.json` `tomes_found` (a ruin's, a camp's, a
  wreck's), laid as a container or loose row with its reason. Spells the story teaches are `quest` ways.
- Mark and Recall are sold only where `recost.mark_and_recall.sold_by` names the place. A ruin or cave takes Skyrim's own
  disease and poison traps at its tier (`ecology.traps`). Scrolls, soul gems and staves stand at the place's tier.
  Apothecaries and Black-Tongue Brews sell potions and poisons from their kits; a deed's things (`communion.things`) are
  place-story's spots, not stock.

A service promise (a trade, a trainer, a travel stop) is delivered by the person whose `people.jsonl` service names
its seq; the place files give it (the skill `place-npcs`). When the place's people hold the right person but the
place files do not yet give them the service (a rootworm handler at the root landing for a `rootworm-stop`), run `python3 -m tools.places draft people <place>`, which gives a resident's promise to its keeper (the skill `place-people`, section 2). A promised station the files lack is `draft stations <place>`. Only when neither stage can give it, write the
delivery `open`, `by: person`, naming them, with a `why` that says which service at which seq and where they work.

A person's service refers to the place record's promise by its seq and never carries its words; a promise row says a give by its seq too. Reword a give in the record alone: no place file changes, and no place check is owed. A give whose kind or trainer's skill changes, or a hand-copied `detail`, is re-derived in every place by `python -m tools.places.services_match --fix`, which `make land` names when it is owed.

## 7. What stocking never breaks

- A thing a quest names is the quest's: never moved, removed or restocked.
- Ownership is set wherever people live, so stealing is stealing.
- A lock is a fixed level, never one that follows the player.
- An authored container never respawns. Only a trader's merchant chest restocks, and only to its fixed list.
- Every item a row takes (sold, carried, in a container, laid out) shows a model in the menus and on the ground, as
  Skyrim.esm's do: an armour its ground model (MOD2, the `_go`/`gnd` nif), anything else its MODL, the file on the
  NewWorld card, framed whole in the inventory and barter menus. Before a weapon or armour goes in a row, run
  `python -m tools.places.stock.ground <place>`: it reads each item's mesh and lists every item without a model, and
  every one the menus would show as a speck (no inventory marker and every drawn shape turned half round). An armour
  whose maker's record carries only its worn mesh is given the maker's own ground mesh (a `_go` nif of the same
  armour, the same texture) in `newworld/sources/own/ground_models.json`; a speck is given Bethesda's iron sword's
  marker in `newworld/sources/own/still_models.json` "inv" (a copy made on the machine, never committed); an item
  neither cures is taken out of every row, the trader's list included.
- No levelled list anywhere but a hearing's one-entry lists at level 1, and no never material (decision 0006), judged on our material.

## 8. Load, check and iterate

`scale.json`, the stock tables and the stock plan's code are inputs of every place's build: a change to any of them
makes every place's built check stand for nothing until it is made again (`tooling/check_my_place.sh <place>` for
each place, before the change lands; `make land` refuses it otherwise). A minimum only a check reads (how far a
place's goods reach, `reach.json`) lives in a file the build never reads, so changing it makes nothing stale.

1. `python3 -m tools.newworld.stockdb items` (adds every item you named to the catalogue), then
   `python3 -m tools.newworld.refresh` (the tables, the story digest and the story explorer, in order). A load error reports the row and the
   column: fix the source, never the table.
2. `python3 -m tools.newworld.stockdb promises <place>`: nothing open. `python -m tools.places stock reach
   <place>`: no row flagged; `stock mix <place>`: each share as expected or explained.
3. Build and check the place (`python3 -m tools.places build <place>`, `check <place>`). Its `stock` check passes
   only when every significant thing traces to a row, every row is built, owners and locks are set, every keyed lock's key is with its holder, nothing respawns
   but a merchant chest, and each holder is within its budget and band. Its `promises` check passes only when no
   promise is open.
4. `python3 -m tools.places stock report <place>` prints the place in numbers and its ten most valuable things. Read
   them against vanilla's yields: a house's gold, a strongbox's, a trader's list value. If a number is far from them,
   either the facts explain it or the row is wrong.
5. Commit the sources and the tables the load rewrote (`newworld/story/data/db/`) by path
   (`tooling/lane_commit.sh`), with the place's counts in the message.

## 9. Change a stocked place narrowly

The stock source is derived whole once. After that, change only the rows a change touches and leave every other
row as it stands.

- A person is recast, their trade or band changes, or what they are said to sell changes (a give, their trade's
  words, their talk): rewrite that person's `possessions` row, their household's store if they head it, and their
  `traders` row if they trade, so the list holds what the words now say.
- A fact of the place changes (its wealth, its reward band, a promise): rewrite the rows whose reason names that
  fact.
- The owner changed contents in the studio: those rows are the owner's and stand as finalised.

Run `stock derive` to a scratch path to see what the facts give, and carry over only the rows you are
changing; never write a fresh derive over the stock source. Then run section 8 again.
