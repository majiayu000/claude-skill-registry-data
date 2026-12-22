---
name: music-listening
description: "Use local signal analysis to turn an audio recording into time-aligned musical evidence: estimated tempo, beats, onsets, key, chords, chroma, timbre, loudness envelope, harmonic/percussive balance, stereo behavior, and optional monophonic pitch. Use before arranging, producing, or revising music from a reference; estimates are not human listening or verified transcription."
metadata:
  author: "USEAI"
  version: "1.0.0"
  license: "Apache-2.0"
  source: "https://github.com/devcui/useai-skills"
  backend: "librosa 1.0.1 + soundfile 0.14.0"
---

# Music Listening

Turn a song into inspectable evidence a text model can reason over. This is local signal analysis, not human hearing and not a semantic audio-language model. It measures what mathematical analysis can recover reliably and reports estimates as estimates.

## Run it

Use Python 3.12 in a dedicated virtual environment with the libraries in `requirements.txt`. The runtime is separate from the host agent. Do not install into the system Python or an environment used for other software.

```bash
$PYTHON -m pip install -r requirements.txt
$PYTHON scripts/listen.py "reference.mp3" -o "reference.evidence.json"
$PYTHON scripts/listen.py "reference.mp3" -o "reference.detailed.json" --window-seconds 2 --melody
```

Here `$PYTHON` means the explicit interpreter of that environment, never a bare `python` chosen by PATH. On the current Windows machine the prepared runtime is:

```text
& 'D:\MusicSkill\.listening-runtime\Scripts\python.exe' -B scripts/listen.py "reference.mp3" -o "reference.evidence.json"
```

That local path is an example, not a required install location. On other machines create a fresh Python 3.12 virtual environment and invoke its explicit Python executable.

Direct decoding was tested with WAV and MP3 only. M4A/AAC/MP4 are not supported by the tested libsndfile binding; convert them externally to WAV first if needed. Other formats are supported only when the installed decoder accepts them.

Use `--melody` only when the source is predominantly solo, sung, whistled, or another clear monophonic line. It is slower and can produce confident-looking wrong pitch on dense mixes. Use a new output path for every run; `--force` is required to replace a report, but the script always refuses to overwrite its input file. Without `-o`, JSON prints to standard output.

The tool does not install packages, download models, call a service, or alter the input. Missing dependencies produce exit code 3 and a clear message.

## Read the evidence correctly

- `schema: useai.music-listening.report/v1` identifies this report format.
- `source.sha256` binds the report to the exact input bytes. Keep it with the report and input path.
- `summary` contains whole-recording measurements and estimates. Tempo is `summary.tempo.primary_bpm` when present; beat times are `summary.beat_times_seconds`. Whole-recording key is `summary.estimated_key`, optional melody is `summary.monophonic_melody`, and detected onsets are under `summary.onset_analysis`.
- `windows` contains non-overlapping half-open time slices. Each `rms_dbfs` is computed from all samples in that slice, so a window containing only part of a note is still measured; an entirely silent window is null. `estimated_chord` is per window; `summary.global_estimated_chord` is only pooled chroma over the whole recording and is not its chord progression. Read several adjacent slices before saying that energy, density, harmony, or brightness rises or falls; one window is not a musical section.
- `engine_versions` records the installed implementations that produced the numbers. If an implementation changes, regenerate the report instead of comparing old and new reports as if they were identical measurements.

Every field is **signal-derived or an estimate**. `summary.tempo`, `summary.estimated_key`, `windows[].estimated_chord`, chroma peaks, timbre descriptors, and optional melody are algorithmic approximations. Librosa beat tracking may choose half or double the felt tempo. Noise-like or unstable material can cause tempo, key, and chord estimates to abstain; that is intentional. Krumhansl-style chroma correlation is a key estimate, not a transcription or calibrated confidence. Major/minor triad templates ignore sevenths, extensions, inversions, and slash bass. MFCC and spectral values are low-level descriptors; they do not identify an instrument or genre by themselves. RMS decibels are not LUFS. `overall_rms_dbfs` uses power across actual channels; `mono_mix_rms_dbfs` is after downmixing. Stereo mid/side energy is not a measure of production quality. HPSS is a separation heuristic, not stem separation.

Never write “I listened”, “I heard”, “sounds good”, “the melody is catchy”, “the vocalist is emotional”, or a similar first-person perceptual claim from this report. Write “the measured RMS rises…”, “the key estimate is…”, or “the spectral centroid is consistent with a brighter timbre; confirm by ear”. Absence of evidence is not absence of an instrument or technique.

## Understand a reference before producing

1. Run this skill on the reference. Save the input hash and report.
2. Optionally run `audio-to-midi` for an editable note and chord draft; it uses separate transcription tools and remains an estimate. Do not claim its MIDI is the original score. It does not transcribe lyrics.
3. Send the JSON summary and selected window rows to the composing agent. Ask it to write a short **evidence table**: feature, time range, value, confidence/limits. Keep measured numbers separate from musical interpretation.
4. Make a small number of testable musical choices from that evidence. For example: “RMS is higher at 1:20–1:34 than at 0:10–0:24, so test a larger return section” is grounded. “Key is A minor, therefore imitate J.D.K.” is not.
5. After rendering an original, analyze it with the same command and options. Compare like-for-like numbers and timestamps. Report deltas, not a similarity score. Tempo, key, and loudness equality never proves stylistic resemblance.
6. Ask the user to audition. Only the listener can confirm character, emotion, performance feel, timbre identity, or whether the music works.

## How to use it for multi-timbre, multi-track production

The report gives constraints and contrast opportunities, not finished orchestration:

- Use the RMS curve, onset density, spectral centroid, and harmonic/percussive balance together to plan energy and density changes. They do not name every instrument.
- Use chroma peaks, estimated chords, and the key estimate as a starting hypothesis for harmony. Check against `audio-to-midi` and a human ear before depending on exact voicings.
- Use stereo side/mid energy and channel correlation only as coarse evidence about width. For actionable balance, masking, or mastering decisions use a dedicated mix-analysis tool.
- Translate evidence into explicit production decisions in the `composition-studio` project: parts, registers, articulations, note placement, dynamics, effects, and per-section density. Read `music-composition` for theory and arrangement choices and `japanese-composition-skills` or `vocaler-music-skills` for additional style and writing options.
- A recording cannot prove that a specific patch, guitar technique, synthesizer, or recording effect was used. Prefer a testable hypothesis (“short attacks and upper-band energy suggest a plucked sound; verify”) and keep alternatives.

## Failure handling and limits

- An unclear input, unsupported format, unreadable file, or missing dependency must be reported plainly. Do not substitute guessed numbers.
- Short inputs, silence, spoken word, solo percussion, or long sustained tones can make tempo/key/chord estimates meaningless. Mark them low-confidence or omit them by reasoning, even if the tool returns a number.
- The optional `--melody` path is monophonic pYIN on harmonic-separated audio. Polyphony causes octave errors, missed notes, and wrong contours. Never turn its summary into a definitive melody transcription.
- The script has no lyric transcription, instrument recognition, mood classification, source separation, or full score transcription. Use separately installed capable tools for those tasks, and record their provenance and errors.
- Windows paths and UTF-8 output are supported. The script is CPU-compatible with Python 3.12 on Windows; other platforms need fresh verification.

## Related skills

Use `audio-to-midi` for editable note/MusicXML attempts, `music-composition` for turning observations into compositional options, `vocaler-music-skills` for melody, lyric, and arrangement frameworks, `japanese-composition-skills` for Japanese popular-song harmony and arrangement vocabulary, and `composition-studio` for actual symbolic writing, rendering, mixing, mastering, and revision.
