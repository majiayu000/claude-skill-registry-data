---
name: charles-extract-aesthetic
description: "Extracts the visual aesthetic of real examples (a creator's posts, a board, a site) so it can be recreated: names the look and each effect, measures why it works, and writes a guide an agent follows to make new pieces, tested until blind judges can't tell them from the originals. Use to extract or recreate a style, or break down a vibe. A poster in a charles-create-graphics look goes there."
compatibility: "python3 with Pillow and NumPy for kit/essence.py; ffmpeg for video frames. Google Chrome or Chromium to render pieces made in HTML and to screenshot sites. Proving the essence needs subagents (the Agent tool), and an image model in the session for the look's pictures."
---

# Goal

A visual aesthetic extracted from a body of work so it can be recreated later: `STYLE.md`, the guide a fresh agent
follows to make new pieces in the look, on subjects the set never had, that a blind critic can't pick out from the
originals. The guide holds the look's essence, the few decisions that make every piece look like it belongs, named in
the field's own words and measured, and it is climbed round by round until it stops improving. For someone who only
wants to know what the look is and why it works, a breakdown stops at a page with zoomed crops as evidence.

Why both halves: a description nobody has tested is an opinion ("moody, cinematic lighting" is how generated pictures
end up looking generated), and a copy made without understanding is a costume that has the props and misses the
decisions.

This skill extracts and proves. One poster in a look charles-create-graphics already has is that skill's job, and a
colour critique of one piece is charles-color-analysis'.

`<skill>` is this folder and `<kit>` is `<skill>/kit` (`<kit>/README.md` lists every command). `E` below means
`python3 -I <kit>/essence.py`, written out in full in each command. Work in `essence/<slug>/` in the current project,
or where the person or the project's instructions say: `refs/` (the set), `work/` (sheets, crops, measurements),
`essence.json` (the one data file), `STYLE.md` and its pictures page `PICTURES.md`, `page/`, `rounds/`, `keys/` and
`LOG.md` (one line per decision, with the time).

# Steps

```
What do they want?
├── To make pieces in it, now or later (the skill's main use): extract it, recreate it, a guide, "make my own", a new
│     look for another skill to make
│     → THE FULL RUN: all seven steps
└── Only to know what it is: its name, its effects, why it works ("what's this style called", "break down this vibe")
      → THE BREAKDOWN: steps 1 to 3, then the rules as what holds in at least 80% of the set, each with its number
        (step 4, items 1 to 3), then `E check` and `E page`. No STYLE.md and no rounds. Mark the rules "measured,
        not tested", and end by offering the full run
```

Why the split: the rounds cost an hour or more of agents, and only someone making pieces needs them. For them the
rounds are the point, because they find the decisions nobody sees by looking: first copies that follow every written
rule still look wrong beside the originals.

## Run it in short steps

A full run is many agents, and most of what it costs is agents re-reading their own conversations: an agent reads
everything it has seen again at every step, so one that lives through all the rounds pays for round 1 in every round
after it. A run whose lead agent held all its rounds spent more on that lead than on all its makers and critics.

- **No agent outlives its step.** The study (steps 1 to 6) is one agent, and each of step 6's proofs a fresh one.
  Each round of step 7 is run by a script where the session can run one (a workflow): it freezes the guide, launches
  the makers and critics with their prompts word for word, scores, and stops by step 7's rule, and one fresh agent a
  round climbs. Without one, a fresh round agent does all of it and replies in under 150 words. State lives in files
  (`LOG.md`, `STYLE.md`, `rounds/log.jsonl`), so the next agent reads where the run stands instead of remembering it.
  Why a script: a round agent made about 140 model calls a round to keep books a script keeps for nothing.
- **Wait on disk, never on notifications.** A step waits in Monitor for what its agents leave: a maker's piece, and
  each agent's reply, which `E reply <its output file>` prints once the agent has finished (blind-rounds.md, "A
  round"). Why: a finished agent's notification can reach the session above the one that started it, rounds have
  waited on replies that had already arrived there, and a subagent's Write of a report file can be refused.
- **Time every step** in LOG.md, start and end. A guide written from finished tags has taken 14 minutes, a round with
  makers at high effort 20 to 30, and a round at max about an hour. A step past twice that: look for a stalled agent
  first (blind-rounds.md, "A round"). Never cut a step short to make a time. Why: the times are for planning and for
  seeing a stall, and a step cut short costs a round.
- **Look at the smallest image that answers the question:** the phone copy for layout and hierarchy, a crop for
  texture and small type, a full-size file only to measure. Never open a sheet to check one piece, or an image to see
  that it exists. Why: every image stays in the conversation and is paid for again at every later step.
- **One script, not twenty commands,** for a chore across many files (crops, probes, sheets, renames).
- **Nothing that waits for a person:** no prompts, logins or approvals, and never delete a path built from a
  variable. Why: a run that stops for an answer nobody gives holds its agents for hours.
- **Parallel runs share one usage limit.** Eight long-lived runs at once have spent a five-hour limit in two hours:
  give each run one round's agents at a time (its three makers, then its six critics), and add runs while the limit
  holds.
- **A usage limit stops every agent at once,** each with its files and conversation intact. Resume each one by
  messaging it rather than starting it again, and plan against the weekly limit as well as the five-hour one. Why: a
  restarted agent pays again for everything it had done, and a batch of runs can spend a week's limit overnight.

## 1. Gather the set

The pieces the person gave are the set. Gather more only while it has fewer than 12, and only by searching for the
look, never by reading one maker's posts.

```
What did they give?
├── Pieces: files, posts, a board or a folder → those pieces. X posts: E fetch <post-url>... --out refs. Other
│     sites: save the full-size files through a browser, or ask for them. A board or folder that mixes looks: keep
│     only the pieces that share one look; split a mixed board into one set per look and ask which to do first
├── A creator or an account, to study their own look → the finished pieces on the account's main page, newest and
│     most shared first, at most 30. Never its archive, replies or deleted posts
├── A website or an app → each distinct screen at 1440x900 and 390x844, and site.js's digest of each
│     (references/looking.md, "Websites")
├── A video → a still at every cut (E frames <video> --scenes 0.3 --out refs/frames) and each shot's length
└── One image, or only a look's name ("grainy gradient poster") → search for the look (below). A look with a
      history (Swiss style, Bauhaus) takes its canonical pieces from museum collections first, each with its
      source, because a search returns today's copies of it
```

**Fewer than 12 pieces: search for the look.**

1. `E search "<the look's name>" --out work/search/<words>`, then again with the words for what it looks like
   ("blurred sprinter poster"). It searches Cosmos signed out and saves every result at full size, with a sheet.
   Pinterest shows no pins to a script: search it only in a browser the session already has, signed out, and never
   make a script pass for a browser. Why: a site that turns scripts away has said no.
2. Look once at each `sheet.jpg`, and keep only finished pieces in the same look: posters, covers, stamps. Never
   wallpapers, textures, mockups, inspiration packs or photographs that only share a subject.
3. Copy each piece you keep into `refs/`, with its `refs.json` entry from `search.json`.
4. Stop at 12 pieces or 20 minutes, whichever comes first, and write each search in LOG.md with how many pieces it
   gave.

Why search and not the maker: the person wants the look of the pieces in front of them, and a look shows in many
makers' work. A set from many hands also keeps one maker's habits out of the rules. One run read a single maker's
archive for 1 hour 47 minutes, looked at about 2,800 images and added nothing to its 4 pieces.

- 12 to 30 pieces, never fewer than 8 without saying so. Why: an aesthetic is what repeats, and below 8 a rule can't
  be told apart from one piece's subject.
- Full-size files, never feed screenshots: a screenshot halves the resolution and adds the app's compression, which
  measures as grain and blur that aren't in the work.
- Every file goes in `refs/refs.json` (`fetch` writes it; add entries by hand for saved files): file, source, maker,
  date, likes when known, and one line on why it's in the set. `refs/` is git-ignored (`fetch` writes the
  `.gitignore`; write one when saving by hand): the pieces are someone else's work.

## 2. Look at the set, then at every piece

1. **The wall.** `E sheet refs --labels --out work/wall.jpg`. Look once and write in LOG.md the 3 things
   every piece shares and the 3 that change most, before measuring anything. Why: thumbnails show what repeats, and
   a first impression written down early gets tested later instead of quietly confirmed.
2. **The set's numbers.** `E set refs --width 1080 --json work/set.json`. Read across the rows: a column with a
   narrow range is a candidate rule (near-black in all of them, 45 to 60% flat ground). A shared aspect is not: it is
   the test sheet's shape (step 6). Measure at 1080 px wide, the size the critics see: two runs had to measure their
   grain again at 1080 in a climb.
3. **Every piece**, at full size, then every surface that carries texture or small type at 3x to 8x (`grid` to find
   the boxes, then `zoom` and `probe`). Record it in `essence.json` → `pieces`, axis by axis
   ([references/looking.md](references/looking.md) has the axes and how to measure each).
   - An effect is named only from a crop someone looked at. Its `seen` says what the eye sees in the crop, and
     `probe` gives the numbers wherever texture is the question. Why: on a contact sheet, film grain reads as
     halftone and a one-ink print reads as duotone.
   - For each confusable group in [references/effects.md](references/effects.md), record in `checked` what you
     looked for and didn't find.
4. **Where the parts meet, on every original.** Crop at 4x where the type meets the picture and where the light
   meets the ground, and record in `pieces`:
   - what the picture does to the type: crosses it, cuts it, hides part of it, blooms its edges, carries its grain
     into the letters, or nothing;
   - the type's edge rise with `edge`, on a display letter and on a line of the smallest type;
   - the grain inside the letters beside the grain on the ground (`probe --width 1080`).

   Why: in 13 of 16 runs, round 1's critics caught ours by type the picture never touched, and in 11 by light and
   grade. A whole sheet hides both, and a 4x crop shows them. One run's tags called its type "crisp, ungrained" from
   whole sheets, and its round 1 critic caught ours on just that: "pixel-sharp over a soft, grainy photo".
5. **More than 10 pieces:** tag in depth the 12 that span the set (its darkest and palest, each kind of picture, each
   layout), in batches of 6, one tagger agent per batch (it gets looking.md, effects.md, the kit and its pieces).
   Then a fresh checker per batch, whose job is to disprove each tag from the crops and the probe numbers. A tag
   stays only if the checker can't disprove it, and one that says clean, crisp, flat, even or untouched stays only
   when 4x crops of 4 originals show it. Count every rule across all the pieces, from the wall and from crops.
   Why: one agent tagging 30 pieces drifts, and a second look that tries to disprove catches the misreads. Those
   five words are read off whole sheets: one run wrote "every solid and every ramp is clean" after measuring only
   the solids. A rule is a count across the set, which doesn't need every piece tagged in depth.
6. **The critic's reading.** Before any rule, one fresh critic reads 8 to 12 originals that span the set, alone
   (blind-rounds.md, "The critic's reading"). Write its answer in LOG.md. Why: in 8 runs, round 1's same-hand critic
   named the decision the guide had missed ("sharp hairlines always meet grainy, soft-focus light"), and that cost a
   round to learn.

## 3. Name it

- **The look:** the name people in the field use, then what else it's called, then where it comes from (who, where,
  when, and two named works), with each fact from a page you opened (a museum's, the maker's own), never from
  memory. [references/looks.md](references/looks.md) lists common looks by what's visible.
- **Its nearest neighbours:** one or two looks it could be mistaken for, each with the difference you can see.
- **No name fits:** describe it by what it does ("one object alone in a dark field, almost no type"), say it has no
  established name, and never stretch one to fit. Why: the name is what people search and ask for, and a wrong one
  teaches the wrong thing.
- **Each effect** by its key in `<kit>/vocab.json`. One the vocabulary lacks goes in `essence.json` → `terms`, with
  a definition naming a real example and a test you can run at zoom.

## 4. Find the rules: count what every piece does

Write the rules from the tags, the crops of where the parts meet and the critic's reading. No copies come before the
rules (copies made before any rule cost one run 75 minutes): the guide is tested by step 6's proof, once it's written.

1. **Count each decision across the set,** from the tags and the wall, in this order:
   1. the largest type's size and weight;
   2. type spacing (tracking, leading);
   3. ink and colour: the values, how many colours, where the accent repeats;
   4. the picture: kind, crop, camera height and angle, light direction and hardness, depth of field;
   5. empty space, and where the mass sits;
   6. edges, rules and marks;
   7. texture;
   8. the idea;
   9. the words: which facts, which years, whose names, and where they come from. Why: invented words (a fictional
      museum, a year still to come, a dummy barcode) gave ours away in 7 runs.
2. **Keep a decision as a rule** when it holds in at least 80% of the set (count it: "17 of 20"). A decision the
   critic's reading names is counted like any other, and goes in only if it holds. Then delete every rule a good
   designer follows anyway ("the type is legible", "one focal point"): it costs the maker attention and changes
   nothing. Why: the decisions that make a look are the ones a capable model misses, and everything else it already
   knows. One run took a critic's "sheet-wide wear" without counting it, and only 3 of its 12 originals had it.
3. **Write each rule as one line with a number and a why.**
   - Colour: OKLCH and hex with its share.
   - Type: size as a share of the canvas width, tracking in em.
   - Layout: shares and relations ("the subject sits in the lower third; 55% of the canvas is empty ground"),
     never coordinates. Every size, margin and gap is the set's range ("margins 0 to 3% of the width"), never one
     value. Why: one run's 50 px margins gave its pieces away beside the set's 0 to 35.
   - Texture: as a recipe (grain σ 4/255 with clumping 0.6, on the darks only).
   - The picture and its surface (light, colour, grain, texture): also as the words an image model is asked in, which
     go in `PICTURES.md` (step 6).
   - Every number comes from the set's median pieces, never from the piece the critic's reading called least like
     the rest. Why: one run's grain rule rested on 2 of its 5 originals, and the critic accused one of those two in
     every round.

   Why: a rule without a number is read back as an adjective, and adjectives are how copies come out generic.
4. **What changes from piece to piece** goes in `variables`, with what decides it (the subject, the idea) and its
   range taken from the middle half of the set (its 25th to 75th percentile), never its min to max. A variant only
   one original has stays out until round 1 has passed. Why: one run's variables ran from the set's min to its max,
   and two of its three pieces came out darker than 10 of its 11 originals.
5. **Layouts** are the arrangements 2 or more originals share, each written as relations and ranges. A layout never
   carries an original's coordinates, words or placeholder content. Why: three of ours on one template, or an
   original restaged on a new subject, gave ours away in 8 runs ("the cropped numeral matches d's within 2 px").

## 5. Split essence from subject

Two lists in `essence.json`. `keep` is what stays when the subject changes: the rules, the palette roles, the type,
the texture, the logic of the composition. `swap` is the subject, scene, story, words, names, logos and the specific
picture.

- Test every kept item on the set's two most different pieces. If it doesn't hold on both, it belongs to a subject:
  move it to `swap` or `variables`.
- When the pieces share a kind of idea (each picture a pun on the subject's own world, each poster stating one fact
  its picture proves), write the `moves`: how an idea is found, as steps, with 2 to 3 pieces from the set as
  examples. Why: some looks are decided more by the idea than the surface, and a guide with only surface rules makes
  handsome pieces about nothing.

## 6. Write STYLE.md and the page

- `STYLE.md` is everything a maker reads, with `PICTURES.md` for its pictures. Its sections, and good and bad lines,
  are in [references/write-up.md](references/write-up.md). It stays under 150 lines. Why: a maker given a long guide
  averages it.
- **`PICTURES.md`, the pictures page,** for a look with a picture (untested until a run uses it): the words an image
  model makes the look's pictures from. Its first line under the title is "The image model makes this look's
  picture.", then:
  - which parts of the picture's surface (the light, the grain, a texture, a treatment) the model makes and which the
    style folder's tools make in code. Where it says nothing, the model makes the plain picture and the tools make
    every treatment. Why: a treatment baked into a picture can't be tuned or removed, so it goes to the model only
    when the rounds show the model's closer to the set;
  - the request, built from step 4's counts of the picture and its surface (write-up.md, "Picture prompts come from
    measurements");
  - the fallback for a session with no image model, no credit or a request refused on 3 tries: the look's found or
    drawn picture, when it has a tool for one.

  Every picture in a proof or a round is made from these words alone, and the rounds climb them with STYLE.md, judged
  blind as before. Why: the study learns the look in words, and the words are what ships.
- `STYLE.md` describes the look, never a format: every size and position is a share of the sheet, with no fixed
  sheet, aspect, orientation or medium, so the look carries to any poster, screen or medium. The rounds still make
  pieces at the set's own shape, and STYLE.md names that as the test sheet's shape. Why: a blind critic sorts pieces
  by shape, so ours must match the originals' (blind-rounds.md, "The blind set").
- Before round 1, STYLE.md answers every tell in blind-rounds.md's "Tells to answer before round 1" that the set
  contradicts, with the set's own numbers, measured on every original at 1080 px wide. Why: critics found those tells
  in the first rounds of every run, and guides that answered them from feed-size tags or from one original were
  still caught on them.
- **A check script** in the style folder measures a rendered piece the way the tags measured the set, and prints a
  PROBLEM line for every number outside the set's range: the grade (the darkest 1%, the median, the chroma of the
  lights), the grain on each surface and inside the letters, the type's edge rise, and every size STYLE.md gives.
  STYLE.md tells the maker to run it before saving. Test it both ways before the proof:
  - every original passes it;
  - the template rendered with the tells left in (crisp type over the picture, one even grain, one value for every
    margin) prints a PROBLEM for each;
  - each texture tool rendered with three seeds puts its marks in three different places.

  Why: a tell a number can catch costs one command, and a critic costs a round. Three runs' round 1 pieces passed
  their checks with 0 PROBLEMs and were caught 3 of 3, and one run's critic caught "the same blotches in the same
  places".
- `E check essence/<slug>`, then `E page essence/<slug>`. Open `page/index.html` and read it as the person will.
  Fix what's wrong in `essence.json` and rebuild, never in the HTML. Why: one data file drives every section, so a
  fix there can't leave two sections disagreeing.

### The proof: one piece, judged blind, before round 1

The study ends when a piece made from the guide alone gets past a blind critic, or after the third proof. Each proof
is one fresh agent that runs these steps and stops:

1. One fresh maker makes one piece with the round maker's brief (blind-rounds.md), word for word, at round 1's
   effort, on a subject no round will use, in the layout the guide is least sure of.
2. `E blind --real <4 to 6 originals across the set> --ours <the proof> --out work/proof-N/blind
   --key work/proof-N/key.json`, with `--match` as a round would. From the second proof, add `--weak` with the last
   proof a critic listed.
3. One fresh same-hand critic, with its prompt word for word and the ranking critic's question 3 added as question 5.
   Never judge a proof by your own eye. Why: a guide's author sees what it meant to write. One run's guide judged
   its own fields "as the set's", and the critics caught all three of ours on them.
4. Put the proof's 4x crop of where type meets the picture beside two originals' at the same scale. Blend the proof
   50% over its nearest original at the same size: type blocks that land on the original's are a restaged original.
5. Fix each tell the guide caused or left open, with its number and why, and add a check line for each one a number
   can catch. Then:

```
Did the critic list the proof?
├── It missed the weak piece, or listed half the originals or more → it can't see the look: one new critic on the
│     same folder, then this tree again
├── No, or only for a slip (a typo, a broken letter) → round 1
└── Yes, for what the guide says, leaves open or gets wrong → fix it as above, then the next proof: a new maker, a new
      subject and a new critic. After the third proof → round 1, with the guide as it stands
```

A proof is one maker and one critic: on 9 Dec, 29 to 56 minutes and about half a round's tokens, where a round took
42 to 71 minutes. It is never a round and never counts as one. Why: before this step, round 1 lost all three of ours
in all 16 runs, and the best rounds rewrote 46 to 83% of round 1's guide. A proof finds the first of those tells for
half a round's tokens, and a proof a critic listed is round 1's weak control when the look has no older pieces. It
clears the first tells, not every one: the first two runs with proofs (9 Dec) had all six proofs listed, fixed what
each critic named, and still lost all three of ours in round 1.

## 7. Climb: test the guide until it stops improving

Each round tests the frozen guide on new subjects with blind critics, three judgings of one lineup, and what gave ours
away becomes the next fix. [references/blind-rounds.md](references/blind-rounds.md) has the maker's brief, both
critics' prompts word for word, the lineup, the scoring and the record.

1. Freeze `STYLE.md` and `PICTURES.md` (`E freeze <work>`): the copies in `rounds/rN/` are what the makers read.
2. **Three makers at once, one piece each:** fresh agents, each given only the frozen `STYLE.md` and `PICTURES.md`,
   the kit, one subject in a person's words (of the same kind as the set's, never one it had), and the layout and
   `variables` its piece takes, so the three span the set (a dark piece and a pale one, say). Each saves its piece
   and reports what in `STYLE.md` or `PICTURES.md` was unclear, wrong or missing, by heading. Why: a round takes as
   long as its slowest piece instead of three pieces in a row (20 to 45 minutes a round against 66 to 90 with one
   maker), and a maker that can't see the other two can't spread the round across the set by itself.
3. `E judge <work> --round N`: three blind sets of the pieces beside the run's lineup, the same 4 to 6 originals and
   two weak pieces every round (`E lineup`, fixed before round 1), each shuffled anew (blind-rounds.md, "The blind
   set").
4. **Two critics on each blind set,** six fresh agents at once, each reading only its set, with its prompt from
   blind-rounds.md:
   - **the same-hand critic** tests the essence: told that most pieces are by one designer and some are copies, it
     picks the copies and says exactly what gave each away;
   - **the ranking critic** tests the quality: it ranks every piece for craft and wow.

   Why both: a piece can be beautiful and out of the look, and a critic ranking for quality alone has ranked copies
   above the originals they copied, and called the originals AI-made.
5. `E tally <work> --round N --log`, from the six critics' letters: places and calls averaged over the judgings,
   catches over every same-hand critic whose controls held (blind-rounds.md, "Scoring").

```
What did tally say?
├── A VOID same-hand critic: it missed a weak piece or accused half the originals or more
│     → it can't see the look. Run one new same-hand critic on that set, its prompt pointed at the essence's rules,
│       then tally again. Fewer than two critics who held: the round is INCOMPLETE, scored on its rankings; climb
│       from every critic's notes, and go on. The person sees the best round at the end, never between rounds
├── FAIL → fix STYLE.md (below), then a new round: new maker, new subjects, new critics
└── PASS → one more round, with STYLE.md unchanged unless a critic named the same weakness on 2 or more of ours
```

**Stop** at two PASSes in a row, after two rounds in a row that don't beat the best one on the lineup (`tally` says
so), or after 5 rounds, more only when the person asks. Why two and not one: in 18 runs, stopping after one such round
would have saved 18 of 64 rounds, and lost the round that shipped in 5 of them. Then the person is the last critic: show them ours beside the real pieces at
the size they'll meet them, ask what still gives ours away, fix that and run one more round. Their verdict outranks a
PASS. Why: blind critics catch defects well and predict taste badly, and the person's eye is the finest test the
climb has.

**What ships** is a guide a round tested, never the live `STYLE.md` or `PICTURES.md`, which hold the last climb's
fixes untested. A run stopped from outside (a usage limit, a deadline) ships the same way, from the rounds it scored:

```
Which guide ships?
├── One best round (beats_best in rounds/log.jsonl) → its frozen rounds/rN/STYLE.md and PICTURES.md
├── Two rounds tie in score's order (blind-rounds.md, "Scoring") → the later one, when its fixes answer what gave the
│     earlier round's pieces away.
│     The scoring gives a tie to the earlier round, but the later guide carries the fixes the critics asked for
├── Two parts proven in different rounds that don't touch each other (the layout in one, where the pictures come
│     from in the next) → combine them, and write in LOG.md which round proved each
└── A rule the set's own count contradicts → recount it in the set and fix it, as blind-rounds.md's Climbing says,
      and mark it untested in what you deliver
```

- **What gave ours away is the climb's direction.** A tell the same-hand critic names on 2 or more of ours, or in 2
  rounds, becomes a fix in STYLE.md, or in PICTURES.md when it is in the picture: a step with a number and a why,
  never a rule about one subject. A tell on one piece belongs to that piece. Why: a fix for one piece is how a guide
  fills up with exceptions that make the next round's pieces worse.
- **A point that can be measured** (a size, a margin, a share) is fixed and checked with the kit, not with another
  round. Why: a round costs three makers and six critics, and a measurement costs one command.
- **Never edit STYLE.md or PICTURES.md while a maker runs,** never show a maker the refs or your notes, and never
  reuse a maker or a critic. Why: a maker who saw the refs copies them, and a critic who saw an earlier round isn't
  blind.

# Never

- **Never copy a reference piece's subject, words, layout or picture, and never give a reference image to an image
  model.** The essence travels as words and numbers, or the result is a copy.
- **Never put the source's name, signature, logo, watermark, handle or tagline on a piece.** Take the taste, never
  the branding.
- **Never commit or publish the refs, or a page or sheet that shows them.** They stay local, or private to the
  person who asked.
- **Never name an effect you haven't seen in a zoomed crop,** and never state a lineage fact you haven't read in a
  source.
- **Never judge a round yourself in place of a blind critic,** and never count a VOID round.

# Deliver

The breakdown:
1. Three lines: the look's name (and what else it's called), its essence in one sentence, and its 3 strongest rules.
2. The page: its path, or a private link when the person reviews on another device. Say its rules are measured, not
   tested.
3. One line offering the full run, and what it takes: rounds of agents, and an image model if the look has a
   picture.

The full run:
1. Three lines: the look's name (and what else it's called), its essence in one sentence, and the 3 rules a copy
   gets wrong.
2. The page: its path, or a private link when the person reviews on another device.
3. The paths of `STYLE.md` and `PICTURES.md`, and the last round's sheet: ours beside the real pieces.
4. One line for the proofs (how many, and what each critic listed), then one line per round: the verdict, how many
   of ours the same-hand critic caught, ours' mean rank against the real pieces', and what changed.
5. What the last critic or the person still says gives ours away, and anything that wasn't checked.
