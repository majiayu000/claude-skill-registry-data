---
name: liminal-entities
description: How to design, build, animate, refine and review an entity (a horror) for the liminal advent calendar. Covers direction and mood, the motion language and how it changed, form realism inside the flat shading, per-entity biology (tentacles, eyes, bubbling masses, moths, hands, wheels), contact with doors and props, sound cues, the static and woken forms, interiors, budgets, verification from data, and the clichés to avoid. Use before touching any public/js/horrors/dayNN.js, when Robin gives feedback on how a creature looks or moves, when briefing an agent on a door, or when reviewing a horror before it goes to him.
---

# Liminal entities

Everything learned building the calendar's horrors, in one place. Robin's words are quoted with dates;
the rest is what those words turned into once tested. The detailed references are:

| Doc | What it holds |
|---|---|
| `docs/HORROR-CONTRACT.md` | the module shape, space and scale, static form, waking, contact, sound, interiors, budget |
| `docs/MOTION.md` | the researched motion language, the `kit.motion` vocabulary, the measured standards, the lab |
| `docs/REFERENCE.md` | animation craft and biology read at source (Harryhausen, stop-motion, horror performance, octopus arms, viscous flow) |
| `docs/EYE.md` | how the eye is built (`eye.js`) |
| `docs/SOUND.md` | the bed, the cues, the clichés kept out |
| `docs/PERFORMANCE.md` | frame budget, where the time goes |
| `docs/HORRORS.md` | the 24 doors: what each one does and its static form |

Read the contract and MOTION.md before writing code. This skill is the why and the judgement around them.

## 1. What an entity is for

Robin's first brief (2026-12-04): each door holds "a new eldritch horror ... each one animates and is
'present' for 3-5s before 'fading away' into a static form ... detailed, not horrible to look at, same
overall styling as our animations but this one can have curves".

Then the dial, in order:

- *"more liminal, less cartoonish movements, more sort of slow, deliberate, jarring, liminal, uneasy.
  shouldn't clip through things."*
- *"styling should be clean, not horrific looking but still unnerving to look at"*
- *"make all the entities a bit less 'friendly', though still give each a lot of character"*
- *"notch the liminal, unnerving dial up about 50%"*
- *"overall colour scheme should be somewhat colourful but very slightly nauseating, ancient, worn"*
- *"still a sense that everything 'belongs' to my site styling"*
- 2026-12-05: *"still retaining our shading style overall but increasing realism of form and structure"*

So an entity is **clean, flat-shaded, well-built and wrong**. No gore, teeth, blood or slime. No cute
proportions, round eyes with highlights, smiles or waving. The unease comes from structure that is
believable and behaviour that is not: it is already watching, something bends the wrong way, a part
moves while the rest is dead still, symmetry breaks.

## 2. Form: real structure inside the flat look

The shading stays: flat palette colours, matte, lit from the top left, faint prints on big faces, one or
two palette colours per creature plus bone, ink and amber. What changed on 5 Dec is the **form**. A
flat-shaded thing reads as real when its structure is right, so build the anatomy and let the shading
stay simple.

- **Build the parts the real thing has**, at the scale they would be seen: a tentacle has suckers in two
  alternating rows that shrink towards the tip, a taper, a paler underside; a hand has knuckles, creases
  and nails, not rods (day 7's fingers were plain rods and read as a toy); an eye has a cornea, an iris
  under it, a limbal ring and lids with thickness.
- **Silhouette first.** At the calendar's framing a door is a few hundred pixels across. Detail that
  never changes the outline or the light is wasted triangles; detail that breaks the outline (a sucker
  rim, a knuckle, a lid edge) is worth it.
- **Volume behaves.** Soft tissue keeps its volume: what stretches thins, what shortens thickens. A
  flat colour cannot hide a limb that inflates as it grows.
- **Realistic, not cartoon.** Day 6's moths came back as cartoons (round bodies, symmetrical spots) and
  went back again. Take proportions from the real animal, then make one thing wrong.
- **Weathered in the site's diagram language**, not photographic grime: hatching, prints and flat
  stains, as on the container and doors.

## 3. Motion: how it got here

The language moved through four rounds. Each round was a correction of the one before, so knowing the
path stops you sliding back.

1. **Too fluid and friendly** (4 Dec): *"a lot more sharper movements, jarring easing - though
   standardised so everything feels similarly themed ... genuinely unsettling ... not cliched"*. Answer:
   the researched vocabulary in MOTION.md (no anticipation, tip-led limbs, yanks, saccades, jo-ha-kyū,
   one ease end only).
2. **Too many pauses** (5 Dec): *"simulating stop motion but with computer gfx ... some mix of jerkiness,
   some smoothness ... aesthetically pleasing, still unnerving (exceedingly)"*, *"too many larger
   pauses"*, and movement *"matches e.g. bulk of a specific arm"* with parts in front and behind that
   *"complement"* each other. Answer: smooth body under stepped limbs, `mass()` timing by thickness, one
   short dead stop, counterpoint between overlapping parts.
3. **Too jittery** (5 Dec): *"too jittering right now, looks almost intentionally broken. still needs to
   look smooth in terms of 'someone artistic has thought about how best to move this at every 1/30th of
   a second'"*. Answer: stepping and boil became seasoning; the J1 to J3 smoothness checks went in.
4. **Too samey** (5 Dec): *"more degrees of motion ... the tips of arms kinda reaching out, flapping
   around, some arms reaching round, others curling ... very little variety in motion across the
   board"*. Answer: a repertoire per limb and the V1 to V4 variety checks.

What it is now, in one breath: **every frame is a chosen pose on a designed arc; the path is smooth; the
wrongness is in what moves, when, and in which order, not in noise.** Accents (a snap, a held frame, a
yank, the one dead stop) are rare enough to land.

### The rules that hold

- **Pose at 30 fps in your head.** Ask of each 1/30 s: is this a pose I would choose? Two frames apart,
  the points should lie on an arc. If a point reverses from one step to the next, that is jitter.
- **Something always moves**, and the creature has one short dead stop (0.2 to 0.6 s) at most.
- **Bulk sets the timing.** Thick roots slow, smooth and late; thin tips quicker and lighter. Weight is
  shown by lag, not by stepping.
- **Parts keep different clocks**, seeded per part, so no two limbs act together.
- **No anticipation, no overshoot, no springy settle** on the creature. The room springs (the boards
  concertina and spring back); the creature never does.
- **Front leads, back answers.** Where parts overlap on screen, the front one accents first and the one
  behind answers a few frames later, never on the same frame.
- **Eyes fixate and jump.** Drift and microsaccades while staring, a saccade for the big moments, no
  glides.
- **One big move per performance**, gathered slowly and ending at once (jo-ha-kyū).
- **Begin in the first half second**, even if small.
- **The settle retracts along the way it came** and lands exactly on the static form.

### Variety across limbs

Give each limb its own job, so at any second at least three different kinds of action are on screen:

| Action | What it looks like |
|---|---|
| reach | the tip extends towards something (the viewer, the lamp, the sill), the arm thinning as it lengthens |
| withdraw | it pulls back, thickening |
| curl / uncurl | a coil rolls along the arm from the tip, or unrolls |
| sweep / reach round | the tip arcs round an obstacle or the box wall, feeling its way |
| flap | the loose end swings and reverses, light, driven by the arm behind it, damped by the water it is not in |
| hold | pressed to a surface, suckers attached, only the rest of the arm moving |

Neighbours should not do the same action at once, and should not move alike. Seed the choice per limb,
give each a different period, and make sure the performance uses five of the six. The analyser's V1 to
V4 check this.

### Reference performances

Read in `docs/MOTION.md` and `docs/REFERENCE.md`. The ones Robin has named:

- **Sadako, *Ring* (1998).** Rie Inō walked backwards jerkily and the film was reversed: every motion
  ends where it "should" begin. Use it for a crawl or an emergence where the effort is in the wrong
  place.
- **Ray Harryhausen's skeletons** (*Jason and the Argonauts*, 1963; *The 7th Voyage of Sinbad*, 1958).
  Hand-posed frame by frame, each skeleton with its own character inside a crowd, and the small
  unreality of stop-motion that made them feel alive and wrong. That is the target texture: crafted,
  every pose chosen, not simulated. The technique notes are in REFERENCE.md.
- Javier Botet in *Mama*: a body floating on a rig with its limbs yanked by someone else. Robert Morgan:
  "alive and dead at the same time". Spider-Verse and *The Lego Movie*: frame rates chosen per part and
  per moment, every frame solid.

### What the craft research adds (docs/REFERENCE.md, 5 Dec)

Paraphrased here; the quotes and sources are in REFERENCE.md. Check a quote against its page before it
goes anywhere public, since some came through a summarising fetch.

- **Fixed rates per part, changed only at a break.** Hobie in *Across the Spider-Verse*: jacket on 4s,
  body on 3s, other parts on 2s, the guitar slower still, and a sudden change of rate pops. So: body 3
  to 4 frames a pose, limbs 2 to 3, tips 1 to 2, loose hanging parts up to 6, held for the whole
  performance and changed only at the one big break.
- **Smear the step, don't cut it.** Go-motion was invented because plain stop-motion strobes. Move to
  the next pose over the last 20 to 35% of a hold, or sample two or three poses per frame. Keep hard
  cuts for yanks and snaps. This is the main cure for "intentionally broken".
- **Harryhausen's skeletons:** seven figures, each with about five appendages moving on their own, so
  some 35 movements to keep in step, sometimes only about 13 frames a day. Give each limb group about five
  independently clocked channels with seeded key poses at unequal gaps (0.15 to 0.7 s).
- **Holds stay alive.** He filled waiting time with small movement. While a part holds, run a micro
  layer on another clock at 0.5 to 2% of the limb's length. The one dead stop is the only dead hold.
  (This replaces MOTION.md rule 3's ban on the moving hold for everything but that stop.)
- **A little unreality is the point.** Harryhausen thought making things too real could make them
  mundane. Keep the crafted stepping, match light and grain to the room, and make the stepping the
  only unreal thing.
- **Contact first.** He counted frames against the actors' sword positions. Author the contact beats
  from the room's geometry (a 2 to 4 frame catch, then a slip) and fill the motion in around them.
- **A human gesture done wrongly.** A skeleton has to move as you expect a person to. Give each
  creature one recognisable gesture and run it through a joint that bends the wrong way for 3 to 6
  frames (Botet).
- **Butoh tempo for the body.** Slow, hyper-controlled, driven by an image. Give the thick body an
  uneased drift under 0.15 body lengths a second, and give each limb a named image to drive it (pour,
  pulled on a thread, wilt), so no two limbs have the same driver.
- **The light can move too** (the Quays): a key-light drift of a few degrees and a stepped flicker on wet
  highlights make the space feel alive around the creature.

## 4. Per-entity considerations

Before building, write down for your creature: what it is made of, how much it weighs, what drives it
(muscle, pressure, gravity, something outside), what it touches, and what one thing about it is wrong.
The sections below are those answers for the types built so far.

### Tentacles (day 1, and any arm)

An octopus arm is a **muscular hydrostat**: no bones, a constant-volume core of muscle that acts on
itself.

- **Three muscle groups and what each does**:
  - Longitudinal muscle shortens and bends the arm.
  - Transverse muscle squeezes it thin and so lengthens it.
  - Oblique muscle twists it.

  So reaching thins the arm and pulling back thickens it, and an arm can twist along its length as it
  curls. Volume conserved: radius roughly scales with 1/√(length change).
- **A real reach propagates a bend from base to tip** (Gutfreund and colleagues): muscle activity leads
  the bend by 200 to 300 ms, and the bend crosses the arm in 1 to 2 s. In code, a front
  `u(t) = clamp((t - t0) / T, 0, 1)` with T 0.8 to 1.6 s and a soft width of 0.15 to 0.25 of the arm.
  The reach is stereotyped, so write one reach function and vary its parameters per limb. Fetching
  forms a temporary elbow, as if the arm had joints. Use both as moves in the repertoire. The tip-led pull
  (MOTION.md rule 5) is the wrong-feeling accent against them. Mix them, never all one.
- **Suckers**, in two alternating rows, large near the root and tiny at the tip. Each has a rim
  (infundibulum) and a cup (acetabulum). Tramacere's proposed sequence:
  1. The rim flattens on the surface.
  2. The cup draws in to make suction.
  3. A bump seals the opening.
  4. The sucker holds with no effort.
  5. Circular muscles let it go.

  The paper gives no durations, so these frame counts are ours: flatten 3 to 5 frames, seal 4 to 8,
  hold dead still, release in a 2 to 3 frame pop with the rim flaring. Along a holding arm the suckers attach and let go **one by one in a ripple**, not all at
  once. Suckers turn on their short stalks to face the surface they are reaching for. On a free arm they
  pulse slightly out of step with each other.
- **Underside paler, top darker**, two flat colours. Skin can show faint rings or papillae as prints.
- **The loose tip** is the most expressive part: it curls, tests, flicks, hesitates. Give it its own small
  clock on top of the arm's.
- **Contact**: an arm on a surface flattens a little along its contact, suckers cupped; dragging it
  pulls the suckers off in sequence (a `wet` cue each few).

### Eyes (day 1, day 2, and anywhere an eye appears)

Robin, 5 Dec: *"well structured, research best approach, should look genuinely unnerving, good quality,
very well modelled"*, *"depth in the eye too, make it almost shimmer like a cats eye"*. The build is in
`eye.js` and docs/EYE.md. Use it; don't hand-roll a sphere and a disc again.

- **Layers with real depth**: sclera, a clear cornea bulging over a recessed iris (so the iris shifts
  against the cornea as the eye turns: parallax), the limbal ring where iris meets white, iris fibres
  radiating to the pupil, the pupil a hole into dark, lids with thickness and a wet edge.
- **Cat's-eye shimmer**: a tapetum behind the retina throws light back when the eye faces the lamp or
  the pointer, so the pupil glints from within at certain angles, not always. A slit pupil that widens
  and narrows slowly (half a second or more, never a snap) with the light.
- **Unnerving, not cute**: no catchlight highlight drawn on, no big round iris. Too large or too many,
  in the wrong place, already looking at you when the door opens. A blink that is wrong: too slow, from
  the side (a nictitating membrane), or one lid only.
- **Motion**: fixation drift and microsaccades while staring, saccades between targets, the pupil
  tracking the pointer when woken (`kit.follow`).

### The bubbling mass (day 2)

Robin, 5 Dec: *"bubbling mass grows way too linearly"*. A mass that grows at a constant rate reads as a
progress bar. Real viscous stuff never does that: it is pushed in pulses, resisted by its own skin and
pulled down by its own weight.

- **Growth comes in surges.** Something inside pushes. Model growth as a sum of a few seeded surges of
  different sizes and lengths, each gathering slowly and ending quickly (jo-ha-kyū), with **stalls**
  between them where the mass only settles and slumps. The volume curve is a staircase of uneven,
  softened steps, not a ramp. Surges are local: one lobe swells while the rest sags.
- **It spreads, and the spreading slows down.** A viscous blob spreading under its own weight moves fast
  at first and then ever slower. Huppert's law for a fixed volume V:
  `R = 0.894 (βV³)^(1/8) t^(1/8)` with `β = gΔρ / (3μ)`, height profile `(1 - (r/R)²)^(1/3)`. The front
  reaches about 63% of its final radius in the first 2.5% of the time, so an unfed mass stalls almost at
  once. Feed it in pulses every 0.3 to 0.6 s, each one restarting a fast-then-stalling front. Use the
  profile for the shape of each lobe.
- **Gravity shapes it.** Small blobs stay round (surface tension wins); big ones flatten and sag. Over
  the sill it bulges behind the edge, held, then a tongue breaks over (the `caught` pattern) and runs
  down the face, fast at first and slowing as it thins. The front of a sheet splits into several tongues
  of different lengths, never one even curtain.
- **Drips neck.** A drip hangs and lengthens, its neck thins slowly then faster and faster, and it
  pinches off in one or two frames. The thread left behind snaps back up. The drop falls or, being
  viscous, stays attached by a thread.
- **Bubbles have a life**:
  - They nucleate under the skin, out of sight.
  - They rise as a dome that grows slowly.
  - They hold for a beat with the skin stretched thin.
  - They burst in one or two frames. In mud (Rudolph and colleagues, 2024) the cap thins, several holes
    open at once and the film retracts at metres a second, so on screen it is a hard cut of 3 to 7
    holes. The animation is in the next 2 to 6 frames, as strings of the film collapse.
  - They leave a crater that relaxes back over a second or so.
  - Neighbours merge before bursting.
  - Big bubbles are slow and rare; small ones are quick and frequent.
  - Never on a fixed beat.
- **A skin.** Slumping wrinkles it; a surge stretches it smooth. That change of surface is worth more
  than any bubble count.
- **Viscosity is the character.** Slow to start, slow to stop, no splashing, no bounce. When a surge
  ends, the mass carries on oozing a little.
- **Sound**: `wet` on bursts and on a tongue breaking over the edge, a low `thud` on a big slump, rare.

### Moths and insects (day 6)

Real proportions and wing venation, flat-coloured. No cartoon bodies or symmetrical "eye" spots drawn as
targets. Wings beat on a held, uneven rhythm with long glides between. They fly towards the light, so
the lamp and the pointer are what they circle and bump.

### Hands and fingers (day 7)

Knuckles, joint creases, nails, a tendon line on the back, fingers of different lengths. Joints bend
one way only. The wrongness comes from too many joints, or a joint that bends back, or from the count.
They should not look like rods.

### Wheels, rings and vast forms (day 13 and the elders)

The "biblically accurate angel" (nested rings covered in eyes) is a cliché now; so is a wheel that reads
as a molecule model or Saturn's ring. If a door uses rings, they need a structure of their own: what
holds them, what they grind against, why they turn.

## 5. Contact

Robin, 4 Dec: *"should look very much like they're making contact with things, even the door, eg.
brushing past the door should concertina it inwards a bit more etc, springing back a little as it
eases"*.

- Nothing passes through anything: the boards, the lip, the cavity walls, the face, its own other parts.
  Clamp with each part's radius, not its centre line.
- Pressing the boards calls `kit.touch` (or `kit.keepOut(v, r, press)`); the door gives and springs
  back. That spring is the only spring in the scene.
- Props in the interior respond through `kit.interior` (the bulb swings, a jar rocks). A part that
  reaches a surface catches there for a beat, then slips (`caught`).
- Static forms stay clear of the folded board stack on the left of the opening.

## 6. Sound

Each horror cues its own small sounds with `kit.cue(name, {p, strength, bulk})`: `tick`, `snap`,
`thud`, `scrape`, `wet`, `creak`. Rules:

- Cue the accents, not the motion: a snap gets a cue within 2 frames, a smooth reach gets none.
- At most 8 cues in any second, and minor cues share a budget.
- Sound follows bulk: a heavy part thuds, a thin one ticks.
- Clichés kept out: stingers, choirs, voices or breathing, heartbeats, music boxes, risers, cathedral
  reverb. Opening a door takes sound away (the bed ducks); it doesn't add a hit.

## 7. Static and woken forms

- The static form is a cut-back version, recognisably the same creature (tentacles coiled to stubs, a
  mass sunk to a low lumpy puddle with a few frozen bubbles, an eye half shut), greyed. It is a pure
  function of `settle = 1` and must match after a reload.
- Hover wakes it: a few percent of growth, a few degrees of lean towards the pointer, 25% of colour back,
  eyes finding the pointer with a held stare then one stepped re-aim. It returns exactly to the static
  form.
- Clicking an open door replays the performance.

## 8. Interiors

Each door is a scene, not just a box (Robin, 4 Dec): some are dressed rooms with props and materials,
some open into impossible spaces (the corridor, the sky below, the cavern, the open sea, the shaft, the
other world). A beyond space must actually be built in depth with the `portalCard` technique. Don't
replace it with a painted backdrop: day 6's agent did that and it was sent back. A beyond space has to
read as deep: lit surfaces falling off with distance, scale cues, haze. Day 6's sky still reads as a
floor and day 14's shaft has no depth, which are the failures to avoid. Props are touchable and the
entity uses them.

## 9. Budget

About 150k triangles and 30 draw calls while present, a fraction when static. Instancing for anything
repeated (suckers, bubbles, scales). No allocation per frame. No texture files. Day 8 at 16 ms is the
cautionary case. Input must stay immediate: the door answers on the press, the punchy per-door click
covers any build cost.

## 10. Verifying

Behaviour is checked from recorded data. Screenshots are only for judging the look.

1. Lab: https://liminal-advent-calendar.projects.localhost/lab/motion.html?day=N to scrub, onion-skin
   and solo parts.
2. `node tools/motion/run.mjs N NAME`. The report scores the standards (S, J and V rows in MOTION.md),
   and it writes videos at real time and half speed and a frame sheet. Iterate until it passes, then
   watch the half-speed video as an animator would: is each pose chosen?
3. `node tools/clip.mjs N` and `--wake`: 0 hits.
4. `node tools/interiors/contact.mjs N`: the room is touched.
5. The static form unchanged after a reload.
6. In the scene at https://liminal-advent-calendar.projects.localhost/?all&reset&day=N.
7. Hand-over line in MOTION.md: what changed, the numbers, what is still open.

A passing report is necessary, not sufficient. Robin judges by watching. If the numbers pass and it
still looks broken, mechanical or samey, the standard is missing something: say so and propose the
measure.

## 11. Working with agents and Robin

- Days 1 to 3 go to Robin before the pattern spreads to the rest. A new idea about form or motion goes
  through day 1 first, then 2 and 3, then the batch.
- Brief agents with this skill and the relevant doc sections. Ask them to build what was asked, not a
  cheaper stand-in (a painted space, a rod for a finger), and to say when they could not.
- Robin's feedback goes into CLAUDE.md's Learnings, verbatim and dated, and into this skill when it
  changes how entities are made.
- Commit each step with explicit paths, push, keep the hand-over current, so work can be stopped at the
  usage cap and resumed from master.
