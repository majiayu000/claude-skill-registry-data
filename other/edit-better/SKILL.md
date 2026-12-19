---
name: edit-better
description: "How to edit a 9:16 talking-head reel so it says one thing clearly, from ideas in Jeff Bartsch's Edit Better: decide the outcome first, enter late, contrast and simplicity, where a cut lands, straight cuts over transitions, music that serves the line, the voice on top of the mix, titles and captions that never fight the speech, and a grade that matches. Use when you plan or check the pace, the opening, titles, captions, transitions, music, the mix or the grade, or when studio_judge has an edit sense note."
---

# Edit Better: say one thing, and let nothing get in its way

The ideas come from Jeff Bartsch, Edit Better (a working TV editor's rules, 74 of them), put in our own words and fitted to 9:16 reels of one person talking to the camera. We kept the rules that change a decision you make in Studio and left out the ones on workflow, folders, mindset and clients. Every rule has exceptions: the point is to know why a cut works, so you can do it on purpose. Where to cut and how much is in [in-the-blink-of-an-eye](../in-the-blink-of-an-eye/SKILL.md), which this book sends its readers to as well. The levels, the EQ and the grade in more detail: [mix-and-grade.md](mix-and-grade.md).

Studio measures the ones it keeps the data for by itself (kit/edit-sense). What it finds comes back from `studio_judge` as a note with id `edit sense`: warnings, never flags. Nothing waits on them, and the person never hears these names.

## Decide first

Settle these before the first cut, in this order; each one shapes the next:

1. **Outcome**: what they should feel, know or do when it ends. A new outcome changes every choice after it.
2. **Message**: the one thing it says. An effect is never a stand-in for having something to say.
3. **Who it is for**: one kind of viewer with something in common, never everyone.
4. **Where it plays**: a phone held close. Mediums and close-ups read; a small detail in a wide shot is lost.
5. **How**: the pace, mood and music that viewer expects, or a surprise you chose.

The person's point of the video (`point` in `get_edit`) is the message. When it is blank, find it in what they say before you plan.

## The rules

| Rule | Why | Checked by |
| --- | --- | --- |
| Know the take before you cut: read every line first (`get_lines`), then choose (rule 6). | An editor who knows the material makes fewer cuts, and each one is clean. | None. |
| Build on the backbone: in a talking-head reel it is the spoken lines. Put them in order first; B-roll, titles and effects hang on them, and nothing gets polished before the lines are right (rules 7, 9, 10). | Polish on a part that is cut later is wasted, and a reel built on its pictures loses its thread. | None. |
| Enter late: open on the first word that says something. A hello, a filler or quiet at the start goes (rule 18). | What comes first is usually the least needed, and a viewer who is not caught at once scrolls on. | `edit sense` late start (the first word after 0.6 s) and warm-up (a hello, a filler, "in this video", "today I want to"). |
| Show only what matters: the fewest shots and effects that tell it (rule 15). | Simple is harder to make and stronger to watch. | Nearest: `cut sense` more with less. |
| Explain enough: when in doubt, a little more (rules 16, 69). | A lost viewer leaves. A little too much only feels easy; too little feels like a bad video. | None. |
| Contrast: hold some shots and quicken others, quiet before loud (rule 14). | Anything constant (the pace, the loudness, the brightness) tires, and then nothing stands out. | `edit sense` even (6 or more shots whose lengths are all within a fifth of each other); `cut sense` busy and flat. |
| Reveal: a shot or a line that starts on one thing and opens to more, or something set up early that a later line turns (rule 17). | People lean in to find out, as long as the surprise is real. | None. |
| Direct the eye: motion pulls hardest, then faces and eyes, then a spot of colour or one thing on a plain ground; picture beats sound. Across a cut, keep the eye where it already is (rules 12, 13, 43). | When the thing to look at jumps across the frame at a cut, the eye has to search, and the cut feels rough. | None. Studio keeps the face in place across its cuts and sets titles round the head. |
| Start a shot just before its action and leave as it ends: no dead air at the head, never into a word. Cutting into fast motion, give the eye 3 to 6 frames at the head to land (rule 21). | Arriving late cheats them of the change; arriving early is dead air. | None. Studio's cut points open just before the first sound and close just after the last, and Pacing takes out the quiet. |
| Cut on a pause: the end of a phrase or a sentence. A fast reel may cut at every phrase (rule 22). | A pause in the speech is a cut the ear has already made. | `cut sense` mid-thought. |
| Keep cuts away from the speaker's blink (rule 23). | They blink at the end of a thought; a cut on top of it is a blink twice over and feels wrong. A blink inside a shot is fine. | None: Studio does not read blinks. Look at the frames on each side of a cut. |
| Cut on the beat only for emphasis: the hook, a turn, a drop, or a flat stretch that needs a lift (rule 24). | A cut on the beat calls attention to itself; most cuts should not be seen. | `edit sense` on the beat (6 or more cuts, most of them on a beat). |
| Straight cuts for about nine in ten. A transition is punctuation: a quick cut is a full stop, a slow dissolve or fade lets an idea trail off, a flash with a hit is an exclamation. Keep a fancy one for a clear change of section (rules 25, 26). | A transition on every cut hides thin content, and none of them means anything any more. | `edit sense` transitions (more than one cut in ten has one) and no reason (one in the middle of a line). |
| A transition gets room: it and its sound never land on the start or end of a word (rule 27). | Two things in one spot blur both. | None. Studio's sounds dip under the voice. |
| Make the transition out of content when you can: a few half-second shots to show a process, the next shot's sound coming in under the last one, music that ends with its section (rule 28). | It moves the idea on without a visual crutch. | None. |
| Music is a player, not wallpaper: when it says something, give it room; under the voice, keep it out of the way (rule 29). | Music laid under everything at one level says nothing. | None. |
| When in doubt, push the feeling the line already has (rule 31). | Far more viewers watch to feel something than to learn something. | None. |
| Music acts (it opens a section and says what it is about) or reacts (it comes in after a moment to say how to feel), and it starts, stops or changes where an idea changes (rules 32, 33). | A change in the music is a change in the story; in the middle of a line it pulls against the words. | None. |
| Fit the music to the reel, not the reel to the music. A strong hit within a second of a turn may nudge the picture to meet it. Cut music on the bar, so its pattern never stumbles (rules 34, 35). | The reel is about what they say, and the ear notices a beat that skips. | None. Beat sync moves punches, sounds and title entrances to the beat, never a speech cut. |
| The voice first: one steady level, everything else under it. When the words are hard to hear, lower the rest instead of raising the voice. A sung line against speech: move one into the other's pause (rules 37, 48). | The voice carries the reel; everything else is measured against it. | `edit sense` music level (the music less than 14 dB under the voice, Studio's punchiest pace). |
| Clean the voice: take out ums, false starts and long pauses, but keep a pause that carries feeling, and keep a breath whole (rules 38, 40). | Pauses kill pace, yet a held look can say more than words; a breath cut in half is heard. | None. Pacing never cuts a word, and cuts sit in the quiet after a breath. |
| Never change what they meant: Studio never reorders or splices spoken words to change what the speaker said. Lines are kept or dropped whole (rule 39). | Their words are theirs. | None. |
| Fill a gap in the sound with the room's own tone, never with silence (rule 41). | Real places are never silent, so a dead gap is heard as a cut. | None. |
| Choose the font on purpose (rule 42). | A default font says nobody cared. | None. Studio picks a pair and says why (`skills/aigent-studio/topics/font-pairing.md`). |
| A title is a visual event, like a cut: it comes in with a shot or where the eye already is, and goes out with the cut or half a second before it (rules 43, 44). | Two changes at once, a title leaving a moment before or after a cut, read as a rough edit. | `edit sense` title at cut (one that goes out within half a second before a cut, or up to 0.3 s into the next shot). |
| Captions: two lines at most, the second shorter; on as the word is said and off as it ends; held through a short pause; never a few frames into the next shot (rule 45). | Each caption is a visual event too; a clean one is read without effort. | `edit sense` caption lines; `word timing` in the judge for the timing. |
| Words on screen take the ear away: people read and stop hearing the line. Keep the words on screen to what is said, and when a line must be heard, nothing competes with it (rule 46). | The eye wins over the ear, and reading takes the attention listening needed. | `edit sense` read over talk (5 or more words on screen that are not said, while they talk). |
| Get the light right before the look: raise the middle (gamma), not the brightness, which turns the blacks grey; deeper blacks usually look richer (rule 51). | Correction comes first; a look on a bad exposure stays bad. | None. |
| Shots of one scene match: one finish through a line; a change of finish belongs to a change of scene (rule 52). | A colour that jumps in the middle of a thought reads as a mistake. | `edit sense` grade (the finish changes at a cut in the middle of a line). |
| Use the grade to steer the eye: the brightest, sharpest, most colourful part of the frame is where they look, so keep that on the face or the thing that matters (rule 53). | The eye goes to what stands out. | None. |
| Trust the first viewing, and if they read it differently than you meant, they are right (rules 64, 69). | The first watch is the one closest to theirs; a message nobody received was not sent. | None. Note what lands on the first watch of a draft and protect it. |

## An edit sense note

- Read its `what` and `fix`, and fix it in your next draft when that makes the reel better: start on the first real word, end a title on the cut, take a transition off the middle of a line, bring the music down.
- What the person asked for, or a reference they copy, wins: a transition, a loud bed or a title they picked stays, and so does the note.
- Tell them what they will see or hear, never a rule: "the title now leaves with the cut".

## Gate rules

```gates
@score {"threshold":7,"rules":{"pace":{"weight":3,"must":true}}}
pace | beat | edit-sense | Retime the hold, sound or transition to the change of idea. | Vary shot lengths with the argument and give each idea time to register.
```
