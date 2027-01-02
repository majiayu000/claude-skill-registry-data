---
name: youtube-release-package
description: Prepare a finished film or episode for YouTube. Use when a stitched video needs a title, thumbnail words, description, tags, chapters, or a choice of Shorts, or when a retention export needs reading. Return checked text without uploading or generating media.
---

# Write the YouTube package from what the film shows

Work in text only (`plan-only`, no generation cost). Never start image, video or audio generation, never edit the canvas, and never upload. Write about what is in the finished film, not what the first outline promised.

## Read first

- The project name and description, the shot list with durations, and the subtitles: the `.srt` beside the exported film, with the same base name (for example `final.srt`).
- `opentv_get_canvas` and `opentv_get_node` can supply these. They only read. If they cannot reach the subtitles, ask the user to attach the `.srt`.
- If there are no subtitles, take times from the shot durations and say so.

## Title

- YouTube allows [100 characters](https://developers.google.com/youtube/v3/docs/videos#snippet.title), without `<` or `>`.
- Working value: put the subject in the first 40 characters and stay under 60, because small screens cut the rest.
- Name a person, an object or a number. "Amazing" and "ultimate" tell the viewer nothing.
- Write ten, keep three, and say why the first is first.
- Do not promise a scene the film does not contain.

## Thumbnail words

Four words or fewer, and not a repeat of the title. The title and the picture should each add something.

## Description

- The first two lines must make sense alone. The rest is folded away.
- [5,000 characters](https://developers.google.com/youtube/v3/docs/videos#snippet.description) at most, without `<` or `>`.
- Never leave a gap such as `[insert link here]`. Leave the line out instead.

## Tags

500 characters in total. The spaces between tags count, and a tag containing a space counts two extra. Put specific phrases before single words.

## Chapters

Leave them out of a Short. Working value: they rarely help a wide film under three minutes. When you use them, follow [YouTube's rules](https://support.google.com/youtube/answer/9884579): the first is `00:00`, there are at least three in order, and each lasts at least 10 seconds. Take each time from the subtitles or shot list. If a time is not known, leave that chapter out. A chapter name must not give away the ending.

## Shorts

Pick at most three parts, 20 to 55 seconds each as a working value. Start on a line or picture that makes sense to someone who has seen nothing else, and end on a scene boundary. Never cut inside a spoken line. If nothing stands alone, say so. More detail: [references/shorts.md](references/shorts.md).

## After release

From an audience retention export, name up to five of the steepest falls in percentage points, each with its time and the line spoken there, then one change for next time. The curve includes skips and repeat viewing, so a fall is not a count of people who left. More detail: [references/retention.md](references/retention.md).

## Stop and say so when

- the title is empty or over 100 characters;
- a placeholder is still in the text;
- the chapter list breaks a rule above;
- the film is for children. The user has to set "made for kids" when uploading, and the package should remind them.

## Return the package

Return (1) three titles with one reason each, (2) thumbnail words, (3) the description with its chapters, (4) tags, (5) any Shorts, and (6) a short list of checks, each marked pass or fail.

## Worked example

*The Lighthouse Ledger*, episode 3, 4:12. Mara keeps the accounts of a lighthouse that closed years ago.

| Starts | What happens | First line |
| --- | --- | --- |
| 0:00 | Mara finds entries dated next week. | "Nobody has written in this for nine years." |
| 0:58 | She rings the number on the last page. | "It's still connected." |
| 1:46 | Her father answers. He does not know her name. | "Who gave you this number?" |
| 2:55 | The lamp comes on with nobody upstairs. | None |

- **Title**: *The Ledger Has Entries Dated Next Week* (38 characters). It names the object and the impossible fact.
- **Rejected**: *You Won't Believe What She Finds!* It names nothing.
- **Rejected**: *Her Father Answers the Phone*. It gives away the turn at 1:46.
- **Thumbnail words**: *Nine years. New ink.*
- **First two lines**: "Mara keeps the books for a lighthouse that closed nine years ago. Tonight she finds entries dated next week."
- **Chapters**: `00:00 The ledger`, `00:58 The last page`, `01:46 The call`, `02:55 The lamp`.
- **Short**: 1:46 to 2:32, 46 seconds. It opens on a question from a stranger, so it works for someone who has seen nothing else.

## Credit

Adapted from youtube-agent-skill by Jake Schincariol, used under the MIT License. The notice is in [references/license.md](references/license.md).
