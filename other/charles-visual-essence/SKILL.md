---
name: charles-visual-essence
description: "Extracts the visual essence of an aesthetic from real examples (a creator's posts, a board, a site, a set of images): names the look and each effect, measures what makes it work, then proves it with new pieces that blind judges can't pick out from the originals. Use to reverse-engineer a style, break down a vibe or study a reference. A poster in one of charles-create-graphics' looks goes there."
compatibility: "python3 with Pillow and NumPy for kit/essence.py; ffmpeg for video frames. Google Chrome or Chromium to render pieces made in HTML and to screenshot sites. Proving the essence needs subagents (the Agent tool), and an image model in the session when the look's pictures are photographs or paintings it can't source."
---

# Goal

The visual essence of a body of work: the few decisions that make every piece look like it belongs, named in the
field's own words, measured, and proven. Proven means a fresh agent given only the written essence makes new pieces,
on subjects the set never had, that a blind critic can't pick out from the originals. A breakdown ends in a page that
teaches what the look is and why it works, with zoomed crops as evidence. A full run adds `STYLE.md`, the guide a
maker follows, climbed round by round until it stops improving.

Why both halves: a description nobody has tested is an opinion ("moody, cinematic lighting" is how generated pictures
end up looking generated), and a copy made without understanding is a costume that has the props and misses the
decisions.

This skill extracts and proves. One poster in a look charles-create-graphics already has is that skill's job, and a
colour critique of one piece is charles-color-analysis'.

`<skill>` is this folder and `<kit>` is `<skill>/kit` (`<kit>/README.md` lists every command). `E` below means
`python3 -I <kit>/essence.py`, written out in full in each command. Work in `essence/<slug>/` in the current project,
or where the person or the project's instructions say: `refs/` (the set), `work/` (sheets, crops, measurements),
`naive/`, `essence.json` (the one data file), `STYLE.md`, `page/`, `rounds/`, `keys/` and `LOG.md` (one line per
decision, with the time).

# Steps

```
What do they want?
├── To know what it is: its name, its effects, why it works ("what's this style called", "break down this vibe")
│     → THE BREAKDOWN: steps 1 to 3, then the rules as what holds in at least 80% of the set, each with its number
│       (step 4, items 3 and 4, without naive pieces), then `E check` and `E page`. No STYLE.md and no rounds. Mark
│       the rules "measured, not tested", and end by offering the full run
└── To make pieces in it: recreate it, a guide, "make my own", a new look for another skill to make
      → THE FULL RUN: all seven steps
```

Why the split: the rounds cost an hour or more of agents, and only someone making pieces needs them. For them the
rounds are the point, because they find the decisions nobody sees by looking: first copies that follow every written
rule still look wrong beside the originals.

## Run it in short steps

A full run is many agents, and most of what it costs is agents re-reading their own conversations: an agent reads
everything it has seen again at every step, so one that lives through all the rounds pays for round 1 in every round
after it. A run whose lead agent held all its rounds spent more on that lead than on all its makers and critics.

- **No agent outlives its step.** The study (steps 1 to 6) is one agent. Each round of step 7 is one fresh round agent
  that freezes the guide, launches the maker, builds the blind set, launches both critics, scores, climbs, and replies
  in under 150 words. State lives in files (`LOG.md`, `STYLE.md`, `rounds/log.jsonl`), so the next agent reads where
  the run stands instead of remembering it.
- **Look at the smallest image that answers the question:** the phone copy for layout and hierarchy, a crop for
  texture and small type, a full-size file only to measure. Never open a sheet to check one piece, or an image to see
  that it exists. Why: every image stays in the conversation and is paid for again at every later step.
- **One script, not twenty commands,** for a chore across many files (crops, probes, sheets, renames).
- **Nothing that waits for a person:** no prompts, logins or approvals, and never delete a path built from a
  variable. Why: a run that stops for an answer nobody gives holds its agents for hours.
- **Parallel runs share one usage limit.** Eight long-lived runs at once have spent a five-hour limit in two hours:
  give each run one maker or one pair of critics at a time, and add runs while the limit holds.

## 1. Gather the set

```
What did they give?
├── A creator, an account or posts → their finished pieces, newest and most shared first. X posts:
│     E fetch <post-url>... --out refs. Other sites: save full-size files through a browser, or ask for them
├── A board or a mixed folder (Pinterest, Are.na, Cosmos, screenshots) → only the pieces that share one look.
│     Split a mixed board into one set per look and ask which to do first
├── A website or an app → each distinct screen at 1440x900 and 390x844, and site.js's digest of each
│     (references/looking.md, "Websites")
├── A video → a still at every cut (E frames <video> --scenes 0.3 --out refs/frames) and each shot's length
├── One image → say that the essence of one piece is mostly that piece, and ask for 7 more by the same maker or in
│     the same look. Without them, go on and mark every rule "from one piece"
└── Only a look's name ("Y2K chrome") → its canonical pieces from primary sources (the makers' own sites, museum
      collections, archives), each with its source. Never a mood board of copies
```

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
2. **The set's numbers.** `E set refs --json work/set.json`. Read across the rows: a column with a narrow
   range is a candidate rule (every piece 3:4, near-black in all of them, 45 to 60% flat ground).
3. **Every piece**, at full size, then every surface that carries texture or small type at 3x to 8x (`grid` to find
   the boxes, then `zoom` and `probe`). Record it in `essence.json` → `pieces`, axis by axis
   ([references/looking.md](references/looking.md) has the axes and how to measure each).
   - An effect is named only from a crop someone looked at. Its `seen` says what the eye sees in the crop, and
     `probe` gives the numbers wherever texture is the question. Why: on a contact sheet, film grain reads as
     halftone and a one-ink print reads as duotone.
   - For each confusable group in [references/effects.md](references/effects.md), record in `checked` what you
     looked for and didn't find.
4. **More than 10 pieces:** tag in depth the 12 that span the set (its darkest and palest, each kind of picture, each
   layout), in batches of 6, one tagger agent per batch (it gets looking.md, effects.md, the kit and its pieces).
   Then a fresh checker per batch, whose job is to disprove each tag from the crops and the probe numbers. A tag
   stays only if the checker can't disprove it. Count every rule across all the pieces, from the wall and from crops.
   Why: one agent tagging 30 pieces drifts, a second look that tries to disprove catches the misreads, and a rule is
   a count across the set, which doesn't need every piece tagged in depth.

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

## 4. Find the rules: make the naive versions and compare

1. **Make 2 naive pieces** on subjects the set doesn't have, before writing a single rule, and save them to `naive/`:
   - **n1**, from one line: "a <medium> in the <look's name> style about <subject>", and nothing else;
   - **n2**, from a description written by looking at one real piece once (composition, camera angle, light, colour,
     texture, style), with the subject swapped.

   Make each as well as the medium allows: code for type and layout, an image model for pictures. Why: these are the
   two ways people usually copy a look, and an essence is worth writing only where it beats both.
2. **Compare.** Each naive piece beside the real piece nearest to it, same width, at feed size and at 3x. List every
   difference in this order:
   1. the largest type's size and weight;
   2. type spacing (tracking, leading);
   3. ink and colour: the values, how many colours, where the accent repeats;
   4. the picture: kind, crop, camera height and angle, light direction and hardness, depth of field;
   5. empty space, and where the mass sits;
   6. edges, rules and marks;
   7. texture;
   8. the idea.
3. **Keep a difference as a rule** when it holds in at least 80% of the set (count it: "17 of 20") and a naive piece
   got it wrong. Delete what the naive pieces already got right: it costs the maker attention and changes nothing.
   Why: the decisions that make a look are the ones a capable model misses, and everything else it already knows.
4. **Write each rule as one line with a number and a why.**
   - Colour: OKLCH and hex with its share.
   - Type: size as a share of the canvas width, tracking in em.
   - Layout: shares and relations ("the subject sits in the lower third; 55% of the canvas is empty ground"),
     never coordinates.
   - Texture: as a recipe (grain σ 4/255 with clumping 0.6, on the darks only).

   Why: a rule without a number is read back as an adjective, and adjectives are how the naive pieces came out naive.
5. **What changes from piece to piece** goes in `variables`, with its range and what decides it (the subject, the
   idea). Why: rules taken from one piece make every new piece that piece, and three of ours that read as one
   template is the commonest way a round fails.

Keep the naive pieces: they are the same-hand critic's control in every blind round (step 7).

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

- `STYLE.md` is everything a maker reads. Its sections, and good and bad lines, are in
  [references/write-up.md](references/write-up.md). It stays under 150 lines. Why: a maker given a long guide
  averages it.
- Before round 1, STYLE.md answers every tell in blind-rounds.md's "Tells to answer before round 1" that the set
  contradicts, with the set's own numbers. Why: critics found those tells in the first rounds of every run, and each
  one found in a round costs that round.
- `E check essence/<slug>`, then `E page essence/<slug>`. Open `page/index.html` and read it as the person will.
  Fix what's wrong in `essence.json` and rebuild, never in the HTML. Why: one data file drives every section, so a
  fix there can't leave two sections disagreeing.

## 7. Climb: test the guide until it stops improving

Each round tests the frozen guide on new subjects with two blind critics, and what gave ours away becomes the next
fix. [references/blind-rounds.md](references/blind-rounds.md) has the maker's brief, both critics' prompts word for
word, the scoring and the record.

1. Freeze `STYLE.md`: copy it to `rounds/rN/STYLE.md`, and that copy is what the maker reads.
2. **A maker:** a fresh agent that gets only the frozen `STYLE.md`, the kit, and 3 subjects in a person's words, of
   the same kind as the set's but never one it had, chosen to span `variables` (a dark piece and a pale one, say). It
   makes the pieces and reports what in `STYLE.md` was unclear, wrong or missing, by heading.
3. `E blind --real <4 to 6 refs> --ours <the maker's pieces> --weak naive/n1.png naive/n2.png --out rounds/rN/blind
   --key keys/rN.json`, adding `--match` when the originals are web or reel copies
4. **Two critics at once,** fresh agents that read only `rounds/rN/blind/`, each with its prompt from blind-rounds.md:
   - **the same-hand critic** tests the essence: told that most pieces are by one designer and some are copies, it
     picks the copies and says exactly what gave each away;
   - **the ranking critic** tests the quality: it ranks every piece for craft and wow.

   Why both: a piece can be beautiful and out of the look, and a critic ranking for quality alone has ranked copies
   above the originals they copied, and called the originals AI-made.
5. `E score --key keys/rN.json --rank "<ranking>" --called "<calls>" --caught "<same-hand picks>"
   --log rounds/log.jsonl`

```
What did score say?
├── VOID: the same-hand critic missed a naive piece or accused half the originals or more
│     → it can't see the look. Run one new same-hand critic on the same folder, its prompt pointed at the essence's
│       rules. A second VOID: score the round with the ranking critic alone (INCOMPLETE), climb from both critics'
│       notes, and go on. The person sees the best round at the end, never between rounds
├── FAIL → fix STYLE.md (below), then a new round: new maker, new subjects, new critics
└── PASS → one more round, with STYLE.md unchanged unless a critic named the same weakness on 2 or more of ours
```

**Stop** at two PASSes in a row, after two rounds in a row that don't beat the best one (`score` says so), or after 5
rounds, more only when the person asks. Then the person is the last critic: show them ours beside the real pieces at
the size they'll meet them, ask what still gives ours away, fix that and run one more round. Their verdict outranks a
PASS. Why: blind critics catch defects well and predict taste badly, and the person's eye is the finest test the
climb has.

- **What gave ours away is the climb's direction.** A tell the same-hand critic names on 2 or more of ours, or in 2
  rounds, becomes a fix in STYLE.md: a step with a number and a why, never a rule about one subject. A tell on one
  piece belongs to that piece. Why: a fix for one piece is how a guide fills up with exceptions that make the next
  round's pieces worse.
- **A point that can be measured** (a size, a margin, a share) is fixed and checked with the kit, not with another
  round. Why: a round costs a maker and two critics, and a measurement costs one command.
- **Never edit STYLE.md while a maker runs,** never show a maker the refs or your notes, and never reuse a maker or a
  critic. Why: a maker who saw the refs copies them, and a critic who saw an earlier round isn't blind.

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
3. One line offering the full run, and what it takes: rounds of agents, and an image model if the look is
   photographic.

The full run:
1. Three lines: the look's name (and what else it's called), its essence in one sentence, and the 3 rules a copy
   gets wrong.
2. The page: its path, or a private link when the person reviews on another device.
3. `STYLE.md`'s path, and the last round's sheet: ours beside the real pieces.
4. One line per round: the verdict, how many of ours the same-hand critic caught, ours' mean rank against the real
   pieces', and what changed.
5. What the last critic or the person still says gives ours away, and anything that wasn't checked.
