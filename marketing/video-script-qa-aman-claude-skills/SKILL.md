---
name: video-script
description: Write a script for a YouTube or explainer video - hook, retention structure, beat-by-beat narration, on-screen cues, and a call to action - built around one idea and one viewer. Use when the user says "write a video script", "YouTube script", "explainer video script", "script for my video", "how should I open this video", "hook for my video", "video outline", "script this", "make this watchable", or has a topic and wants a script. Never invents statistics, quotes, or channel analytics. For cutting a finished video into other formats, see content-repurposer. For a written long-form article instead, see thought-leadership-writer.
metadata:
  grounded_in:
    - "The YouTube Formula - Derral Eves"
    - "Made to Stick - Chip Heath and Dan Heath"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/learnings.md
  writes:
    - output/video-script/
---

# video-script

Writes a script that a viewer will watch to the end and remember. It works from one idea, one viewer, and one action, and builds the video around where attention is likely to drop.

The output is a script in two columns: what is said, and what is on screen. Facts, figures, and quotes come only from the user.

## Method and sources

| Part | What it does | Grounded in |
|---|---|---|
| Viewer and promise | Define who it is for and what they get, before the title | Eves, *The YouTube Formula* (audience, packaging title and thumbnail around a promise) |
| Packaging first | Title and thumbnail idea set the promise the script must deliver | *The YouTube Formula* (click-through and the title-thumbnail pair) |
| Hook | The opening seconds restate the promise and give a reason to stay | *The YouTube Formula* (retention, the first seconds) |
| Retention structure | Beats, open loops, pattern changes, payoff placement | *The YouTube Formula* (watch time and audience retention) |
| Message stickiness | One core idea expressed as simple, unexpected, concrete, credible, emotional, story | Heath and Heath, *Made to Stick* (SUCCESs) |
| Knowledge gap | Curiosity from a gap between what the viewer knows and wants to know | *Made to Stick* (Unexpected: the gap theory) |

## Process

1. **Load context.** Read voice, personas, positioning, and `knowledge/learnings.md`. If voice or personas are missing, say so once and continue in generic mode. If the user has retention data on past videos, ask for it and use it. Without it, do not claim what works for their audience.

2. **Fix the viewer, idea, and action.** State back in three lines:
   - **Viewer:** one specific person and the situation they are in
   - **Core idea:** one sentence (the Heaths' "core"), the thing they should remember
   - **Action:** one thing to do at the end
   If the video has two core ideas, split it into two videos and say so.

3. **Set the packaging.** Draft three title options and one thumbnail concept (a few words of text plus an image idea) that carry the same promise. The script must deliver exactly what the packaging promises, no more and no less.

4. **Choose the length by the idea.** Length is set by how long the idea needs, not a target. Ask for the platform and any length constraint. Record `[NEEDS INPUT: target length]` if not given.

5. **Write the hook**, then the beat structure, then the narration per beat (details below).

6. **Add on-screen cues** per beat: visuals, text overlays, b-roll, demonstrations, cuts.

7. **Write the call to action**, one ask only.

8. **Run the stickiness check** (SUCCESs) and the retention check, then save.

## Worked detail

### Hook (first 15 seconds or so)
A working hook has three moves, in order:
1. **Land the promise.** Say what the video will give, in the viewer's words, matching the title and thumbnail. A viewer who clicked on a promise and hears something else leaves.
2. **Give a reason to stay.** An open loop, a surprising claim from the user's own material, or a stake.
3. **Show you are the right source.** One line of credibility, taken only from facts the user supplies. `[PROOF NEEDED: one credential or result to cite]` if none is given.

Cut anything before these: channel intros, greetings, "before we start" housekeeping. Move it after the payoff.

### Retention structure
Draw the script as a sequence of beats. For each beat state its job.

| Beat | Job | Rule |
|---|---|---|
| Hook | Land promise, reason to stay | Under about 15 seconds of narration |
| Context | Just enough background | Cut every sentence the viewer could skip without losing the thread |
| Beat 1..n | One point each, one idea per beat | End each on a reason to continue |
| Pattern change | Break monotony | A change of visual, pace, location, or format at regular intervals |
| Payoff | Deliver the promise | Placed so viewers who reach it feel it was worth it; do not hold the payoff for the last second if the title promises it |
| CTA | One ask | After the payoff, never before |

Mark the open loops: each time something is promised for later, label it `OPEN LOOP` and record where it closes. Every loop opened must close.

### Making the idea stick (SUCCESs)
- **Simple:** the core fits in one sentence.
- **Unexpected:** find the part that breaks the viewer's guess, then open a gap before closing it.
- **Concrete:** replace abstractions with things the viewer can see. Show, do not label.
- **Credible:** use the user's own proof, a demonstration, or a source they supply. Never an invented statistic.
- **Emotional:** connect to what the viewer cares about, not to generic feeling.
- **Story:** at least one real example or case, supplied by the user.

### Language for the ear
- Write to be spoken: short sentences, contractions allowed unless the voice file forbids them, one idea per sentence.
- Read each beat aloud mentally; rewrite any sentence needing a breath mid-way.
- Numbers: round for speech unless precision is the point.

## Output format

```markdown
# Video script: [working title]

**Viewer:** [specific person and situation]
**Core idea:** [one sentence]
**Action:** [one thing]
**Platform and length:** [platform, target or [NEEDS INPUT]]
**Context files:** [loaded | MISSING - generic mode]

## Packaging
Titles: 1. ... 2. ... 3. ...
Thumbnail: [text, image idea]

## Script

| # | Beat | Narration | On screen |
|---|---|---|---|
| 1 | Hook | [words] | [visual cue] |
| 2 | Context | | |
| ... | | | |
| N | CTA | | |

## Open loops
[loop > where it closes]

## Proof and facts used
[each claim > source from the user, or [PROOF NEEDED: ...]]

## Checks
- SUCCESs: [one line per letter]
- Retention: [where drop-off risk is highest and what was done about it]

## Next
[recut options > /content-repurposer]
```

## Anti-patterns

- Opening with a channel intro, a greeting, or a long preamble.
- A hook that promises something the video does not deliver.
- Two core ideas in one video.
- Statistics, case results, or quotes the user did not supply.
- Burying the payoff and filling the middle with padding.
- Multiple calls to action competing at the end.
- Writing for the page rather than for speech.
- Claiming "this will perform" or promising watch time.

## What this skill cannot know

- How the video will actually perform: views, click-through, and retention depend on the platform and audience.
- The user's channel analytics, unless supplied; the script cannot be tuned to them otherwise.
- Current platform recommendations on length, formats, and features, which change.
- Whether a claim is accurate; every fact comes from the user, and the skill tags unsupplied ones `[PROOF NEEDED: ...]`.
- Rights and permissions for footage, music, and any named person.

Never invent a statistic, testimonial, or result. Use `[PROOF NEEDED: ...]`.

## Quality checklist

- One viewer, one core idea, one action stated up front
- Script delivers exactly what the title and thumbnail promise
- Hook lands the promise within its first lines, with no preamble
- Every open loop is closed
- Every beat has narration and an on-screen cue
- Pattern changes appear at regular intervals
- Every fact has a source from the user or a `[PROOF NEEDED]` tag
- Single call to action, placed after the payoff

## Save

Save to `output/video-script/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/content-repurposer` to cut the finished video into posts, clips, and written pieces
- `/thought-leadership-writer` for a written long-form version of the idea
- `/customer-research` to source real viewer questions and language
- `/retro` after publishing, to record retention learnings into `knowledge/learnings.md`
