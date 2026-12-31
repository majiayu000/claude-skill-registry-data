---
name: vision-model
description: "Choose the kind of model for a camera or picture feature and prove it with an honest exam."
when_to_use: "Use when an app has to recognise, find, measure or read something in pictures or camera frames, or before any vision model is trained; labelling itself is ac:label-hub."
---

# Vision model

Settle what kind of question the pictures must answer, try it without training, and measure that on pictures nobody tuned on. Train only what the exam shows is missing. The numbers here come from three projects: a driving aid with fixed cameras, a household inventory filmed by hand, and a pilot on photos of gym machines.

## 1. Choose by the question

| The app must | Start with | Not with |
|---|---|---|
| Name one thing out of a known list, from a photo | Claude choosing from the list, one sentence a kind that says what it is mistaken for; an embedding search shortens a long list to 20 | A detector, or training a classifier first |
| Find every thing, kinds unknown | An open detector (YOLOE prompt free), boxes ranked by its "is a thing" score plus size and name rules | Training it whole |
| Find a fixed set of kinds, live | A small standard detector (YOLO nano on a phone) | YOLOE: its makers say it does not replace training |
| Hold a frame or an outline round the one large thing being filmed | A frame drawn on the screen that the person fills; a trained small detector only when live arrows are needed | A detector taught on other things, or the platform's subject mask alone |
| Read a state from a fixed camera | A small network on fixed crops that gives numbers; the app decides with its own limits | A yes or no baked into the model |
| Recognise one of the user's own things again | Picture embedding (DINOv3 small) plus matched points | Names from an encoder |
| Follow a person | The platform's pose and person mask (ML Kit, Apple Vision) | An own model |
| Measure a length | Geometry with a known scale in view, or AR | A model that guesses centimetres |

Write down first: what the app does when the model is unsure, what one answer may cost in money and time, and whether the picture may leave the phone. Each of these can change the row.

## 2. Exam before model

1. Collect pictures as the user will really take them, from whole places, days or devices. Keep whole ones apart: frames of one drive, room or machine on both sides make the exam worthless.
2. Write the right answers and the pass mark into a file before any model runs, and note its hash. Leave doubtful pictures out of the score, and list them.
3. Truth that a model wrote needs a second source: the user, an inventory, a label on the thing. The blind sample in `ac:label-hub` is the way for many pictures.
4. Count things, not pictures. Ten photos of one machine are one case.
5. Test refusal too: remove the right answer from the list, and every mention of it in the other answers' sentences, and see whether the model says "none of these". Add real things that are not on the list.
6. A pass mark must be out of reach for a trivial answer. Score that one as well: always the commonest answer, always the middle of the picture, or for a body measure height and weight alone.

## 3. Try without training

Run at least two different ways on the same pictures, the cheap one included, and score them:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/score.py rows.jsonl
```

A row is `{"arm": "sonnet", "thing": "leg-press", "right": true}`. It prints the share right for each arm, averaged over things, with a 95 % interval. Overlapping intervals neither prove a difference nor rule one out; compare the arms thing by thing. All right on few things is weak proof: 20 of 20 shows at least 83 %, and a 90 % mark needs 36.

Reference result, 2026-12-31, 28 photos that show the whole thing, of 20 gym objects in one gym, 55 kinds, right kind among the first three, nothing trained:

| Way | Right | Right kind removed: says "none of these" | USD a photo |
|---|---|---|---|
| SigLIP2, studio pictures and text | 78 to 82 % | not asked | 0 |
| Haiku 5.5 | 88 % | 71 % | 0.0008 |
| Sonnet 5.6 | 20 of 20, so at least 83 % | 88 % | 0.012 |

- Picture and text together kept the right kind among the first 20 on every whole photo, but on only 14 to 15 of 20 close-ups: shorten the list only for photos that show the whole thing.
- Ask for a field `enough_view`. On 20 close-ups, which the table leaves out, Sonnet named 11 right; it set the field to false on all 9 it got wrong, and on 3 of the 11. It can start the "step back" guidance.
- Do not trust the stated confidence: 0.8 stood beside wrong answers. Let the person confirm the name.

Finding the machine in the same photos (23 whole machines, box right at IoU 0.7, the best box chosen with the truth known): YOLOE-26 with the words "gym equipment" l 18, m 11, s 7, n 1; picked by a rule without the truth, l has 11; "always the middle 70 % of the picture" 5 (but 20 at IoU 0.5, so 0.5 proves nothing there). A detector tuned on household things found none, it boxed parts. Apple's subject mask was clean on about 9 of 28. So the large open detector proposes boxes and a judge (Claude or the user) has to choose; its phone sizes do not replace training.

## 4. Train only then, smallest first

- Look at the misses before anything else. In the driving aid corrected labels gave the gain; a teacher network, varied input and harder negatives did not.
- Fine-tuning a pretrained open detector on pictures of few places (seven, all in one home, in the household project): solve only the last layer, which takes minutes on a laptop. Opening more layers or adding public pictures made it worse; the last layer's own gain was inside the noise, so expect little. It only gives boxes a new score and cannot move them: when no box fits the thing at all, train a small detector.
- Labels for a detector: let one or two large open detectors draw several boxes, and let a judge choose, as `ac:label-hub` describes ("When a detector draws and a model judges"). On 23 photos of gym machines the detector's surest box was good for 12. The judge settled 11, all right, and left the rest to the person; those 11 show 9 machines of one gym, which proves at least 66 %, not more. Boxes that only a judge chose are no exam: draw those of the exam yourself or let the user do it.
- Then a small network, then a larger one. One control and at most three trials that differ in kind. When a skill or script for training is installed on this machine, use it instead of writing one; run short jobs on the machine at hand and rent a card for long ones.
- Compare arms at the same number of false alarms, and fix how the threshold is chosen before the first training. Otherwise the threshold wins, not the model.
- Choose settings on held-out places inside the training data. Open the exam once.
- Write the rounds down: what changed, what it scored on the same exam, what is given up and why. Stop after two rounds without a gain larger than the spread between seeds.

## 5. Prove it on the device

- Compare the exported file's answers with the original's on the same pictures. 8-bit weights moved a network that measures distances by about 18 %. Compare through the output head that the device file holds: some detectors have two, and a training report may be about the other.
- Record what the camera saw and what the model said, and replay it on the Mac. In two projects that showed the faults the tables had hidden.
- A camera moved, turned or replaced is a new camera: measure again (recall fell to 0.30 in the driving aid).

## 6. Real pictures stay real

Never let an image generator redraw a real thing and show it as the user's photo.

## Keep it current

Model names and prices above are from December 2026: check them through `ac:librarian` when they are older than three months. When a project proves a line here wrong, change that line, with the number and the date. Project facts stay in that project.
