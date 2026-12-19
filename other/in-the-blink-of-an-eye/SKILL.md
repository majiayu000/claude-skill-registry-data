---
name: in-the-blink-of-an-eye
description: "Where to cut a 9:16 talking-head reel, and how much, from ideas in Walter Murch's In the Blink of an Eye: what a cut gives up first, a cut at the end of a thought, a clear change of framing or none, fewer and cleaner cuts and effects, pace that follows how heated each line is, and judging it as the audience will. Use when you plan or check cuts, beats, punch-ins, reframes, effects or pacing, or when studio_judge has a cut sense note."
---

# In the Blink of an Eye: where to cut, and how much

The ideas come from Walter Murch, In the Blink of an Eye (2nd ed.), put in our own words and fitted to 9:16 reels of one person talking to the camera. Studio measures four of them by itself (kit/cut-sense). What it finds comes back from `studio_judge` as a note with id `cut sense`: warnings, never flags. Nothing waits on them, and the person never hears these names.

## What a cut gives up first

When a cut cannot have it all, keep the top of this list and give up from the bottom:

1. **Emotion**: the line still feels the way they meant it.
2. **Story**: the point moves on.
3. **Rhythm**: the cut falls on the beat of the speech.
4. **Eye trace**: the eye lands where it already looks, on the face or the word.
5. **Planarity**: the person keeps their side of the frame and the way they face.
6. **Space**: the room, the light and where they sit hold together.

Why: a cut that feels right gets away with a broken rule lower down, and one that keeps every rule but loses the feeling fails. So move them across the frame to give a title room when the line needs it, and never trade the feeling of a line for a tidy frame.

## The rules

| Rule | Why | Checked by |
| --- | --- | --- |
| Cut where a thought ends: a sentence end first, then a comma, a colon or a real pause. Never inside a word, and never on a pause after a word that leans on the next ("the", "with"). | That is where a viewer would blink, so the cut is not felt. | `cut sense` mid-thought, on the cuts the edit puts in while the take runs on (a reframe, a cut pinned to a word). The storyboard's lines, and so the beats of the plan, end at a thought end by themselves. |
| A clear change of framing, or none: a quarter closer or more, or the same size. | Two framings of one face that are nearly the same size read as a jump, not as a new shot. | `cut sense` scale: a change of 3% to 25% at a cut, where a push-in ends counted. |
| Do more with less: fewer, cleaner cuts and effects. | Every change makes the eye start again; with too many, none of them lands. | `cut sense` more with less: over one cut or effect a second, over the whole reel. |
| Pace follows how heated the line is. Calm lines (a plain reason, a bridge, the ask) hold still; heated ones (the hook, a turn, a not this but that, the tagline) move. | The rhythm serves what the line feels, not a fixed beat. | `cut sense` busy (a calm line with a change every 1.5 s or faster) and flat (a heated line of 2.5 s or more with under one change in 3 s). |
| Stay a little ahead of the viewer: the word, the picture or the next shot comes just as they want it, never after. | Late feels slow, a touch early feels sharp. | Nearest: `word timing` in the judge (a word up to 0.4 s early, never over 0.2 s late). |
| On a phone the pace can run tighter: a 9:16 screen held close is read at a glance, and a face that never changes goes stale sooner. | The whole picture is seen at once. | None. Use it when you set the pace, never to put cuts on a calm line. |
| Judge it the way they will see it: forward, at normal speed, with the sound, once through. | A cut that looks fine frame by frame can feel wrong in motion, and the other way round. | None. Read the frames in order (`studio_watch` for one card), never one still alone, and let the person play the draft through before you call it good. |

## A cut sense note

- Read its `what` and `fix`, and fix it in your next draft when that makes the line better: move the cut to the thought end it names, make the change of framing clear or take it out, or take the weakest change off a busy line.
- What the person asked for wins: a cut, a zoom or an effect they picked stays, and so does the note.
- Tell them what they will see, never a rule: "the cut now waits for the end of the sentence".

## Gate rules

```gates
@score {"threshold":7,"rules":{"thought-end":{"weight":3,"must":true}}}
thought-end | seam | cut-sense | Retime the cut to the finished thought or move the emphasis to the emotional turn. | Emotion and story come before rhythm and continuity in the rule of six.
```
