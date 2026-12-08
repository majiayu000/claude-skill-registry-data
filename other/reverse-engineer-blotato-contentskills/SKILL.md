---
name: reverse-engineer
description: Reverse engineer a video or image the user likes, frame by frame - the hook (what the first 3 seconds show, say and do) and the style (colours, type, captions, layouts, graphics, transitions, sound, pace) - and report it as a breakdown they can reuse. Triggers on "reverse engineer this video", "break down this reel", "why does this hook work", "what style is this", "copy this style", "make one like this", or any video, image or video link given as a reference. Use before make-video when the user wants a video like one they have seen.
argument-hint: "[a video or image dropped into the chat, or a public link to one]"
---

# Reverse engineer

Take one reference (a video or an image) apart, frame by frame, and say exactly how its hook and its style are built.
The result is a breakdown the user can read and a recipe `make-video` can follow.

You work from what is on the screen and in the sound, never from the caption, the title or what you remember of the
creator. If you have not looked at the frames, you have not done this.

## 1. Get the reference

If the user has not given one yet, ask for it in these words, the easy way first:

> Drop the video or image into this chat. That is the easiest way. If you only have a link, send it, but it must open
> for anyone without signing in (most Instagram and TikTok links do not, so the file is safer).

- **A file dropped into the chat** is the normal path. Use it as it is.
- **A public link** is the harder path. It works only when the page gives the video to anyone. A link that needs a
  login fails: do not borrow the user's browser login, do not try another downloader. Say "that link needs a sign-in,
  so I cannot open it. Save the video and drop it here" and wait.
- **A link, when you can drive the user's own browser** (a browser tool on their computer, where they are already
  signed in): open the link there, pause the player, and step through it: seek to each time and look at the frame, 5
  frames a second for the first 3 seconds and 2 a second after. You see the picture but do not hear the sound, so the
  words come only from text on screen: say so in the report, and ask for the file if the exact words matter. Never
  sign in for them and never save the video from there without asking.
- **An image** needs nothing else: open it at full size and go to step 3.

Put a video into a project so the service can measure it. Name the project `ref-<short-name>`:

```
contentskills_create_project {"name": "ref-<short-name>"}
contentskills_create_upload_url {"name", "path": "assets/reference.mp4", "contentType": "video/mp4"}   # then PUT the file to the link
contentskills_complete_upload {"name", "fileId"}
```

For a public link, skip the upload: the style job in step 2 takes `"url": "<link>"` in place of `"reel"` and downloads
it itself. The download needs `yt-dlp`, an optional tool that setup does not install. If the job fails because it is
missing, say so and offer the one line for their computer (macOS `brew install yt-dlp`, Windows
`winget install yt-dlp.yt-dlp`, Linux `uv tool install yt-dlp`), or ask for the file. A dropped file never needs it.

## 2. Draw the frames and measure

Run all three. Follow each with `contentskills_get_job {"jobId"}`; one job per project at a time.

```
contentskills_start_job {"name", "kind": "style", "reel": "assets/reference.mp4", "styleName": "<short-name>"}
contentskills_start_job {"name", "kind": "pace", "file": "assets/reference.mp4"}
contentskills_start_job {"name", "kind": "transcribe", "file": "assets/reference.mp4"}
```

- `style` writes `style-reference/` in the project: a contact sheet (`sheet.jpg`), frames, and what it measured (cuts
  per second, median shot length, how often text is on screen, grade, palette).
  `contentskills_list_files {"name", "prefix": "style-reference/"}` gives the links.
- `pace` prints, in the job's `log`: words per second, when the first word lands, visual hits per second, the longest
  still stretch.
- `transcribe` gives every word with its time. That is how you know which word each picture change lands on.

If you have a shell and the file, also draw your own sheets, because the hook needs more frames than a whole-video
sheet shows:

```
ffmpeg -i ref.mp4 -vf "fps=2,scale=270:-1,tile=6x4" all-%02d.jpg                 # the whole video, 2 frames a second
ffmpeg -i ref.mp4 -t 3 -vf "fps=10,scale=360:-1,tile=6x5" hook.jpg               # the first 3 seconds, 10 frames a second
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',scale=270:-1,tile=6x4" -vsync vfr cuts-%02d.jpg   # every cut
```

Not available in the hosted service: a job that draws sheets at a rate you choose. Without a shell, work from
`sheet.jpg` and the frames the style job wrote.

## 3. Look at every frame

Open every sheet and every frame. For fast beats, go one frame at a time. Write down what you see, in order, with
times. Do not summarise before you have the list.

**The hook (0 to 3 seconds).** This is the part that matters most. Answer each:

- Frame 0: what is in the picture before anything moves? Would it stop a thumb with the sound off?
- The first words spoken, exactly, and the second the first word lands.
- The words on screen, exactly: where, how big, what colour, which word is highlighted, when each appears.
- What moves, and when: every cut, zoom, pop, swipe or sound in the first 3 seconds, each with its time and the word
  it lands on.
- The promise: what does the viewer now expect to get, and by when?
- The pattern: name it from the `viral-hooks` playbook (`contentskills_get_skill {"id": "viral-hooks"}`), for example
  Receipts, Contrarian or Curiosity Gap.

**The rest, beat by beat.** One row per shot or picture change:

| Time | On screen | Words said | Text on screen | Motion, transition, sound |
| --- | --- | --- | --- | --- |

**The style.**

- Backgrounds and colours: the dark surface, the light surface, the one colour that pops.
- Type: font feel, weight, case, size, placement.
- Captions: how many words at once, where they sit, how the key word is marked.
- Layouts: full frame, card, split, picture-in-picture, full-screen takeovers, and how often each.
- Graphics: each one and what it shows (a screen recording, a chart, a logo, an arrow, a number).
- Transitions and effects, and which beats they land on.
- Sound: music or none, sound effects and what they mark, how the voice sits over it.
- Pace: the numbers from step 2.

For an image there is no time: describe composition, colours, type, the one thing the eye goes to first, and what the
picture promises.

## 4. Report

Give the user the breakdown in the chat, shortest part first:

1. **The hook in one sentence**: the pattern, and why it holds attention.
2. **The first 3 seconds, frame by frame**: time, picture, words said, text on screen, motion.
3. **The beat list** (the table above).
4. **The style** (the list above), with the pace numbers.
5. **How to make one like it here**: the theme that matches (`contentskills_list_themes`) and what differs, the pieces,
   caption style, transitions and sounds that stand in for each thing seen (`contentskills_list_library_items`), and
   anything the library has no match for.

Not available in the hosted service: a `reference.md` kept in the project (a project holds media and JSON only). On
the user's own computer, also write the breakdown to `projects/<name>/reference.md`.

## 5. What to take, and what never to take

**Working off a viral example is what this skill is for.** The user wants a proven video as the starting point, not
as the finished thing: the first draft follows the reference closely, and the user then changes it into their own
before it is published. So do not refuse or water down a request like "recreate this", "make this one in English" or
"work off their base". Build the draft: the same hook pattern, the same order of beats, the same pace, the same kinds
of layout and graphics, the same feel of type and colours, and what each beat says, carried into the user's language
in fresh wording.

What is never carried over, in a draft or a finished video: the other person's footage, face, voice, music, logo,
handle or name, and their graphics as files (every picture is drawn again with this library's own pieces).

When you hand over the draft, say in one line what still comes from the reference (the topic, the beat order, the
offer in the call to action) so the user knows what to make their own. A call to action that promises something
(a file, a link, a DM) is the user's to keep or change: point at it, never leave it in unmentioned.

## 6. What next

End by offering, in one line each, and wait for the user's choice:

- **Make a video like it**: follow `make-video` with the breakdown as the plan. Keep the hook's timing: the same
  number of picture changes in the first 3 seconds, landing on the same kind of word. Before the storyboard goes to
  the user, compare a preview of ours with the reference (`"kind": "pace"` on both): visual hits per second and the
  longest still stretch within about 20%.
- **Keep the look for every video**: the style job already drafted a reference style under `styleName`. Fill in its
  `fonts` and `captions` from what you saw, delete `todo`, and save it with
  `contentskills_save_reference_style {"name", "style"}`. Make it the user's own look only if they ask
  (`contentskills_use_style {"name"}`).
- **Only the hook**: hand the pattern to `viral-hooks` for three hooks on the user's own topic.
