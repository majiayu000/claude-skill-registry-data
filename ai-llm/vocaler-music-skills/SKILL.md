---
name: vocaler-music-skills
description: "Use Vocaler's 32 songwriting and music-production guides for lyrics, rhyme, hooks, melody, song form, genre and mood translation, instrument selection, arrangement, mixing feedback, music theory, metadata, release planning, or model-specific song formatting; load only the guide matching the task."
metadata:
  author: "Vocaler"
  version: "1.4.0"
  license: "MIT"
  source: "https://github.com/Vocaler-AI/music-skills"
  source_commit: "fd7f2ee0611f185178556ea31479ae18be75b48b"
---

# Vocaler Music Skills

A single USEAI entry skill wrapping Vocaler's 32 modular songwriting, production, music-knowledge, and release guides. Each upstream guide is preserved as `references/upstream/skills/<guide>/GUIDE.md`. Treat those guides and their companion files as reference material, not as separately registered USEAI skills.

## How to use this skill

1. Pick only the one to three guides matching the task from the table below.
2. Read the chosen `GUIDE.md` in full and open its companion `references/` or `scripts/` files from the same guide directory when the guide calls for them.
3. When a guide shows `scripts/<name>.py`, resolve it relative to that guide's own directory, not the repository root.
4. Keep the user's language, lyrics, melody, key, and fixed material unless they ask to change them.
5. Some guides are model-aware and contain provider-specific prompts and formatting rules. They produce text for a user-selected external music service; this skill does not call that service itself. Check current provider limits before relying on those details.

## Guide index

### Songwriting

| Guide | Use for |
| --- | --- |
| [lyrics-writer](references/upstream/skills/lyrics-writer/GUIDE.md) | Draft, continue, or revise singable lyrics in any genre or language while preserving fixed lines. |
| [rhyme-checker](references/upstream/skills/rhyme-checker/GUIDE.md) | Check rhyme, syllable count, stress, and flow; repair a line without losing its meaning or meter. |
| [chorus-builder](references/upstream/skills/chorus-builder/GUIDE.md) | Write or revise a chorus that pays off the verse and makes the title memorable. |
| [song-structure](references/upstream/skills/song-structure/GUIDE.md) | Plan song form bar by bar, including chorus timing, energy, bridges, and drops. |
| [hook-writer](references/upstream/skills/hook-writer/GUIDE.md) | Create title hooks, rhythmic hooks, or post-chorus chants and test their repeatability. |
| [melody-writer](references/upstream/skills/melody-writer/GUIDE.md) | Write a vocal melody or topline as pitches and durations, including syllable-to-note placement. |
| [prosody-checker](references/upstream/skills/prosody-checker/GUIDE.md) | Check lyrics against a melody or beat for stress, held vowels, breaths, and singability. |
| [song-title-generator](references/upstream/skills/song-title-generator/GUIDE.md) | Generate short, singable titles and show them in their chorus context. |
| [lyric-translator](references/upstream/skills/lyric-translator/GUIDE.md) | Translate lyrics for singing with matched syllables, stress, and optional rhyme. |
| [songwriting-coach](references/upstream/skills/songwriting-coach/GUIDE.md) | Give honest feedback, creative exercises, and a plan for finishing a song. |

### AI music prompting

| Guide | Use for |
| --- | --- |
| [music-prompt-engineer](references/upstream/skills/music-prompt-engineer/GUIDE.md) | Build, adapt, or repair prompts in the format expected by a named music-generating service. |
| [genre-translator](references/upstream/skills/genre-translator/GUIDE.md) | Turn an artist reference or niche genre into concrete instruments, tempo, and production language. |
| [mood-to-music](references/upstream/skills/mood-to-music/GUIDE.md) | Translate a feeling, scene, or picture into tempo, key, instruments, texture, and a generation prompt. |
| [instrument-selector](references/upstream/skills/instrument-selector/GUIDE.md) | Give each instrument a role, register, and articulation so the arrangement stays clear. |
| [ai-song-formatter](references/upstream/skills/ai-song-formatter/GUIDE.md) | Format existing lyrics with provider-specific tags and limits without rewriting the song. |

### Music for creators

| Guide | Use for |
| --- | --- |
| [youtube-background-music](references/upstream/skills/youtube-background-music/GUIDE.md) | Plan background music energy, loops, and prompt text for chapters of a video. |
| [podcast-intro](references/upstream/skills/podcast-intro/GUIDE.md) | Design a podcast theme, matching outro, transitions, and a bed that leaves room for speech. |
| [game-soundtrack](references/upstream/skills/game-soundtrack/GUIDE.md) | Plan themes, adaptive layers, loops, and stingers for a game's areas and events. |
| [ad-jingle](references/upstream/skills/ad-jingle/GUIDE.md) | Write a short brand jingle with lyrics fitted to an exact duration and a memorable hook. |
| [playlist-video-planner](references/upstream/skills/playlist-video-planner/GUIDE.md) | Plan a multi-track music compilation, its flow, chapters, titles, and thumbnail concept. |

### Music production

| Guide | Use for |
| --- | --- |
| [bpm-finder](references/upstream/skills/bpm-finder/GUIDE.md) | Find tempo, choose a genre-appropriate BPM, and calculate delay times, bars, and durations. |
| [chord-progression-builder](references/upstream/skills/chord-progression-builder/GUIDE.md) | Build chord progressions and voicings for a chosen key, mood, and genre. |
| [arrangement-advisor](references/upstream/skills/arrangement-advisor/GUIDE.md) | Turn a loop or demo into an arrangement by deciding what enters, leaves, builds, or drops. |
| [mixing-feedback](references/upstream/skills/mixing-feedback/GUIDE.md) | Diagnose mix issues such as muddy low end, harsh highs, buried vocals, or excessive loudness. |

### Music knowledge

| Guide | Use for |
| --- | --- |
| [genre-expert](references/upstream/skills/genre-expert/GUIDE.md) | Explain a genre or subgenre's history, defining traits, reference records, and production approach. |
| [music-theory-tutor](references/upstream/skills/music-theory-tutor/GUIDE.md) | Teach intervals, modes, harmony, and other theory with examples and practice questions. |
| [instrument-expert](references/upstream/skills/instrument-expert/GUIDE.md) | Explain instrument range, tuning, technique, and how to write a playable part. |

### Release and publishing

| Guide | Use for |
| --- | --- |
| [artist-branding](references/upstream/skills/artist-branding/GUIDE.md) | Develop an artist identity, positioning, written voice, and bios. |
| [cover-art-director](references/upstream/skills/cover-art-director/GUIDE.md) | Develop cover concepts, visual language, and prompts for image tools. |
| [music-metadata](references/upstream/skills/music-metadata/GUIDE.md) | Prepare distributor-ready titles, credits, genre labels, and explicit flags. |
| [release-checklist](references/upstream/skills/release-checklist/GUIDE.md) | Plan release deadlines, uploads, assets, pitching, and promotion. |
| [music-video-concept](references/upstream/skills/music-video-concept/GUIDE.md) | Develop a music-video treatment, shot list, and timed visual plan. |

## Limits

These are writing and planning guides. They do not render audio, guarantee hit quality, or verify every provider's current API or prompt syntax. The model-specific references were checked upstream on 7 December 2026 and can go stale.

## Related skills

Use `music-composition` for deeper harmonic, melodic, and formal reasoning; `composition-studio` for editable symbolic writing, rendering, and mastering; `audio-to-midi` for transcribing reference audio; and `japanese-composition-skills` for Japanese popular-song forms, harmony, and arrangement.
