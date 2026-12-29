---
name: transcribe-interview
description: Transcribe the recording of a job interview (phone dictaphone, Meet/Zoom/Teams export; m4a, mp3, wav, mp4) into text with speakers and timestamps through ElevenLabs Scribe (en, pl, uk, ru and 90+ more), file it under the vacancy in data/interviews/ and keep the original audio in the recordings folder. Also files a transcript the user already has as text. Use when the user hands over an interview recording or says "transcribe", "who said what", "there's a new recording in the inbox", including phrasings in other languages.
---

# Transcribe interview

**Read `data/interviews/README.md` first.** It defines the folders, the files of a call and
the format of `transcript.md`. This skill only holds the commands that make them.

`data/recordings` or the ElevenLabs key is missing → offer
the `setup` skill, its interviews part, and say how the key gets there: the user puts
`ELEVENLABS_API_KEY=…` into `data/.env.local` themselves. Never ask for the key in chat,
and never print it or that file.

## 1. Find the recording and its folder

- A path the user gives, or `data/recordings/_inbox/`; several files there → ask which is
  which. Never ask the user to rename or convert the file.
- The vacancy folder and `application.md`: README § Vacancy folder.
- `<date>-<type>/`: `interview-prep` may have created it; a folder for this call with no
  transcript yet → use it. The date comes from the user, the calendar or the recording.

## 2. Confirm the call

One message, before transcribing: your guess from the calendar or `prep.md` of which call
it is, who was on it and in what language. Wait for the user to confirm.

## 3. Transcribe

```bash
.claude/skills/transcribe-interview/scripts/transcribe.sh <file> --out <interview-dir> [--lang CODE] [--speakers N]
```

- `--speakers N`: the number of people on the call. Diarization gets much better.
- `--lang CODE`: ISO code (`en`, `pl`, `uk`, `ru`). Several languages → leave it out.
- Writes `transcript.source.json` and `transcript.md`, with speakers as `speaker_0`,
  `speaker_1`. An API error leaves an earlier result untouched.
- It costs $0.20 per hour of audio and the user's credits are limited. Before a batch, say
  the rough sum. Never add paid options (`--keyterms` and others). Transcribe the same
  recording again only after a yes: it also replaces the fixes in `transcript.md`.

## 4. Store the audio

```bash
.claude/skills/transcribe-interview/scripts/store-recording.sh <file> <interview-dir>
```

Copies the file unchanged to `data/recordings/` and puts the relative `recording.<ext>`
link in the interview folder. It refuses to overwrite a stored recording. Then a file from
`_inbox/` → `mv <file> ~/.Trash/`, and say so; a file from anywhere else stays.

## 5. Names

More speakers than people → offer to transcribe again with `--speakers`.

Work out who is who from the conversation, the calendar and `prep.md`. Show each one **with
the reason** ("speaker_0 is Anna, the recruiter: introduced herself at the start") and wait
for a yes. Then, from the interview folder:

```bash
tmp="$(mktemp -d)"
sed -E -e 's/^(\*\*\[[0-9:]+\] )speaker_0:/\1Anna:/' -e 's/^(\*\*\[[0-9:]+\] )speaker_1:/\1Daniel:/' transcript.md > "$tmp/before.md"
cp "$tmp/before.md" transcript.md
echo "$tmp"
```

Without timestamps the pattern is `^\*\*speaker_0:`.

## 6. Recognition errors

Scribe errs most on proper nouns and language switches (Cloud Code → Claude Code, "BAN" →
Bun). Fix them in `transcript.md` with `Edit`, one at a time, with the turn's time line in
`old_string`. **The candidate's answers are not rewritten**: only words the recognizer got
wrong.

Before fixing, read `data/interviews/terms.md` if it exists. It hints at spellings and is no
reason to replace a word: judge by what was being said.

Then show the list of fixes, with `<tmp>` from step 5:

```bash
diff <tmp>/before.md transcript.md
```

After the user has seen it and not objected, add new terms to `terms.md` by the README rule,
creating the file if needed.

## 7. Finish

Add the round to the table in `application.md`, and offer `interview-review`.

## A transcript that is already text

A platform export, a Meet transcript, text pasted in chat: no audio, script or key.

1. Step 1. Save the original as `transcript.source.<ext>`, unchanged.
2. Make `transcript.md` from a copy with a replace command written for that text, never by
   retyping it, and add the properties on top.
3. Steps 5–7.
