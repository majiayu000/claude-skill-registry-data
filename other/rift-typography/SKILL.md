---
name: rift-typography
description: Match a reference video's lettering and animate title cards, word reveals, typewriter UI and timed captions. Use for kinetic typography, animated captions, “tiru font video” and “animasi teks per kata”.
---

# Rift Typography

For a new motion brief, check current and prior attachments, paths and relevant links. If the user has neither supplied a motion reference nor chosen original direction, ask in their language before designing. Offer a video URL, upload or path, or an original concept. A promised file is still pending. Wait for their answer. Reuse prior choices on revisions. Specific changes to an existing edit do not require a separate style reference.

## Match a reference face

Pick a sharp hold from the actual file or linked video. Inspect a whole word and a second sample in the same style. Measure baseline, cap height, x-height, weight, italic angle, spacing, wrapping and line height. Separate custom logo artwork from live text. Preserve a confirmed brand font.

When the companion `rift-motion` skill is available, use its `references/typography.md` and `font` command to compare one original line at a time. Inspect the ranked preview, then use the editable layer. Use `--reveal` for stationary typing or `--track` for text attached to a moving target. Apply replacement copy after fitting.

When working independently, render the exact source word with each plausible local face at matching ink height. Compare glyph contours, counters, baseline and width side by side. Check the closest face on a different word. Describe uncertain substitutions as estimates and never redistribute restricted fonts.

## Build readable time-based type

Use the actual project renderer and font files. Measure with the final font loaded. Derive line breaks from the longest complete phrase at delivery resolution before animating any letters. Keep descenders, accents, outlines and diacritics inside the mask. Never correct names, numbers or user-provided quotations silently.

For supplied speech align word starts with the recording. For reference-led type match the observed baseline, line lengths, entrance direction, overshoot, blur and stagger. For new work reserve an intact reading hold and animate groups by phrase. Preserve pauses. Caption cues must never imply unheard speech.

## Deterministic reveal

For a typing effect, use grapheme units so an emoji sequence or accented character appears together. Calculate the visible string and sound hits from the same timestamp list. A useful JavaScript implementation follows.

```js
const split = new Intl.Segmenter(locale, { granularity: 'grapheme' })
const glyphs = [...split.segment(text)].map(({ segment }) => segment)
const at = glyphs.map((_, i) => start + i * interval)
const visible = t => glyphs.slice(0, at.filter(n => n <= t).length).join('')
```

Anchor the left edge or measure the whole line for a centered reveal. For moving words, store final glyph positions first and animate translation, opacity and masks relative to them. Keep kerning and shaping intact for joined scripts. Derive all progress from media time.

## Verify

Compare frames just before, during and after changes. Inspect a phone-sized preview and the encoded file. Correct wrap changes, accidental double glyphs, jitter and clipped marks. Deliver the requested code, caption file or render and note any substitute font.
