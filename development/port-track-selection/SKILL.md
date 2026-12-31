---
name: port-track-selection
description: Port the choice of audio and subtitle tracks to Go - language tags, default and forced flags, commentary and the fallback when nothing matches. Use when migrating a media player, a transcoder or a script that builds ffmpeg -map arguments from the tracks of a file.
---

# Port Track Selection (Defaults, Language Tags, Dispositions)

Files describe their tracks badly: the same German is `ger`, `deu`, `de`, `de-DE` or nothing at all, two tracks are marked as default, and the director's commentary is in the user's language too. The original has an order of rules for this, and users know its result.

## When to use

- Porting a player's or transcoder's automatic choice of audio and subtitles.
- The port picks the commentary, the wrong language, or no subtitles where the original had some.
- The right track is chosen but another one comes out of ffmpeg.

## Inspect the original

- Write its rules in order: a track the user chose by hand, the language of the settings, the default flag, the number of channels, the first one.
- Find how it compares tags: exact, by the first part (`pt-BR` and `pt`), or through a table of codes?
- Find what it does with `und`, an empty tag and names written in the title only ("English SDH").
- Find what each flag does: default, forced, commentary, hearing impaired, visual impaired, original.
- Find when subtitles are shown without being asked for. Often only forced ones, and only when the sound is in the user's language.
- Find the difference between "off", chosen by the user, and "not set".

## Go traps and fixes

1. **`track.Language == wanted`.** Settings hold two letters (`de`), Matroska and MP4 files mostly three, and ISO 639-2 has two codes for about twenty languages (`ger` and `deu`, `fre` and `fra`). Bring both sides to one form.
2. **Taking the first match, or the one with the most channels.** A commentary matches the language too. Decide by rules in the original's order, and let the position in the file settle a tie, so the choice is the same on each run.

```go
type MediaTrack struct {
	Stream              int // index in the file, over all kinds of stream
	Language            string
	Default, Commentary bool
}

// languageBase reduces a tag to one code: "ger", "deu" and "de-AT" all give "de".
func languageBase(tag string) string {
	base, _, _ := strings.Cut(strings.ToLower(strings.ReplaceAll(tag, "_", "-")), "-")
	codes := map[string]string{ // extend with the original's table
		"ger": "de", "deu": "de", "fre": "fr", "fra": "fr", "eng": "en", "tur": "tr",
		"spa": "es", "por": "pt", "jpn": "ja", "chi": "zh", "zho": "zh", "und": "",
	}
	if short, ok := codes[base]; ok {
		return short
	}
	return base
}

// pickTrack follows the wanted languages in order, then the default flag, then the file's order.
// Commentary is taken only when there is nothing else.
func pickTrack(tracks []MediaTrack, wanted []string) (MediaTrack, bool) {
	score := func(t MediaTrack) int {
		s := 0
		for i, tag := range wanted {
			if base := languageBase(tag); base != "" && languageBase(t.Language) == base {
				s = 10 * (len(wanted) - i)
				if strings.EqualFold(t.Language, tag) {
					s += 4 // "pt-BR" before "pt" when "pt-BR" was asked for
				}
				break
			}
		}
		if t.Default {
			s += 2
		}
		if t.Commentary {
			s -= 1000
		}
		return s
	}
	best := -1
	for i, t := range tracks {
		if best < 0 || score(t) > score(tracks[best]) {
			best = i
		}
	}
	if best < 0 {
		return MediaTrack{}, false
	}
	return tracks[best], true
}
```

3. **Mixing the two ways to count streams.** In ffmpeg `0:2` is the third stream of the file and `0:a:2` the third audio stream. Keep the file's index in the track and write `-map 0:<index>`.
4. **Giving one `-map` and losing the rest.** The first `-map` turns ffmpeg's own choice off for every kind of stream, so picture, sound and subtitles each need one. A `?` at the end (`0:s:0?`) allows a missing stream. Use it only where the original does.
5. **`false` for "not set".** A user who turned subtitles off must not get forced ones back. Use a pointer or a small type with three values.

## Prove it with go-anything

The input is a list of tracks, not a file. Take lists from real files with `ffprobe -show_streams -of json`, and add the strange ones by hand:

```sh
go-anything record ./go/tracks-go --inputs track-lists.jsonl
go-anything diff ./go/tracks-go
go-anything mutate ./go/tracks-go
go-anything rules . --add "Commentary is never chosen by language alone."
go-anything gate ./go/tracks-go
```

`mutate` tells you whether the recording has a case for each rule: a rule that can be changed without a failing case has none.

## Checklist

- [ ] `de`, `ger`, `deu`, `de-DE`, `DE`, `und` and an empty tag each have a case.
- [ ] No default track, two default tracks and only a commentary were recorded.
- [ ] A tie goes to the same track in 100 runs.
- [ ] Subtitles "off", "not set" and "forced only" give the original's three results.
- [ ] The arguments for ffmpeg are equal, word for word.

## Does not cover

- Channel order and mixing: see [verify-audio-cuts](../verify-audio-cuts/SKILL.md).
- Starting ffmpeg and reading its errors: see [verify-child-processes](../verify-child-processes/SKILL.md).
