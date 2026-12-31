---
name: voice-casting
description: Beta. Cast the voices of a story with characters, and keep each one the same from the first line to the last episode. Covers building a character voice from two people (a real speaker underneath for the accent and acting, a designed voice on top for the sound), blind auditions, checking that two characters can be told apart, a record of who agreed, and a saved recipe. Use when a video has two or more speaking characters, when a designed voice has the wrong accent or a cloned one sounds like its owner and not the part, when a character must sound the same across a series, or when someone asks for voice casting, a voice audition, character voices or voice conversion. Not for one narrator reading a script (see docs/voiceover.md or /voice-clone).
---

# Voice casting

**Beta.** The method comes from one series with three characters, cast on one Mac. The conversion tool has also been tried on two
stock computer voices. No audience has judged the result yet.

## The idea

A designed voice often has the right sound and a weak accent. A clone has the right accent and sounds like its owner. Use both:

| | Gives | Comes from |
|---|---|---|
| **Source**, underneath | Accent, rhythm, melody and most of the pitch | A recording of a real person who agreed |
| **Target**, on top | The sound of the voice: age, grain, weight | A voice made from a description, or another person who agreed |

Clone the source, have the clone read the lines, then convert the result to the target. If someone can act the line, record them
and convert that instead: the acting carries over.

**Try the simple way first.** If a designed voice or a plain clone already suits the part, stop there.

## Steps

| Step | You make | It is done when |
|---|---|---|
| 1. The part | Three lines on each character: age, where from, how they talk. Then what sets each apart from the others | The owner agrees |
| 2. Permission | `agreed` filled in for every real person (`cast.json`, below) | It says who, when, and for what |
| 3. Candidates | Two or three targets for each part, on two or three sources, reading **the script's own lines** | Every word is right on two transcribers |
| 4. Blind audition | One page or folder where the files are called A, B, C | The owner has picked by ear, before seeing which is which |
| 5. Together | The two characters who argue most, in one real exchange | A new listener can say who is speaking with their eyes shut |
| 6. All the lines | Each line, with its length against its slot | Words right, fits, and the owner has heard it in the cut |
| 7. Lock | The recipe, the samples, the software and the lines, copied to the series' own folder and backed up | A second run from the recipe sounds like the first |

Ask the owner at steps 1, 4 and 6. You can measure a voice, but you can't say whether it is right for the part.

## Permission

- **No recording, no name and no agreement means no voice.** Write down whose voice it is and what they said yes to. "Use it in this series"
  is not "publish the recording".
- Don't cast a voice to sound like a real person who hasn't agreed, whatever the tool can do.
- Keep recordings, and the words spoken in them, out of Git and off review pages. Play only generated lines.
- **The cloud route uploads the recording**, and without R2 it can fall back to a public file host. Ask for that too and set up R2 first, or
  clone on your own Mac (`docs/voiceover.md`).
- A voice from a paid library comes with its own terms. Many don't allow cloning it elsewhere.
- A clip nobody can trace stays unused.
- Chatterbox puts an inaudible watermark in what it makes. Leave it in. Say in the credits that the voices are made with AI.

## Commands

Set up the converter once: `docs/voiceover.md`, "One voice on top of another". Local cloning is on the same page, with the cloud way to
clone if you have no Apple silicon. Put each line in its own `.txt` file in `scratch/cast/lines/`.

```bash
# 1. A target made from a description. Runs on your cloud GPU, and no recording is sent
uv run tools/qwen3_tts.py --design-instruct "A retired bus driver from Leeds, dry and quick" \
  --text "About ten seconds of anything they might say." --format wav --output scratch/cast/target.wav
# 2. The source reads the lines (Apple silicon)
scratch/voice-mlx/env/bin/python tools/voiceover.py --provider mlx --mlx-model scratch/voice-mlx/model \
  --ref-audio source.wav --ref-text "Exact words" --scene-dir scratch/cast/lines --mlx-seed 47 --json
# 3. The target goes on top
scratch/voice-convert/env/bin/python tools/voice_convert.py scratch/cast/lines/*.mp3 --target scratch/cast/target.wav --out-dir scratch/cast/driver --json
# 4. Pitch and melody of every candidate
uv run --extra prosody tools/voice_prosody.py measure scratch/cast/driver/*.wav
```

A target can also be any clean recording of 5 to 10 seconds that you may use.

## The recipe

Keep one `cast.json` for the series. Copy `cast.example.json`. It is a record you keep by hand: no
tool reads it. It holds, for each character: the source files with their exact words, whose voice
it is and what they agreed to, the target and the description that made it, the clone's settings and seed, and the converter's version and seed.
Change a voice by changing the recipe and making the lines again in a new folder. Never fix single lines by hand and leave the recipe behind.

## What we found

One production, December 2026. "Clips" are short lines of two to nine words.

- **The source decides the melody.** Converting a ten second recording directly, a lively source (pitch spread 3.4 semitones) gave 2.8 to 3.2 and a
  flat one (1.7) gave 1.7 to 1.8, with the same three targets. Short cloned lines varied much more (1.7 to 3.8, and 1.1 to 2.7). So fix a flat
  source (`voice_prosody.py expand`) before trying more targets.
- **Two characters on one source stay close in pitch**, whatever is on top. Measure the median of each over the final lines. Different speakers
  underneath should separate them better, which we haven't tested.
- **Don't shift pitch after converting.** Lowering 12 finished clips by 3 semitones made both measures of a clear voice worse on all 12, and
  the owner called it robotic. At 4 semitones, words blurred in four of eight lines.
- **Shifting before converting does little.** Lowering the clone 2 semitones lowered the result by about half of one.
- **Only the first ten seconds of the target are read.** Put the best part first. The tool says so when the file is longer.
- **Have the clone read several lines as one passage, then cut.** Very short lines typed on their own were often misread: 7 of 12 came
  back right on two transcribers.
- **The version that won had no pitch change after converting**, and was picked from 14 takes. Its reference and temperature had changed
  too, so we can't say which mattered most.
- **Respell names for the voice, not in the captions.** Try three spellings and listen. A transcriber writes odd names its own way, so its text
  can't settle them. Have a speaker of the language check.
- **Say who did what in the notes.** The pick that lasts is the one with a date, the owner's words and the take it came from. A stale "still
  open" in another file sent a later session looking for a decision that had been made.
- **Run one speech model at a time.** Several at once filled a laptop's disk with swap.

## Keep it for the whole series

The converter's package may stop being maintained, and a new version may sound different. Keep the environment, the weights and the recipe
together, and check they are in a backup that runs. Before each episode, make one old line again and compare it with the finished one by ear.
