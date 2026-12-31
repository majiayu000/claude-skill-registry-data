---
name: video-story
description: Beta. Turn an idea into a script and storyboard that hold together before anything is animated, then have people watch a rough cut. Use when the person asks for video-story by name, or asks for help with a video's story, script, storyboard, shot list or animatic (a script that feels flat or like a list of events, a folktale, a short film, a documentary, an explainer, a product story, a series). Not a step in /video, and not for sprint reviews or release notes. It does not cover how the video looks (see video-design).
---

# Video story

**Beta, and opt in.** Tell the person that no video has been taken all the way through it yet, and note where it got in the way.

Most weak videos are weak before anyone draws a frame. This skill finds that out while a fix is still a changed sentence.

## Choose a route

- **Short:** a simple, low-risk video of about a minute or less. Use `short.md`, and nothing else here unless you get stuck.
- **Full:** everything else, including any video where a wrong idea could hurt someone.

## The full route

Finish a step before you polish the next one. A fault costs more to fix each time.

| Step | You make | It is done when |
|---|---|---|
| 1. Brief | One page: who it is for, what they should be able to say, do or feel, and the beats that must land (`templates/brief.md`) | The owner agrees, or it is marked **provisional** with your assumptions listed |
| 2. Spine | The scenes as one line each, with how they join and what drives each. A sketch of the hardest moment, and one other way to do it | Rules S1 to S6 hold when you say it aloud in a minute. For S4, name the shot you *plan* |
| 3. Script | Every line, with a speaker and a time (`templates/script.md`) | Read aloud to a clock, it fits, W1 to W4 hold, and every claim is classified (T1) |
| 4. Board | `story.json`, a rough frame for each key shot, and a separate key (`storyboard.md`) | `story_check.py` has no errors, and S4, P2 and P3 have been looked at in the frames |
| 5. Blind test | What fresh readers say happens (`review.md`) | P1 is decided. A missed beat is fixed and shown to a new reader, or carried into step 6 as an open question |
| 6. Animatic | The frames cut to a scratch voice | Three new people have watched it and every open question has an answer |

Then the owner locks it, or doesn't. Tests of the look can run alongside at any time. What waits for the lock is anything built
only for this video: final characters, sets, paid voices, long renders.

## Stop and ask a person

**You can't tell whether this is any good. Someone has to watch it.**

| When | Show | Ask |
|---|---|---|
| End of step 2 | The story told in a minute, in chat | "Is this worth making?" |
| End of step 4, and step 6 | The review page | "Please watch this rough cut once. It takes <its length>. Then tell me what happened, and copy the answers back to me." |

```bash
python3 review_page.py story.json review.html      # one file, opens in any browser, sends nothing
```

- **Ask even if it looks rough**, and don't explain the story first. Carry on while you wait, but only with what is cheap to undo.
- **The owner and a stranger answer different questions.** The owner says whether it is what they want. Only someone new can say
  whether it makes sense.
- **Say what you changed because of it**, or why you changed nothing.
- **Save each reply exactly as it came**, as `replies/P1.txt`, with a code for each person. Never write one yourself, and never count an AI reader as a person.
- Until someone has watched this cut, `story_check.py` says so. So do you, whenever you call the work finished.

`review.md` says who counts, and how a story is locked.

## Who does what

- **The owner decides** the brief, what the story is about, the ending and the lock. Recommend an answer with each question. Record an
  approval only when they say so in words. If they can't be reached, carry on as provisional.
- **You draft, check and point out faults.** Show before and after text, not a description of the change.
- **You don't pass your own work.** Your score finds weak spots. It is never proof (`evidence.md`).
- **A second model can check a cut** if the brief lists what can be made today, sets a limit ("at most three real problems, each with
  one cheap fix") and comes with a sheet of frames in order. On one film it found three real faults. It sees only the frames, so
  it can't judge movement or sound, and it never counts as a viewer.

## Habits

- `story.json` is the record. Make the board, voice text and page from it, and never edit those by hand.
- Keep rejected versions. The next draft often needs one line from them.
- Follow the things that matter from shot to shot: who has the object, who knows what.
- When a rule and a good scene disagree, keep the scene and write down which rule it breaks and why.
- If a scene fails twice for the same reason, go back to the spine.
- Load only the file for the step you are on. Keep the key and earlier answers away from anyone about to do a blind test.

| File | For |
|---|---|
| `short.md` | The whole short route |
| `rules.md`, `modules.md` | Fourteen rules with tests, and which change for which kind of video |
| `storyboard.md` | Choosing shots, and the `story.json` format |
| `review.md` | Blind test, score, viewers, lock |
| `evidence.md` | What is known, and what is only craft opinion |
| `story_check.py`, `review_page.py` | Count what can be counted. Make the page a person watches |
