---
name: reel-craft
description: "Measured motion and craft rules for a 9:16 talking-head reel, from ideas in HeyGen's HyperFrames guides (motion.md, captions.md, review.md, measured on its launch films) with the B-roll ledger of Nate Herk's herk-edit-kit: how long a title holds, landed titles stay still, exits shorter than entrances, a dip before a hard cut, 30 to 55 percent of a big word behind the head with the face clear, no 3 s still stretch, one scene once, no blown-up or still B-roll. Use when you set title timing and motion, put a word behind the head, plan B-roll and cuts, or read the craft sense and b-roll ledger notes in the judge."
---

# Reel craft

Credits: HyperFrames by HeyGen ([heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), Apache-2.0): its craft checks (`packages/cli/src/utils/craftAudit.ts`) and its guides `skills/hyperframes/references/motion.md`, `captions.md` and `review.md`, whose numbers were measured frame by frame on HyperFrames' own films. Herk Edit Kit by Nate Herk ([nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit), MIT with the kit's use-permission notice): its footage ledger and the B-roll rules of its editing playbook. Read on 2026-12-06. The ideas are put in our own words and fitted to what Studio makes; no code or passage is copied. Studio's code for them is ours.

These are defaults. A reference the person gave, or what they asked for, wins for its own beat. Where a rule here meets one from the books (cutting, type, design), the book's skill says why; this one gives the numbers.

## Titles: how long and how they move

- **A line to read holds about 0.5 s plus 0.3 s a word.** A one- or two-word line may hold 0.4 s. The last line of the reel holds at least 2 s. Why: a viewer sees a line once, at full speed, on a phone. A line that goes before it is read is noise. Studio's titles echo the words being said, and a word that is heard is not read, so only the words on screen nobody says count toward that time. Check: `craft sense` (`unread`, `last line`).
- **The last word of a title needs a moment after it lands, 0.4 s or more, before the title goes.** Why: Studio builds a title word by word as it is said, so a title that leaves on its last word shows that word for a frame or two. Check: `craft sense` (`last word`).
- **A landed title stays dead still.** The motion moves to the next element, the camera or the world behind. Why: breathing, floating, creeping scale or a slow push on a title that has landed is the first thing that makes an edit look generated. Check: none.
- **Arrive slow, leave clean.** An arrival lands on a long ease-out. An exit is one motion, 40 to 50 percent shorter than its entrance, never slide, stop, then leave. Overlap: the next element starts when the last is 30 to 50 percent done. Stagger letters a frame apart, words 60 to 120 ms. Check: none.
- **Ease by role.** Arrivals land on a long tail (expo or power4 out), a camera move eases both ways, a zoom through or an exit speeds up into the cut. One ease on everything is the flat default. Check: none.
- **Size.** A title is 4 to 9 percent of the frame's height, quiet words 2.5 to 4 percent against hero words that fill 60 to 90 percent of the width, with one word in the accent colour. Studio's floors for small text are its own: `kit/caption-floor.cjs` and type sense's small title, the same 2.6 percent of the short side that HyperFrames uses.

## Behind the head

- **A big word behind the head reads best 30 to 55 percent covered.** Under about 15 percent it floats beside the head, over about 65 percent it is eaten. Studio lets the head hide up to 55 percent of a title (`kit/head-front.cjs` `MOST`, `cut.json` `behindMax`). Until 2026-12-06 it was 22 percent, which kept words floating clear of the head. Check: the head check on every frame and `kit/cover.py` after the cut-out.
- **The face stays clear.** No word goes behind the face from the eyes down, however little of it is hidden. That band starts 35 percent of the way down the tracked face (`LIMIT.eyes`). The place for a word behind the head is over the cap and the hair. Tried on the elk take: with the face clear, a word about as wide as the head reaches 30 to 33 percent hidden. A word twice as wide reaches about 23 percent before it crosses the eyes, so for a wide word the face is the limit, not the share. Check: the head check (`face`).
- Short words, a word's first letter and the small words of a title keep their own rules (three letters, the first letter, 12 percent): see the head-in-front topic in `skills/aigent-studio/topics/words.md`.

## Cuts and stillness

- **No more than 3 s where nothing on screen changes.** A cut, an edge of a B-roll shot, an effect, or a title coming or going all count. Running captions do not. Why: a stretch where only the captions move reads as dead. A long hold is fine when the line earns it; then say so. Check: `craft sense` (`still`). How often the picture should change on a line is the cut sense's job (`video-ai-skills/in-the-blink-of-an-eye`).
- **A hard cut that should read as meant can dip:** the outgoing frame darkens by about 40 percent for 3 frames before the cut. Cut at the fastest frame of a move, with matching direction and speed on both sides. Check: none.
- **Transitions have a cause.** Use 3 to 5 kinds in a reel, each started by something on screen. The torn-paper cut is one: its edge is made once and is the same on every frame (`kit/torn-paper.cjs`). The old tear was a few fixed waves with a hard edge and read as a glitch. Check: `tests/torn-paper.test.mjs`.

## B-roll

The ledger and its rules are in [broll.md](broll.md): one scene once, no footage blown up past what it holds, no still over the whole frame. Check: `b-roll ledger` in the judge.

## Reviewing a draft

- Write each problem as one line: `t=4.2s · where · problem -> exact change · what stays`, ranked P0 (breaks the read: unreadable, wrong, a tell in the hero shot), P1 (weakens it: a still stretch, a soft payoff, a jumping seam) and P2 (polish). Fix text first, then timing, then detail.
- Read the frames at phone width (360 px) as well as full size. A line that is fine on a contact sheet can be gone in 0.6 s.
- A watch test by a video model hallucinates effects. Check every complaint on real frames before you act on it (Herk Edit Kit's playbook says the same).
- A score finds nothing to fix on its own. Keep Studio's score as the gate, and give the lines above as the reasons.

## Gate rules

```gates
@score {"threshold":7,"rules":{"reading-hold":{"weight":3,"must":true}}}
reading-hold | beat | craft-sense | Retime the reading hold or add a change on the strongest word. | Allow reading time for unspoken text and a hold after the final word lands.
broll-min-hold | insert | broll-hold:broll-min-hold | Retime each supporting insert to the measured minimum hold. | Each detail needs long enough to register on screen.
broll-payoff-hold | insert | broll-hold:broll-payoff-hold | Retime the hero or payoff shot to the longer measured hold. | Give the visual reveal time to land before the next cut.
```
