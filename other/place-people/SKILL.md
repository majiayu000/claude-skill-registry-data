---
name: place-people
description: Give every person of one drafted place of the new world a light identity - a name, a household and a place in it, a trade, a wealth band and a line or two of backstory, each grounded in the place record and the lore - as rows of the place's people source. Use after the place is drafted (place-system) and before place-stock, and again for the one person a recast or a changed promise touches.
---

# Light identities for a place's people

You decide who each placed person is. The drafter decided where they sleep, work and walk. That stays in the
place files. Everything you write goes into the place's people source, `newworld/sources/people/<place_id>.json`,
one row per person of `newworld/places/<place_id>/people.jsonl` under the same id. A light identity holds no
dialogue and no fixed level, and a sheet of who they are to talk to (step 5b); the story casts
the rest later, and may recast anyone. People the records make always hostile (the place's `place_danger`
disposition is `hostile`, and no faction turns them friendly) are never talked to, so they get no sheet for talk. The file's shape
and tables are in `docs/design/place-studio.md` (Stock: the people source). Where this step sits in the work on a
place is in the skill `place-system`.

## Inputs

- The drafted people, `newworld/places/<place_id>/people.jsonl`: each person's `id`, `role`, `shift` (guards),
  `home`, `household` (`{id, relation}`, where the drafter made one), `services` (the promises they deliver) and
  `base_from`.
- The place's demographics: `python -m tools.places demographics <place_id>`, the record's `demographics`: how many
  of its people are of each race and why each outsider people lives there (written by `place-research`).
- The actor each person is built on: the row of `base_from` in the source bundle's `npcs.jsonl`
  (`out/places/bundles/src.<source_id>/`). It gives body, kit and behaviour; its race and sex follow the cast below.
- The place record's `idea`, `conflict` and `arrival` notes (`place-plan`). A person is made to fit them, and the
  conflict and arrival are rewritten to name the people once they exist.
- The place record: `db.open("newworld")`, tables `place` (kind, culture, population, held by), `place_note` (read
  `people`, `economy`, `present`, `faith`, `look`, `dangers`, `hooks`) and `place_give` (its promises, by `seq`).
- The place's wealth: `python3 -m tools.newworld.wealth show <place_id>` (band P1 to P5).
- The person bands W1 to W5: `person_wealth_bands` in `newworld/sources/stock/scale.json`; each band's `about` says
  what a person of it owns.
- The lore (decision 0032): `story/lore/` (its `README.md` routes you), the place's culture and region rows, and
  the extrapolation in `story/lore/extrapolation/`.
- The naming rules: `story/design/quests/35-cast.md` section 54 and `story/design/quests/86-never-reuse-names.md`.
- Every name already given: the `name` of every person in `newworld/sources/people/*.json`, of every person of
  the story's roster (`db.open()`, table `npc`, kind `person`) and of every BM&V talker (table `talker`).
- The lookups, `newworld/sources/people/lookups.json`: the ids a row may use for `race`, `role`, a household role,
  a relation and the place's guard body. A row uses an id only after the lookup has it.
- The story's people at the place: each `placements` row of kind `person` anchored `{place: <place_id>}` in the
  quest records, `newworld/story/quests/<line>/*.yaml` (its `ref`, `name`, and the `need` and `room` of its anchor),
  with what the record's stages, cast and lines say of them.

## How many people the place holds

The place's number is its record's population, and that is the number Skyrim puts in a place of its kind (the rule
table in `tools/places/populations.py`, measured in docs/research/skyrim/people-in-places.md section 2). The quest
people placed there at the start count in it. Run `python -m tools.places populations <place_id>`: it prints the
place's count, its people per interior, how many are outdoors by day and the faults against its kind, and lists
every person in the order they stay. The build's `population` check holds the same three rules: the count within the
kind's ceiling, at most four people per interior, and no more outdoors by day than the kind allows (at most 3 at a
small working place or a hostile camp, under half in a settlement). Most people are indoors: give the rest work and
wander stops inside their own building.

Who stays when there are more drafted people than the number: anyone a quest, a story line, another person's line or
a place record names; the service givers a player needs (a trader, an innkeeper, a smith, a travel operator, one
guard for the law); then one person per household. Who goes first: people of no household of their own, second
guards, a second person of the same trade, then household members with the fewest mentions. Nobody is added to
reach a number. A person who goes takes their row, bed, routine, talk file, stock rows and promise rows with them.

In a camp whose people attack on sight, build it as Skyrim builds a bandit camp: every member is Very Aggressive with
Skyrim's aggro radius (warn at 2048, warn and attack at 1024, attack at 512) so they challenge a stranger at range, the
weaker ones (a tally-keeper, an old shrine-keeper) armed at the lowest tier with what the camp's stock gives them; only
a caged prisoner, a quest person, is Unaggressive and Cowardly, helps nobody and reports no crime.

## The story's people come first

A person a quest record places at the place is that place's person in that role: one person, never two. Before
anything else, match each to the drafted person the record describes: the role the record gives them (the cook, the
gang-master, the tree-minder) and where its `need` stands them. That person's row takes from the record:

- `cast`: the placement's `ref`;
- `name`: the record's name, as it is (it is no clash: the check accepts the name on the row that casts it, and on
  no other);
- the trade, household and backstory built round what the record says of them, never contradicting it;
- where they stand: the drafted work stop is where the record's `need` puts them. Where it is not, set the role's
  spot with `draft.roles` (`{<role>: {space, pos}}`, the skill `place-npcs`) and run `draft people` again.

A person the record places here whom the drafted people lack (a prisoner in a hold, a visitor) is the quest's to
place, and gets no row here. Every other person is invented below.

## Members of who runs it

The design's call on who runs the place (`place-design`, Who runs it; `runner.json`) says which bodies show members
here and how many: a seat's leaders and its senior and middle-ranking people, a branch's head and members, a
town's elder and those who act for the elders; a place nobody runs, or one whose feel is its people's culture, has
none. Cast them after the story's people and before anyone else:

- **The state and the order.** Each person the place's `the_state` entries name (place-design, The state here) is
  cast as the entry gives them: for the Xeech-Leel their job as their trade, for the Toh-Reel-Ka their cover as
  their trade and household, with `factions` naming the body and the rank the entry gives; the cover stands up as
  any neighbour's does, and nothing in their row a player can learn gives the order away.
- **Who.** Each office the call gives is a person of the body, in its hall's household (the household's
  `home_space` is the hall the design gives it). Fill it first from the place's existing people whose trade and
  household already fit (a warden of the council's house is already the council's), then by recasting an
  unremarkable resident into the office (no quest, story or other person's line names them; Change a person
  narrowly, below), moving their household only as `place-design` step 6 allows; a new person only where neither
  serves, inside the population (How many people the place holds). A quest's person is never recast.
- **Rank.** The row's `factions`: `[{"faction": "<the body's name as the influences write it>", "rank": n}]`, the
  rank the body's own page or lore gives (its leader highest); a body whose ranks are not written down gets them
  written in its lore page first, by extrapolation, as few as it needs.
- **Trade and backstory.** The office in Black Marsh's own words: an elder who sits on the council, an envoy to the
  tribes, a warden-captain, a speaker at the Root Talk; never a clerk, a keeper of rolls, a tally or a count (the
  owner's bar, "not a bureaucratic place"). The backstory says how they came to it and why they are here, true to
  the body's lore.
- **Stance.** Where the call shows people speaking of who runs the place, every talker has a sheet `runner` (step 5b): how they stand toward whoever runs the
  place and why. A member's comes from their rank and what the body asks of them; anyone else's from their own
  faction, backstory, trade, wealth and lot, as the body's lore says its friends and critics see it (the
  Xeech-Leel: real in the north and the interior, thin on the coasts; that they kept the old party's wardens is the
  first thing their critics say). A place's people differ in it: proud, loyal, indifferent, grudging, wary,
  scornful, each for a reason of their own.

`python -m tools.places runner <place>` counts each body's members against the call.

## Cast the people to the place's demographics

The place's `demographics` decide how many of its people are of each race; its households and its reasons decide who
they are. A place whose record has none goes back to `place-research` first (the draft check fails until it has one).

1. Give each person a race and a sex as the households are laid out (section 1): the counts say how many of each race,
   the `why` says who they are. A Dunmer trading house is one household of Dunmer, not three lone Dunmer; a quartermaster
   lives where the fort's people do; a sailor who came on a bay-boat and stayed lives in the Argonian household he
   married into, and a mixed household reads as one family. A person a quest record places here keeps the race and sex
   the record gives. Sexes run about even across the place, as Skyrim's places do, with each household's ties agreeing.
2. Write `race` and `sex` on each row, then run `draft people <place_id>` again: each person whose base is not of the
   race and sex cast is built again on a usable actor of that race and sex from the place's pool, the least used first.
   The pool is the source's own actors, or the actors of the sources `draft.people_from` names (list the place's own
   source first there to keep its people). Where the pool has no actor of a race and sex, the draft refuses with the
   command that finds one: `python -m tools.places demographics actors <race> <sex>` lists the usable actors of every
   source bundle, the least used across our places first; add its source to `draft.people_from` and run again. A Nord
   actor serves only a person cast as a Nord.
3. Each person who is not Argonian has a backstory (section 5) that says why they live here, drawn from the place's
   reasoning and their household (the trading house's founding, the licence that admits them, the voyage they left),
   citing `place_note:<place_id>/people` and the record.
4. `python -m tools.places demographics <place_id>` shows the plan against the people as cast. The draft check fails a
   race cast more than a whole person off its count scaled to the people cast, unless the record's
   `demographics.strays` says why for that race (a quest's sailor, a house shut this year).

## 1. Lay out the households

1. Write one `households` row for each roof that people sleep under: `{id, home_space, name: null}`. A home's id
   is the one the drafter gave its people (`<place_id>.household.<home space>`). The inn's keeper heads a household
   of the inn. The guards who sleep in their camp or barracks are one household of it (`home_space` the space
   their beds are in), headed by the one who leads them.
2. Give every person `household: {id, role}`. The members of a household share one `home` in `people.jsonl`, and a household has one `head`, never two and never none.
   - A person the drafter made `head` or `partner` keeps that role.
   - A person the drafter made `kin` takes the tie that fits the household you are building: `grown child`,
     `elder`, `sibling`, `cousin`, `child`, or `kin` when the degree is left unsaid.
   - A guard who sleeps in a family's home is its `lodger`. A guard of the camp's household is `levy`.
3. Make each household a family that reads as one: at most three generations, the elder a parent of the head or
   the partner, ties that agree with each person's sex. Record every tie a backstory states as a `relations` row
   (`{to, kind}`) on the person it is said of, so that the tie is a fact of the database.
4. Tie the households to each other, as the record's conflict says: friends, rivals, a debt (`owes`), a
   master and apprentice (`works-for`), each a `relations` row on the person it is said of, with a `relationships`
   note on each side that says why in a full sentence. In a town or city at least one person in five holds a tie that
   is not kin, and ties of every kind number at least one person in five (Skyrim's settlements: 0.21 to 1.4
   relationships a person, 0.10 to 0.42 not of kin; `python -m tools.places character` checks it). Give at least two people of a place of
   eight or more a `news` note: what they tell as local news, theirs alone there, one item a sentence. A quest's cast is tied only as its record allows.

## 2. Give each person a trade

Copy `role` from `people.jsonl` unchanged. The `trade` is what the person does, in the place's own words.

- **A service person**: the trade is the promise they deliver, in the words of its `place_give` detail, with every
  further promise they keep (a trainer who is also the apothecary: "sap and herb seller; teaches alchemy").
- **A seller or teacher of magic**: the trade names the schools and highest tier of their sheet, from the `place_give`
  detail and the place's row in `newworld/sources/magic/magic.json` (`sellers`, `trainers`; a `culture:<id>` row
  goes to the fitting person of the first place of that culture drafted). A tree's minder named in its `communion`
  row is that person ("tree-minder; gives the Hist's communion"). The backstory may name what of magic the culture's
  `people_cast` says its people use in that trade (a healer's Fast Healing, a guard's Lightning Bolt).
- **A guard**: the place's guard body and the watch, from `shift`: "the city levy, night watch". The leader's
  trade says they lead. The guard body is the place's own name for its watch, read from the record's `held_by` and
  `people` note ("a tribal levy keeps the guard" is `levy`). Write it once as the source's `guard_body`, one of the
  lookups' `guard_body` ids; every guard's trade names it.
- **A resident who keeps a promise** (a rootworm stop's handler, a follower): the drafter gives such a promise to
  the resident whose trade says the most of the promise's kind and detail. Choose who keeps it by writing their
  trade in the promise's words ("rootworm handler at the root landing").
- **Every other resident**: a trade the place's record supports. Start from the `economy` note (what the place
  makes, trades and needs), then `people`, `present`, `faith` and `look`, then the culture and the region's lore.
  The goods named in the economy note take the most hands. A household's trades hang together, as kin work
  together: a smith's partner tans, their child is the apprentice. An elder keeps the lighter work of an old
  trade. No trade is held by more than two people of the place unless the economy note makes it the place's
  living.
- A trade never rests on a mechanic or a theme the place record may not use (the skill `place-research` holds
  both rules).
- A seller's trade gives the player goods of use (`place-stock`, Traders' lists): where a trade yields only goods of
  little use (a potter, a net-mender), give the person a nearby trade of use that still fits them and the economy
  note (the potter who also fires the alchemist's flasks and sells reagents).
- A trade is worked where its building is: the smith in the smithy, the apothecary at her own counter, the healer in
  the hall. Give a building's trade to the household that lives in it or beside it, so every enterable building has
  someone in it by day; where the trade and the building part, the work stop moves (`place-npcs`, Indoors by
  kind of place, holds the shares by kind of place).

## 3. Set each wealth band

Read the band's `about` in the scale and choose the one that describes the person. The place's own band bounds it.

- Most people of a place sit one or two bands under the place's number: in a P4 city, W2 and W3.
- W2: labour and gathering (porters, carriers, gatherers, the rank and file of the guard), and dependants.
- W3: a skilled trade, the head and partner of an ordinary household, the guard's leader.
- A trader or other service person reaches the place's number where their trade is the place's wealth (a P4
  city's market trader, smith and apothecary are W4). Those who serve travellers for a fare or a bed stay W3.
- W5 only for a person the record's `people` or `hooks` note names as rich or ruling.
- W1 only with the reason in the backstory (a debtor working off what is owed).
- Within a household no member's band is above its head's.

## 4. Name each person

1. Read every name already given (Inputs) first. A name is used once in the whole new world. A person the story
   casts keeps the record's name (above); every other name is new.
2. Choose the form by who carries it (35-cast section 54):
   - Jel, untranslated, for the marsh-born and anyone whose life faces inward: one word or two joined by a
     hyphen, built from the sounds of the Jel names in the lore and equal to none of them.
   - A translated name (Verb-the-Noun, "Poles-Upriver") for those whose work faces outsiders: boatmen, traders,
     innkeepers. At most a third of the place carries this form.
   - A nickname for the notorious (a guard, a sailor, a criminal), earned by something the backstory can say.
   - A chosen name for someone who has remade themselves.
   - For a person of another people, a name by their own province's conventions.
3. An image (water, reed, root, stone, shadow, sky, boat, blade, eye, hand) appears in one name of the place at
   most.
4. No canon name, no name the lore files carry, no name on the never-reuse list, no name another place, the
   story's roster or a quest record gives (but the one a quest record gives the person the row casts), no name of a talker of BM&V (Black Marsh & Valenwood, the source mod),
   and nothing Nordic (decision 0006).
5. Every person gets a name, and the game shows it, but for the owner's short list: guards. In a town or city a
   guard is shown as "<Place> Guard", as Skyrim shows "Whiterun Guard". At a camp, an outpost or anything smaller,
   a guard is shown by who they are, as Skyrim shows "Bandit" or "Forsworn": the source's `guard_name` gives it from
   the place record ("Unbound Guard" at Karsh-Naal Camp, a weir's "Weir-Watcher"); a town's watch with a name of its
   own sets it too. A guard who leads the watch says so in the trade and keeps the
   name, as does anyone a quest casts. Nobody else is shown by a generic name: a kind joins the list (a rule of the
   lookups' `generic_people`) only with the owner's words for it. The rule is `identities.shown_name`; the place
   build writes the shown name, and the short name the game shows in subtitles and talk only where it ends that
   name (a title before it), else none, so a source person's short name never speaks for ours (the place check's
   people rows fail a short name that is not part of the name); `tools/tests/test_generic_names.py` fails anyone
   else shown generically.

## 5. Write each backstory

One note per person with `aspect: backstory`: one or two sentences, plain, in the present tense.

- Say what the person does and one thing particular to them: a tie to someone in the place, where they came from,
  what they did before, a habit.
- Draw the particular from this place's notes and the lore. A backstory may invent a motive, a habit or a tie.
  It never invents a fact about the world that the record or the lore does not hold.
- It may touch one of the record's hooks from where the person stands. It never resolves one.
- No sentence is shared between two people with only the names changed.
- **A tie to another place is recorded at once.** When a person works, guards, trades, travels or has kin at
  another place, owes or is wanted there, or speaks of a thing that stands there, the tie is a row of
  `newworld/sources/ties/ties.jsonl` the same hour: who, both places, what the records say, what each place must
  author, design and build for it when it is drafted (a post and a bedroll, a person away on set days, a buyer, a
  line of talk), the design questions left with the reason each waits, and the keys that say it. The one row is
  gathered into both places' promise lists. Where the person's words speak of a place with no tie to it (a buyer
  "from Stormhold" at the home market), a row of `not_ties.jsonl` says why. `python -m tools.places ties --check`
  reads 0 faults; it lists every person whose words speak of another place with neither.
- `cites` lists every source the note draws on, at least one: a repo path (`story/lore/topics/material-culture.md`)
  or a database row (`place_note:<place>/<aspect>`, `place_give:<place>/<seq>`, `culture:<id>`, `region:<id>`).
- The note's `tier` (its statement tier: how far the statement rests on canon) is `AGENT_INVENTED`, or `EXTRAPOLATED` where the cited lore gives the reasoning.

## 5b. Give each person a sheet

One `personality` row per person, the one source every brief of theirs reads (talk and quest lines alike), holding
the kinds of difference Morrowind's people show: `{"situation", "attitude", "cares", "register", "why"}`
(`tools/argonia_world/personality.py`).

- `situation`: what is going on with them here and now, true of the place record, their trade, their household and
  the quests' state.
- `attitude` to a stranger: `warm`, `civil`, `curt`, `hostile` or `grand`. Most are civil, some warm, some curt, a
  few hostile or grand. A quest persona's `voice` (warm, sour, tired) is kept.
- `cares`: what they know and care about through their trade, their people or their trouble.
- `register`: `plain`, `careful`, `brisk`, `arch`, `salesman` or `official`. Most are plain.
- `why`: how the sheet follows from their trade, age, standing and backstory.
- `runner` (every talker of a place whose call shows talk of its runner): how they stand toward whoever runs the place, and why (Members of
  who runs it, Stance).

Over a place of eight or more, at least two in five are civil and at least half plain. No trait scales, habits of
speech or pet subjects. `python3 -m tools.argonia_world.personality check --place <place_id>` reads 0 faults;
`table` prints the sheets.

## 6. Complete each row

The source holds `{place_id, about, guard_body, households, people}`; each person's row is
`{id, name, sex, race, culture_id, household: {id, role}, role, trade, wealth, level: null, status: "alive",
tier: "AGENT_INVENTED", notes: [...], relations: [...], factions: [...], personality: {...}}` (`factions` only on
a member of a body with a hand in the place), and `cast` on the row of a person a quest record places
here. `sex` and `race` are the cast's (above), and the built-on actor follows them. `culture_id` is
the place's culture unless the backstory makes the person an outsider. `level` stays null.

A name, note or reason at the tier `OWNER_STATED` is the owner's own words, written in the studio. Never change or
remove it. Build the rest of the person round it.

## Face and body

People of one place look like different people, as a Skyrim village's do:

- No two people of a place look alike, guards included. Every person with a row in the people source gets a face of
  their own (`looks.py` `person_look`: crest or horns, eyes, skin tone, markings, the eighteen face morphs, nose, eyes
  and mouth, weight and height, inside what the race's own people span), baked by the Creation Kit at the build. The
  place's faces are drawn together (`place_looks`): a face that reads like one already given at walking distance (the
  same crest, skin and markings, whatever its shape) is drawn again, and `faces` fails a pair that still does
  (`near_face`). The body is drawn with the face: weight follows the trade and wealth (heavy work heavier, light work
  slighter, `build_bias`), height varies within 0.95 to 1.05, and the body's tone is the face's own skin-tone preset
  (the record's texture lighting is set from it), so head and body never part at the neck; the distance counts
  height and build too. A row's `look` pins any choice by hand. The source person gives only body, kit and behaviour data,
  never the face. Each person is also built
  on a source person of their own, a townsperson of the held sources (never a creature on a person's race, such as
  King of the Murkmire's Bog Blight or a Naga, nor a base that attacks on sight: `draft/people.py` `usable`): one source person serves one person of a place, while the held sources of that
  race, sex and kind last; past that (a city), the least-used source, never the same one for two people of one
  household or one spot. A person whose source changes needs their face baked again (the build's FaceGen job on the
  play machine, laid by the final deploy).
## Voice and the shared lines they speak

People of one place sound like different people. A voice type is a person's barks as well as their voice: Skyrim's
shared lines (greetings in passing, idles, combat and crime calls) belong to the voice type, so the voices dealt
here are what a place's people say to a passer-by.

- Every person's voice is dealt across the place by `tools/places/voices.py`, from vanilla voice types that carry the
  full set of shared lines and read as neutral; the build writes it (`voice_type`). For an Argonian:
  - each row first gets an age band (`python -m tools.places.voices age <place>` writes `age_band` and
    `age_band_why`): a child of the household is a child; a grandparent, the household's elder or a backstory that
    gives long years is old; a grown child or a row that says young, apprentice or new is young; a head, partner or
    levy is grown; where nothing says, the row is flagged and left without a band (read as grown) until its
    backstory or household says;
  - the plain voices carry the bulk: the native voice, EvenToned, Commoner and YoungEager for the young and grown,
    the two Old types for the old, Child for a child, Soldier for a guard and Commander for a captain;
  - a marked voice only where the row gives its reason, and at most 6% of a place's Argonians of a sex each:
    Shrill for a quarrelsome note, a rival tie or a trade that shouts (a hawker, a boss), Sultry for a singer, server
    or innkeeper, Condescending for the wealthy and officials, Brute and Orc for heavy work or a guard, SlyCynical for
    a smuggler or broker, Coward for the timid or a beggar, Drunk for an inn's regular;
  - about a third of a place's Argonians of a sex speak with the native Argonian voice, one per household first; in a
    place of eight or fewer each voice is heard once;
  - the rest go to the least-used allowed type their household lacks, in an order seeded by place and person, so a
    rebuild deals the same;
  - never on an Argonian: the Nord types, MaleGuard, the Khajiit types, ElfHaughty, Bandit, Forsworn, Unique, Accented
    or Dark Elf types, or any mod's voices (King of the Murkmire's terms forbid its voices).
  Other races draw on their own race's vanilla voices the same way (a Dunmer: MaleDarkElf, the two Dragonborn Dunmer
  voices, MaleEvenToned). A row's own `voice` and an innkeeper's rent list stand. The draft check fails a place where
  one voice serves more than 35% of its Argonians of a sex (four or more) or a household of three shares one voice;
  `check people` fails a built person with no voice.
- Skyrim's lines written for a kind of person or place (a faction, a race, a hold, a location) reach ours only where
  that kind is kept as ours (a trade's, a bandit's, a race's own lines: `tools/ArgoniaPlugin/vanilla_talk_accepted.json`);
  every other such line reaching a person of ours is a leak, and questcheck's vanilla-talk check
  (`ArgoniaPlugin vanillatalk`) fails it. A voice is chosen from those that carry the full shared set, so no person is
  silent in passing.

## 7. Check, review and hand on

1. `python3 -m tools.newworld.refresh` loads the source into the database and brings the story digest and explorer level. A load error is mended in the source, never in the table.
2. `python3 -m tools.places identities check <place_id>` shows 0 problems. It proves a row for every placed person
   and a person for every row, roles equal to `people.jsonl`'s, names unique in the new world (every other place's
   people source, the story's roster, BM&V's talkers) and by the naming rules, one roof and one head for each
   household, the drafter's head and partner kept, every guard's trade naming the place's guard body, one or two
   sentences of backstory, every cite existing, and the story's people as one: a row's `cast` names a person a
   quest record places here, under the record's name, on one row only, and a name a quest record gives is carried
   only by the row that casts it.
3. Text review (the skill `text-review`) of the people source: each backstory and note is written to the writing
   rules (owner-bar "Writing" and style-core) and passes the linter with `--race argonian` before it is saved; then a
   cheap `reader` agent, never the writer, reads every sentence against those rules, and the writer rewrites each
   flagged note whole, facts unchanged. Run the check again afterwards.
4. `python3 -m tools.places draft people <place_id>` writes each name onto the person's placement row, re-reads
   each person's services from the record's promises and gives each resident's promise to its keeper. Read its counts, then run `python3 -m tools.places draft check <place_id>`.
5. Commit the people source, the tables the load rewrote (`newworld/story/data/db/`) and `people.jsonl` by path (`tooling/lane_commit.sh`), with the place's
   counts in the message. The place is ready for the skill `place-stock`.

## Change a person narrowly

When the story recasts someone, a promise of the record changes or the owner's note asks for it, change that
person's row and the rows it forces (a household role, a relation, a name another backstory mentions). Leave
every other row as it stands. Then run section 7 again, and stock the changed person again with the skill
`place-stock`.
