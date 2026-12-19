---
name: motion-match
description: "Prove that a render moves the way its reference reel moves, frame by frame, and keep going until it does. Use after a Recreate draft or render, when the person says match it exactly, make it move like the reference, the timing is off, or asks is it the same. It measures when each piece of text comes in and goes out against the reference (within 0.08 s), shows reference, render and difference side by side, and says which pieces are off and by how much. It judges the text, not the face or the room."
---

# motion-match: prove it, do not say it looks about right

A render that copies a reference has to move like it. This skill is the loop that checks that with numbers and with pictures, and stops only when every row passes or after five rounds. The method follows [reanimate](https://github.com/NiazMorshed2007/reanimate) (MIT, Niaz Morshed): write down what moves, film both the same way, compare, fix the biggest miss, film again.

Work inside an aigent-talking-head checkout. The tools are in `kit/motion-match/` (notes in `docs/motion-match.md`). The strict judge runs the check for you on a Recreate render (the row "text motion"); this skill is what you do with its answer.

## 1. Say what "done" means first

Pick one level from what the person said and write it in your first message.

| Level | When | Must match | May differ |
| --- | --- | --- | --- |
| **motion-faithful** (the default) | "recreate this", "move like this", "same timing" | when each piece of text comes in and goes out (within 0.08 s), the order, the length of each move, the easing family | the words, the colors, the fonts, the face, the room |
| **pixel-faithful** | "exactly the same", "pixel for pixel" | all of that, and at most 2 % of the pixels in each text box different, and in the whole frame | nothing the person did not ask to change |
| **mixed** | "like this but with our own card" | the copied parts at one of the two levels | what they added, which you name and do not score |

A talking-head remake is almost always motion-faithful: a different person is on screen, so the whole frame can never match, and pretending it should pushes a render toward glows and outlines that hide a miss. Use pixel-faithful for a card, a plate or a type plate that is supposed to be the same.

## 2. Read the reference before you build or fix

The reference's breakdown has every frame logged (`teardown/<name>/frames.json`: where each piece of text is, from which frame to which). Write the motion down as rows, one per piece of text per move:

```
npm run motion-match -- timeline teardown/<name>/frames.json --video <reference.mp4>
```

Each row says when it starts, how long it takes and which easing fits (`easing_fit`), or only when it starts (`frames_log`). A row with "?" is not read yet: read the frames, do not guess. Look at the reference's contact sheet and read every sheet, not the first one. The easing lives in the middle frames. Note what does NOT move: a render that moves a word the reference holds still fails as much as one that misses.

## 3. Compare, the same way every time

Both videos are read at the same frame rate and size. For a render that recreates the reference:

```
npm run motion-match -- compare <reference.mp4> <render.mp4> --frames teardown/<name>/frames.json --out jobs/<job>/review/motion --sheets
```

- It scores each piece of text on its own box, so a different face or room changes nothing.
- It reports, per piece of text, the entrance and the exit: start, end, length, and the error against the reference in seconds. Over 0.08 s on the start, the end or the length is a fail.
- The offset is part of the error. "The whole render is 0.12 s early" is a fail, in either direction. Do not argue it away with alignment. If the person says a known delay is fine, pass `--offset <frames>` and say you did.
- `--mode pixel` adds the pixel limit.
- A render of a different length than the reference is compared with `--scale` (the plan's scale), and the report warns when the lengths do not fit.

Then open every sheet (`sheet-01.png`, ...). Red is what differs, the gold box is the text being judged, a red bar on the left of a row is a failing moment. The numbers say something is off; the sheet says what.

## 4. Fix the biggest cause, then compare again

| What the report says | Usual cause | Fix |
| --- | --- | --- |
| every piece of text late or early by the same amount | the cut or the take starts at another time | move the cut or the take, not each title |
| one title late | it is cued to a word said later | `set_word_edits` say on the word the reference has it on |
| a title comes in too fast or too slow | the entrance is another length | set the entrance to the reference's duration; use the row's easing |
| the clone has nothing where the reference has text | the word is not drawn there, or covered | see the judge's other rows (missing words, covered) |
| the exit is off | the hold is another length | `seconds` in `set_word_edits` |

Change one cause per round, render, compare. Keep each round's report and sheets: they are the proof.

## 5. When to stop

- Stop when every row passes and the last sheets look the same state by state. Say so with the numbers.
- Stop after 5 rounds with no progress on a row. Report the row, its last numbers and why (a font that moves the box, a take of another length, a move you approximated). Never loosen a limit quietly: if you think a looser one is fair, say which and why, and let the person decide.
- If the reference is inconsistent (a stretch cut from another take), say which stretch you left out.

## Rules

- Judge motion on the text, not the whole frame, unless the level is pixel-faithful and the content is a card or plate.
- No outline, glow or blur to hide a timing miss. Fix the timing.
- Never copy the reference's footage, voice or logo into the remake. This skill reads the reference; it does not reuse it.
- No em dashes in anything you write for the person.
