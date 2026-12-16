---
name: dialogue-write
description: Write topic dialogue in Morrowind's voice, built as Skyrim topics, for one Argonia NPC of any race from a generated speaker brief, using matched Morrowind lines as the model. Use when authoring greetings, topic answers, quest lines or journal text for a person.
---

# Writing dialogue for one person

In the quest path ([quest-system](../quest-system/SKILL.md)) this comes after quest-write's briefs and the designed quest's paper playtest, and before text-review, the intent check (section 6) and quest-build. The written lines are checked against their intents (section 6), not played; the built quest is played in quest-playtest moment 2.

The goal: lines that read as if they were Morrowind's, about our people
and places in the new world; the lines become records made by the generic builder. Bans are in `bans.yaml`, voice evidence in
`voices.md`, deliberate echoes in `echoes.yaml`.

## 1. The brief

The writer works only from a brief built from a record:

- **Quest topics and journal text:** `../quest-write/brief.py <quest id> OUT_DIR` builds one brief per person,
  one per quest person with no topic of their own (their "Who are you?" reply in `quest_people.json`) and one
  journal brief, from the quest record's rows.
- **A place's talk:** `python3 -m tools.argonia_world.talk_place brief --place <place id> --person <person id>
  --out BRIEF.md` (the talk-write skill), for a person of a drafted place of the new world.
- **Place topics** (the person's topics in the place record: the place, its work, people, danger,
  directions, rumours, their role): `python3 .claude/skills/dialogue-write/place_brief.py --person <npc id>
  --out BRIEF.md`. It reads only the story data (`story/data`, through `tools/argonia_world/db.py`): the person's `npc` row, the `stance` rows
  and the culture sheets they chain, the place's `fact` rows and people (`place_person`) and
  the `topic` rows, and says when the talk can happen (a hostile place's flips).

A brief contains: what the player can see (race, sex, look, outfit); what they cannot (role, services,
factions, wants, fears); the person's sheet (situation, attitude, cares, register; section 2); the voice card and the stance voice (chatter, contraction rate, address term, quirk,
never-mentions); the culture chain; the others the player may be sent to; the things lines may name, by id;
and per topic the intent or opinion, the facts it may state and hide, the speaker's knowledge, the links it
grants, and what the player already knows.

**Where the speaker stands.** Once the quest's people are placed in the built plugin, each quest brief carries the
speaker's **Surroundings** (`python3 -m tools.argonia_world.surroundings <ref or id>`, from the forms read back into
`out/questform-read`): the place, the ground underfoot, the water, the built things near by what they read as with
a direction and a word for how far, the doors, who stands near and whether they move, and what the game does not
do there (no tides, no seasons, no called weather, no fire without a fire object). Each fact is marked fixed or
moving. A line describes only what the sheet contains, says someone works at only what the sheet shows them doing, and
places a thing only by fixed things ("by the stone tower's door"); "next to us" and "here beside me" move with the speaker, who wanders with their routine.

The imported written lines (`dialogue_line` rows) are reference only and never models; the
facts (`fact`), topics (`topic`), glossary (`glossary_term`) and culture sheets are the source. Read them only
through the database (`python3 -m tools.argonia_world.db query "SELECT ..."`).

**One teller per fact in one place and stretch of play.** The player hears everyone in a window one after another:
a quest stage at its place (every quest topic live at that stage, every quest person whose stage window covers it,
the talkers of that place) or a place (all its talkers). `tools/argonia_world/echoes.py` builds the quest
windows from the data and `tools/argonia_world/talk_place.py` a place's, and every brief generator gives each fact of a window to one owner: the speaker of the first
topic that states it, in the order the player meets them (the quest record's topic order; quest people; talkers).
The brief's **Already said near you** lists who else speaks in the person's windows, what they answer and which
facts they own; a fact this person shares with an owner is listed under **Facts you leave to their owner** (in a
quest brief, under the topic as "Said by its owner near you"; in a talk brief, under **Facts you leave to their
holder**). The writer says what only this person would say (their work, their stake, what they saw), never tells
an owner's fact and never reuses a neighbour's wording. A person points to the owner ("Wuleen-Sei has the count")
only where a player would otherwise be stuck, and never as the same closing other people use.

**A person answers only what they have something to say on.** Greetings and `self` are everyone's; any other topic
is answered by a person only when their work, stake or sight gives them something of their own on it. Everyone
else gives the place's shared answer: one short entry per topic in the place's `_place.tsv`, said by anyone of the
place who has none of their own. A quarrel is told from each side by the people in it, each from where they stand,
never three times the same way.

**Lines set up the action.** A quest brief lists what the player does at each topic's stages (the skill
uses); the lines give what the player needs to do it: who, where, when, what danger, what they will need
(a light for the dive, the guard's hours, the lock's owner), never how the designer expects it solved.

**The writer adds no facts.** A line that needs one not in the brief is not written: the writer asks for the
fact, the quest writer adds it to the record, and the brief is rebuilt.

## 2. Speaker and listener

**Who a person is.** Morrowind's people differ the way people do, not by devices. Every person of a place has a
sheet in the place's people source (`personality`, read through `tools/argonia_world/personality.py`); a person only a
quest places has it as their cast `persona`'s `personality`, the same keys (`personality check --quest <code>`). The brief
prints it:

- **situation:** what is going on with them here and now, true of the place, their trade, household and the quests'
  state. It colours their greeting and their own topics, as a greeting in Morrowind changes with what is happening
  to the person.
- **attitude:** to a stranger and, through the friend greeting, to someone they know: warm, civil, curt, hostile
  or grand. Most are civil and plain; some warm, some curt; a few hostile or grand.
- **cares:** what they know and care about through their trade, their people or their trouble; their own topics
  say it.
- **ties:** named others of the place (kin, a rival, a creditor, a friend, someone they would send you to or warn
  you off), true to the people source and households and known from both ends, so the place reads as people who know
  one another: where one speaks of another, the other's lines can answer it.
- **plan:** a plan or a complaint, where the place record gives one.
- **register:** plain, careful, brisk, arch, salesman or official. Most are plain. It sets where their replies sit
  inside each kind's length (brisk toward the short end, careful, official and arch toward the long).

A person is made of the keys above and of their trade's or faction's own words, which are what recurs in their lines: a person who steers talk back to one subject or repeats a phrase reads as a gimmick, and Morrowind's people do neither. An idiom of a race belongs to the race card (`voices.md`) and is shared by its people.
People of one place may give the place's own answer to a place topic in much the same terms where the one-teller
rule allows; the person shows in their greeting, their own topics and their attitude.

**Length by kind.** A reply's length follows its kind (`voices.md`, "Length by kind"), each kind at its own length with room to say its whole: a greeting is a short hello coloured by the person's situation and attitude, with their name and trade left for `self`; a topic answer commonly 20 to 70 words; directions and rumours longer still.
A line is full, readable sentences that a stranger follows with only the line before it: who does what, for whom, why and what comes of it. Never pack several facts into one clause: each fact gets its own clause or sentence, which makes the line longer. An explanation takes as many sentences as its steps need. A term an outsider would not know is explained as section 4 says ("A person's first topic reply"). No extra closing sentence restates or decorates what was just said (B29: a tag by negation such as "and no other way", a moral, an echo of the point).

**An answer is shown a response at a time.** The lengths above are an answer's total. The game shows it as
Skyrim does, one response at a time, a line or two on screen. The builder makes the responses, so the writer writes whole sentences and never shortens one for the screen: it packs short sentences into a response while it stays within 120 characters, and splits a sentence over 150 characters across responses at a word boundary, a comma or dash first. So a quest line is written as plain sentences and left to the builder to break; a place's talk row (`<topic>\t<text>`, rows of one topic in order) is a response of its own, which
the builder cuts further as above and never joins to the next row. A Morrowind-size answer comes out as two
to four responses.

**A quest greeting that leads** (quest-write rule 8 says who leads). Where a quest's person takes the initiative, their greeting at that stage is their opening: they know who the player is and say what they want, ending where the player's next prompt (already in the record) answers them, which leaves what that answer says to the answer. A giver who only waits has a greeting before the quest starts that carries the hook, stated unasked; the topic that opens the exchange at stage 0 carries the exchange.

**Greetings.** Each person has two or three greetings for each standing, each its own row of `talk.greet-stranger`
or `talk.greet-friend` (the standing is the relationship rank, which a quest does not raise: a person the player
has dealt with in a quest greets by that quest's stage-gated greetings, quest-write section 4, never by the stranger's
row); the game picks one of a person's greetings at random each time, as Skyrim's are. A greeting carries the person's situation, attitude or a tie (a waiting giver's greeting also states the hook); their name and trade come in their first topic reply, `talk.self`. The builder makes the rows of one topic one INFO with a response per row, cut as above
(`QuestForm.Pieces`); `personality lengths` fails a sentence too long to stand alone.

Checks: `python3 -m tools.argonia_world.personality lengths --place P` flags a kind whose answers sit wholly under
Morrowind's and fails a sentence too long for one response; `python3 -m tools.argonia_world.personality gimmicks --place P` fails a two-word opening or closing in
two of a speaker's replies beyond the greetings, or a three-word phrase (not a name) in three. Two replies that open alike are varied by what the person would lead with in each; a synonym does not vary them. No check scores a
speaker on how recognisable they are from a few lines. The reader pass reads all of a place's talk in the order a
player meets it (and later several places together) and answers, with examples: does everyone sound the same, in
length, rhythm or way of answering? Does anyone read as a gimmick or a caricature?

**Listener variants.** The speaker and the player can each be any of the ten races. Use the speaker's voice card in `voices.md`
(contraction rate, sentence length, self-reference, address). Write listener variants where the line
changes:

- **Player race:** address terms and attitude follow the speaker's race and culture sheets (`voices.md`).
- **Player faction and rank:** same faction, greet by the rank's name written out and share members' knowledge; rival
  faction, colder and less on faction topics; a friend's faction, a little warmer; otherwise the default. Skyrim
  does it by conditions on the line, never by a separate person (place-design, Who runs it). In a place's talk a
  topic told two ways is a row gated `faction:<faction id>` and its opposite (GetInFaction on the player; blocks.md,
  "a place person's topic told two ways"), proven at Helstrom; in a quest's lines `in_faction` and `rank_at_least`
  are proven conditions. A line gated on a faction's friendship or rivalry with another (Skyrim's faction reactions)
  is not yet a proven block: write it as a gate on the player's membership of that friend or rival faction, and
  leave reactions between factions as owed until a block proves them. A body the player cannot join (the
  Xeech-Leel) gets no membership variant.
- **Guards:** a guard says whom the watch answers to and speaks the place's own law (the owner's bar: never a Jarl,
  a hold or Skyrim), in the place's `_guard` pool (talk-write, rule 10) and the arrest talk (place-law, The
  law).
- **Player crime here:** the person's crime greeting replaces the normal one.

## 3. Find agents

Every run finds its models first, a rewrite of one line included. The corpus
(`$ARGONIA_PRIVATE/dialogue/morrowind/morrowind-full.json`, never committed; `ARGONIA_PRIVATE` is
`/home/ubuntu/argonia-private`) is split by topic kind into `groups/` by `corpus_split.py` (run it once if the
folder is missing). The writer is started directly by the lane that orchestrates: only then can it
start agents. Spawn one `corpus-find` agent per group the brief's topics touch, in parallel, each given its
group file, the speaker (race, sex, role, chattiness, friendliness), its topics with their bands, and its report
path `$ARGONIA_PRIVATE/dialogue/morrowind/finds/<speaker ref6 or brief name>/<group>.txt`. The groups: greetings
(the speaker's race file) and refusals; trade and service; place and directions (with each route's shape from the
brief); rumours and advice; creatures and danger; quest arcs (offer, detail, directions, reminder, success,
failure); topics in general. Each returns up to four lines per topic and wording. Check every id and quote against
the corpus before using it, and list the ids each topic is modelled on in the return. A person's lines are not
taken without their finds. Never paste Morrowind lines into the repo. Skyrim's lines are a second corpus in the same group layout (`$ARGONIA_PRIVATE/dialogue/skyrim/groups/`, plus a
`scenes` group; each row one INFO with its responses as `[1] [2]`, the subtitle unit), made by `ArgoniaPlacesBuild
dialogue $ARGONIA_PRIVATE/dialogue/skyrim <Data>/Skyrim.esm <Data>/Update.esm <Data>/Dawnguard.esm
<Data>/HearthFires.esm <Data>/Dragonborn.esm` then `skyrim_split.py`; a find agent is given the Skyrim group file
beside the Morrowind one when a topic wants Skyrim's cut of a long answer or its barks. Never paste Skyrim lines into the repo.

## 4. Voice rules

- **A line about a village's sick Hist** follows place-story "Quest states".
- **A line tells; a question is a choice.** A speaker asks the player something ("What name?", "Did you see?", "Give
  me a reason", "Are you crossing?") only when the brief lists the reply topics. With none, the speaker says what
  they know or what they need, as a statement.
- **A line promises only what the brief's `sets` delivers.** "Here is", "take", "I will meet you there", "come back when I know you" are written only where the brief lists the item given, the package, the place
  or the way to earn it.
- **A line that advances a stage never refuses.** When its fragment sets a stage or a flag the journal then relies
  on, every wording of the line agrees to what the fragment does.
- **A line is true wherever its window lets it be said.** The brief gives each line's place, first and last stage and
  conditions. Write nothing that is false at the window's far end, in the fallback's other cases (a "not now" line
  covers every reason the pass line failed), or once the clock moves ("four hours ago"). Once a quest has ended, no
  line offers or describes its task; only the greeting for that ending speaks of it.
- **The prompt is the player's sentence.** A full sentence the player would say with what the brief lists under "the
  player already knows" ("the boat" is a label and no prompt; "Did you see who came to the tree?" is a prompt). The compiler
  adds a check's label; never write a threshold. A prompt that commits the player states the deal.
- **A topic makes sense said to this person, here, now.** Read the exchange in the order the player meets it: the
  speaker's opener or greeting, then every topic open at that stage, each prompt as the player's next words after what
  the speaker has just said. A prompt never asks a person about themself in the third person or by their own name
  ("Who's in the cage?" to the one in the cage, "Are you Nesh-Deeka?" to a woman who has just said she is); never asks
  where a thing is of the person holding it or standing in it; never asks what the speaker's opener or the line before
  has just told ("Who are you?" after they gave their name: ask on into what they left open, "Who are the Naga?");
  never names a thing, person or place the player has not yet met by that stage; and is said from the player's side
  ("Your work", never "My work"). The answer is touched only as far as it must be to follow the new prompt: an opener
  that already said "speak low" is not said again. The quest form's `prompt-self` rule refuses a prompt that calls its
  speaker by the name the game shows over them.
- **A line makes sense said by this person, here, now.** Read each answer as its speaker, standing where their routine
  puts them (their work spot or home), to the stranger in front of them. A speaker never speaks of their own group or
  of themself as if from outside it ("The guards here attack strangers on sight", said by a guard, becomes "anyone we do
  not know who comes near the jars gets a blade"); never places a thing as seen from a spot they may not stand at (the
  way in "from the south", said inside the longhouse; "down in the hold", said in the hold); never assumes how the
  player came ("I watched you come up the creek"); and a greeting fits its standing (a stranger is not answered as if
  they had asked something). A shared answer (`_place`, a pool) is said by every member without one of their own, so it
  names none of them: the person it names gets their own answer to that topic (talk_check fails a shared answer that
  names one of the people who say it). This is judged off the game, on what the built plugin deals each person
  (talk-write, loop step 6a); the game proves each dialogue shape once and is never walked to hear lines.
- **Where a person is, and when, is their day's.** Every place and hour a line gives for its speaker or for anyone it
  tells of comes from that person's day in the brief (their routine, work spot and services), never written free. A
  person who walks a round is never placed at one spot alone: the line says when they stand where, and that they
  walk the round between which places ("Until noon I stand by the hut by the north road; after that I walk the levy's
  round, out past the fish-drying ground"). A trader's or trainer's hours are the hours they serve where they serve:
  the work blocks in that room said as one ("from eight in the morning until eight at night"), never work after it
  elsewhere (a smith who works his yard forge from eight to nine after the shop still sells until eight), and a break
  is said only where their day has one. `talk_check` fails a patroller placed at a spot with no word of when or of
  the round, and a giver's Services hours that begin or end where no work stop of their day does;
  `python -m tools.places.services_match <place>` fails a trader's hours that are not their vendor faction's.
- **Every skill or gold check has its own refusal** (quest-write rule 9) in the speaker's voice, which says what would change it (B09): the skill, the thing to bring or the price, in kind (a better tongue, a surer hand, coin, the thing itself in hand) and without a number. No failing check stands
  alone on the honest way through: the low-skill player gets a lesser outcome that still moves on.
- **A talked route is an argument that settles the matter itself**: the player has nothing to promise or do afterwards.
- **People by the name the game shows.** A person the player can meet is called what their base is called, with the role
  beside it once; pronouns follow the brief's sex for that person.
- **One speaker, one fact, per place** (section 1). Give this speaker's own fact or their view of it in one clause.
- **Wordings by regard.** The default wording is written for every line. A warm (regard 1 or more) and a cool (below
  0) wording are written only where the brief marks the line "after a regard change". All three wordings state the
  same facts and make the same commitment as the line's `sets`; only manner and length differ. Length follows
  warmth: cool is short, only warm is chatty.
- **Directions as Morrowind gives them.** (Checked on paper against the world's data, never walked in the game.) Bethesda's givers place a thing by landmark and leg, not by length. A way
  is told by what the player will see as they walk it: where to leave, the road, path, shore or river and where it
  goes, each fork and which arm of its signpost to take, bridges and fords, streams and which way they run, buildings
  and ruins in sight and which side of the road or water they stand on, and the landmark that says you are there.
  A road, gate, path or way out is never a name alone: say how the player knows it where he stands, the side of
  the place it leaves from or the landmark beside it, and the signpost that marks it; inside a place, which side of
  the square a street or building stands and what it stands beside. A leg is one way: leave by one way out and follow
  it to what you reach, never a second road named by its compass point as a waypoint. A street's name is never the
  instruction: say what the player sees where he stands (what stands at its mouth, whether it climbs, what it runs
  toward, left or right at the junction he walks through), and give the name after, if at all; "up", "head" or
  "top" only where the slope is plain and uphill or downhill is said, with the side he turns to. A sign, road or
  street does nothing: the player takes the arm marked Teel-Fen Weir and walks the lane (B01). A thing the player
  cannot yet know (the rootworm) is a topic he can ask about, answered by the speaker. Never paces, steps or metres (B13). A compass word is a broad brushstroke: the whole of the directions only for
  something close ("the hide is west of the weir"); for a far place an opening ("it lies far to the north-west of
  here") followed by the proper way. Distance words are rare. A quest giver tells the brief's way leg by leg, and for
  a far place the boat, coach or rootworm and where to take it, beside the way on foot unless the brief gives its `why`
  (the reason it is the travel way alone); the journal writes down what the line told. A minor place may be told as the
  town near it and "ask there". Never add a landmark the brief's walk lacks, change a heading, or skip a turn.
  Vary the shape across speakers and across a quest line: no two people and no two quests of a line built on one
  frame, and a phrase taken out is not replaced by one other phrase used everywhere. The shapes Morrowind and
  Skyrim use, measured over their direction lines (the corpus's `place-and-directions` groups, read there for the
  real lines; the examples here are our own wording of each shape):
  - A place set beside a known one by compass, no distance (the commonest): "Ald Velothi is north of Gnisis along the
    coast", "the camp lies southwest of Balmora, across the Odai".
  - Leg by leg, each ending at its landmark: "go out the north gate, follow the road until it forks, then take the
    path west over the bridge".
  - By what you pass, cross or turn at: "past the old tower, cross the stream, and you'll see it on the far bank".
  - By the means: "take the silt strider to Vivec, then walk east along the shore"; "a guild guide can send you".
  - By effort or ground: "there's no track; high ridges lie in the way", "go by day".
  - The landmark alone: "look for the great tree; you can't miss it", "you'll see the smoke first".
  - Near and far in plain words, rarely: "not far from the dock", "a long way south".
  - Halfway between two places, or "as the cliff racer flies".
  - A warning in place of a distance: "if you reach the sea, you've gone too far".
  - The hand-off: "ask in Seyda Neen; someone there will know", sometimes for a price.
  A speaker may hedge ("I think", "they say") as their personality would.
- **Every act belongs to a person (B01).** A roll, a hold, a town, a ship or a law never hears, wants, adds, knows or
  decides; say who does it, or state the plain fact.
- **A thing never means, shows, says, tells, suggests or proves something (B24: "jars by a hide mean someone is
  keeping sap").** Say who saw what and what they made of it, in full sentences ("I saw a stack of jars at the
  entrance of a concealed hide. It looked like someone might be keeping stolen sap in them.").
- **Never butt a noun against a noun with the joining word left out, with any verb (B25: "the temple people pray
  at", "a wreck the fishers call cursed", "a Hist its people say is asleep").** Choose the form the line needs and
  change it from line to line: the doer leads ("Cats climb that tree"); the fact on the noun ("a sleeping Hist",
  "sacred ground"); who says it leads ("According to the people who live there, the Hist around which the town is
  built is asleep"); a passive where the doer does not matter ("ground that is left untouched"); two sentences for
  two facts; who says it as the verb ("Each crew swears by its ship's figurehead"); a full relative with "that",
  "which", "where" or "through which", sparingly. "That" every time is one way, not the way. A speaker whose voice
  card is blunt or brisk (Nord, Orc, Redguard, Breton, Bosmer) may use one short plain clause of at most six words
  in a reply, never the who-says kind.
- **Plain and explicit:** who did what and why, in plain clauses (B05); every quest line can be acted on. Each
  sentence says in full who does what to whom, and why, so a stranger could tell from it and the sentence before it:
  never squeezed into a clipped phrase ("I carry for them" says nothing of what is carried, from where, for whom or
  for what pay; "I carry goods up from the rafts to those houses. They pay me by the load." says it). Never join two
  clauses with a comma and "and" (B42): make two sentences or recast. Where a full sentence runs long, it becomes two;
  the builder packs short sentences into one response, so length is never a reason to squeeze. An answer still says
  at most eight responses, as Skyrim's never say more (`talk_check --place` counts them): an answer of many rows,
  such as a place's services, is told in fewer, fuller sentences rather than cut short.
- **A distinctive phrase is one speaker's.** Before writing, read the brief's **Already said near you** for the turns
  of speech, images and sentence shapes other speakers already use, and say each thing in this speaker's own way from
  their trade, mood and relation to the hearer; a phrase a player would notice hearing twice is used once in a place,
  and a fix is a sentence of this speaker's, never another stock phrase put in the same slot (text-review 3b reads
  for it).
- **British English** spelling and punctuation, no serial comma (B08); the style guide
  (`../../../story/design/text/style-guide.md`) and its culture registers bind every line.
- No text macros: Skyrim prints `[player]`, `[player race]` and the like as written. Address the player by a word the
  speaker would use; where the address changes with the player's race, write a variant line for that race (it is built
  as its own line, gated on the player's race).
- **A person's first topic reply (never a greeting) says who they are** in a clause and explains each of our words (the Hist; the Owing, whole, by the bullet below) the first time this player can meet it; the first person a new player meets also says where they are.
- **Only the names the player already has**: lines, prompts and journal call a person, group or place by the name
  the player has been given ("the cutters" until someone gives their name), and a faction, order or office by its
  current name, never a retired one (`story/design/retired-names.json`: "the Lampbearers", never their retired short name); the
  same holds for the lore topic a line's explanation is written into, which `make land` reads for retired names.
- **A concept with an approved explanation is explained whole**: a line that explains the Owing or a bought debt to a
  player who does not know it carries every step of the explanation in `story/lore/topics/labour-and-bondage.md` §7,
  in the speaker's voice, and invents no explanation of its own; a line that only mentions it once explained may be
  short. The owner's two lines are the model of a full explanation:
  "Here in the marsh, nobody locks a criminal in a cell. The elders judge the case and decide on the severity of the
  punishment. They sentence the criminal to work for the wronged party, for a set number of days, on a job of their
  choosing. Once the work is done, their debt is paid, and the matter is forgotten." and "I wronged a household, and
  the elders judged that I should owe them sixty days of labour. Weighs-Every-Coin bought my debt from them - so now I
  owe those days to her instead. I work for her at the landing, hauling loads from the ships to her stall."
  A person's own Owing takes its band and number from the sentence table there, a misdeed no other line tells, and
  the work their place gives (the table of work), said as detail on top of the explanation, never in its place. A
  debt is bought; days are never bought. The text-review explain-back test reads each explaining line.
- **A line that points to a topic uses that topic's words** ("ask me who cut the tree" points to "Who cut the tree?").
- **A line places its speaker only as the player sees them**: no room, wall or building the placement lacks.
- **A line shared by several routes or endings** says only what is true of all of them; after an ending each person
  greets with their own view of it and its cost, never "I have nothing to add".
- **A choice is told before it is made.** The quest-giver says what each way would do and cost; a choice offered by a later person is told by the giver first, or players never find it. Each option is argued by the person it
  concerns, with a reason of their own, and each side says what the other side winning would cost.
- **An ending says who lost what.** Its last words and the greetings after it speak of the job as settled, say what
  it cost whom, and send the player back to whoever gave it.
- **Evidence the player must read** is pointed to by the journal and the objective, is short, and is handed on to
  the person it concerns (quest-write §3a.2: an optional topic is never the only channel).
- **An overheard exchange is written for its listener.** A town scene, an arrival scene, a hearing or a quest's
  overheard scene is heard by a player who knows only what a player is known to know there: a town's scenes and
  hearings, nothing but the place they stand in; a quest's overheard scene, that quest and its journal up to the
  scene's stages, and nothing else. Its first two lines say, in plain words, who the speakers are to each other where
  it matters, what is in dispute or in question, and why it matters to them; a person, place or thing the listener
  cannot place is said with what it is ("Wujeel, my brother, who sells the herbs"), or is left out. Each line follows
  from the one before: a claim, its answer, what is at stake, then the ruling, the agreement or where it is left. A
  hearing's elder is addressed as elder and rules in words a stranger follows, with the reason. Afterwards a stranger
  could say what the exchange was about and who wanted what. Section 6, the listener test, checks it.
- **A thing that was there from the start may already be taken**: "it was left there", never "it still lies there".
- **A giver's briefing of the task is four short paragraphs at most**; the rest is told by the people on the spot.
- **One topic per speaker**: a line several people share is one topic each.

## 5. Process

1. Read the brief, `voices.md`, the whole of `bans.yaml` (each ban is the machine form of one of the owner's writing
   rules) and the owner's writing rules themselves (`story/design/owner-bar.md`, "People and talk").
   `bans.yaml` is the enforcement map of those rules: each writing rule of owner-bar's "People and talk" ends with its ban ids,
   and every new writing rule added there gets its id in `bans.yaml` the same day.
2. Run the Find agents (section 3) and read their picks.
3. Before wording a topic, list its intent's Tells as items and lay them out over its responses (at most four): an item that does not fit goes to the topic the record gives it, or comes back as a fact request. Then write each topic's wordings and the listener variants it needs, modelling
   shape and cadence on the picks. Parallel replies (a pick list, a trade's answers) are each worded on their own from
   the start, each a full sentence with its verb and the same items its intent gives, so that no later pass has to
   vary them. Word every line under section 4's voice rules (B01, B24, B25).
4. Run `python3 .claude/skills/dialogue-write/lint.py LINES.txt --race <speaker race>` (required; exit 1 on
   any hit, 0 when clean; a `warn` hit such as B10 never fails the run); fix every hit or note why it stands, and
   justify each B10 warning against `story/design/province-vibe.md` §9 or reword it; then check each `review`
   ban by id. The linter catches only the very basic things; the lines are reviewed after by a cheap `reader`
   agent with the rules (the `text-review` skill), and each topic it flags comes back to the writer, who rewrites
   the topic whole.
5. Once the lines are in their file (quest_lines JSON, quest_people.json with each reply's `facts`, or loaded talk
   lines), run `python3 -m tools.argonia_world.echoes check` (exit 1 on any cluster): two different speakers of one
   window stating one fact id or sharing a run of seven words (four of them more than glue, numbers and compass
   points); one speaker saying such a run in two topics; two greetings opening with the same words. Reword the later
   line; a person's greeting opens in their own way. A deliberate echo (a quest rumour two talkers tell so the
   player meets the hook) is listed in `echoes.yaml` with its speakers and why.
6. Run `python3 -m tools.argonia_world.personality lengths --quest <quest id>` and `gimmicks --quest <quest id>`
   (or `--place P` for a place's talk) to zero; a reworded line goes through steps 4 and 5 again, and its Tells items
   are counted again.
7. Return the lines with the fact ids each states, and any fact requests.

## 6. The intent check

The paper playtest was played on the record with each topic's intent standing for its words, so the written lines
must deliver what the intent said. A reader who is not the writer (a `reader` agent, given the brief and the lines)
writes one row per topic: the topic, its intent, the facts the stage's information plan (`information.carriers`
with `line:<topic>`) needs the player to learn from it, delivered yes or no, and what is missing. Every "no" goes back
to the writer, who rewrites the line and runs steps 4 and 5 again; the check is done when every row says yes.

**The listener test** (every overheard exchange, at its first writing and at every change of its lines). `python3 -m
tools.questform.scenes listen <place> [scene id]` prints each scene as its listener meets it: what the player knows at
that point (the place; for a quest's overheard scene, that quest's journal to the scene's last stage) and each line
under the name the game shows its speaker. A `reader` agent with no brief is given only that packet and writes one
row per scene: CLEAR or UNCLEAR, what the exchange was about and who wanted what, and every line that does not follow
from the one before or every name it could not place. The writer compares the reader's account with what the scene
was meant to say. An UNCLEAR row, or a CLEAR one that says something other than the scene meant, is a rewrite of the
scene whole, read again. A scene that passes is stamped with `listen <place> <id> --pass`, which writes `heard:`, the
key of its lines; `scenes check` fails a scene whose lines have changed since they were heard.

