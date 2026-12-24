---
name: product-video
description: Use when the user asks for a demo video, product film, launch or promo clip, screen recording, animated README GIF, or to edit one ("make a video of it", "add a demo", "show how it works", "cut this down", "make it a story", "add sound", "the text is too small"). For films whose job is to teach a subject, use clear-explainer.
---

# Product video

Show the real product doing one real job for one person. A tour of features over a
drawn mock-up is what you get when nothing is decided; it looks like a video and
convinces nobody.

## 1. Use the product first

Run it from start to finish the way a new user would, before thinking of a story. The
film may only promise what you saw it do. Fix what breaks instead of filming around it.

## 2. Settle these with the user, in one question

| Decide | Default |
|---|---|
| Story | Write 3, one line per beat, and let the user pick one. Build nothing yet |
| Length | 30 to 50 seconds |
| Sound | A voice that explains, music under it, a few effects. Captions on from the start, as a track the viewer can turn off |
| Text on screen | Only what the product or the story itself says. Captions or a strip along an edge only when the user asks |
| Where it goes | An MP4 on a page with a player, plus a GIF at the top of the README |

A film for people who have never seen the product must be clear before it is clever. Test
the story with one question: after one viewing, can a stranger say what it does and what
they would do first? If not, simplify the picture and let the voice explain.

A story has a person with a need, a low point, the product, and the same moment again,
now different. One thing travels through all of it, such as a message, a file or a number.
The 3 must be different films: another setting, another way of telling it, another way of
moving the camera. Two samples for a to-do app:

- *The sticky notes.* One desk, notes piling up with hard cuts between days; one command,
  the pile becomes a list, the desk is clear.
- *Follow the task.* One unbroken move follows "buy flour" from a phone call into the
  terminal, through the list, to the shop, to the tick.

## 3. Record the real thing

- **Made-up project, real run.** Use invented data in a real project folder. Keep the
  user's own prompts, names, clients and paths out of frame.
- **Terminal:** record at about 74 columns by 23 rows, so letters stay readable on a
  phone. Read the usage at the top of both scripts first.

  ```bash
  cat > steps.json <<'JSON'
  {"steps": [{"wait": "\\$"}, {"type": "todo add flour"}, {"key": "enter"},
             {"wait": "Added"}, {"mark": "added"}, {"pause": 1}]}
  JSON
  python3 scripts/record_terminal.py steps.json cast.json --mask "$HOME=~" -- bash --norc
  # printed: marks {'added': 2.4}; so show typing at normal speed, then hold the result
  node scripts/replay_clip.mjs cast.json add.mp4 "0,2.4,2.4; 2.4,3.4,2"
  ```
- **Web page:** record the real page with Playwright at 1280x720 scaled 1.5 times, and
  draw a large pointer on top that never catches clicks.
- **Dialogs you did not expect:** list them under `dismiss`. A dialog can still appear
  between two keystrokes, so look at the recording, and compare a checksum of the user's
  settings files from before and after.
- **Numbers and claims** shown on screen come from a run you watched. Say what was
  sped up, shortened or illustrated wherever the film is published.

## 4. Build

Load the `hyperframes` skill if it is installed (see THIRD_PARTY.md); any tool that
renders HTML or cuts clips works. One file per scene. Write the plan as a shot list
with seconds, sizes and colours before the first scene.

- Take colours, shapes and type from the product itself.
- Story scenes and product scenes get different backgrounds, so the viewer always
  knows which is the real thing.
- Start on the need, readable in the first frame. End on the name and the exact
  command or address, held 3 seconds or more.
- One main move per shot. Text holds still while it is read: half a second plus 0.3
  seconds a word.
- Each sound has a visible cause and lands one frame after it. Check the licence and
  keep the credits.

**Explain with moving pictures.** Recordings of a terminal or a dense page show that the
product is real, but rarely explain it. Keep them to a few seconds each and give the idea
to simple animated diagrams:

- One idea per scene, 2 to 6 seconds. Each part appears when the voice names it.
- A colour means one thing for the whole film, for example yellow for the problem and
  green for solved.
- Zoom the recording to the part being named. Label who is speaking and what a file is.
- Finish with the same moment before and now, side by side.
- Where two things of one colour overlap, give the front one a dark edge and step the
  others down in shade. A tick or badge never has the colour of the card it sits on.
- Text keeps strong contrast in every state, including before it lights up. Crops and
  zooms never cut a word or an arrow in half.
- Labels that pop past their size must not touch a neighbour or cover their own bubble.

**Voice, music and captions**

- Write the script first, about 2.5 words a second, one short line per picture. The voice
  sets the timing. `clear-explainer/scripts/tts.py` records it with free local voices.
- Music carries the pace, so avoid background-music mush. Look for a clear beat and a
  quiet part that breaks into a loud one, put the problem under the quiet part, and land
  the break on the product's name. Start scenes on the beat: 60 / tempo x 4 seconds a bar.
- Read the licence on the track's own page. CC0 is safest for a public repository. Note
  the title, author, link and licence, and credit it even when that is optional.
- Turn the music down while the voice speaks, by about 10 dB, and back up between lines.
  Measure the voice at least 6 dB above the music, and the whole film near -15 LUFS.
- Write captions as a `.vtt` file and add it with `<track default kind="captions">`, so
  they show from the start and the viewer can turn them off. Play the film with them on:
  where one covers a button or words, move that cue with `position:` or `line:`. Nothing
  is burned into the picture unless the user asks. Buttons usually sit bottom centre, where
  captions land: check every scene that shows them.

## 5. Editing a video that exists

Work on a copy. List the cuts with their times first, then change only what was asked.
Speed up waiting, never reading. After a cut, look at the frames on both sides of it
and check the sound still lines up.

## 6. Look before you hand it over

1. Tile a frame every 1.5 seconds from the **rendered file** and read them in order. Do
   they tell the story without help?
2. View one text-heavy frame at 360 pixels wide. Unreadable means record it larger.
3. Look for the user's name, home path and email in the frames. Searching the recording file
   is not enough: typed text is stored one letter at a time. `--mask` handles that, and
   saves nothing if it still finds the text. Text drawn out of order can slip past it.
4. Play it in a browser from the place it is published: it must start, last the right
   time and fit a phone.
5. Give a fresh agent only the frames and the captions, and have it retell the film and
   list what confused it. Where the retelling is wrong, the film is wrong.
6. Run the finished sound through a local transcriber and compare it with the script.
7. Say what nobody did: a machine measured the sound, no person listened to it.

When the user reports one fault, watch the whole film again for that kind of fault, not
only the scene they named.

Deliver an MP4 with a fast start (for a website, use the lighter settings in
`product-site`), and a GIF for the README (800 wide, 12 frames a
second, about 5 MB at most: speed it up or shorten it to fit) that links to the player page, with a "Watch with sound" label in a top corner, because a GIF is silent. GitHub does not play a committed MP4 on its
file page: link to a page with a player, such as GitHub Pages.

## Seen in real use

The first cut of one demo used a drawn terminal, a caption strip and 27-pixel letters.
The user rejected the strip and asked for the real thing. Recording the real run showed
that the product could not save its report at all in an unattended session; the drawn
version had hidden that.

The second cut showed the real run, with effects only. The user liked the look but said
it was not obvious what the product did. The third gave most of the time to diagrams,
added a voice, music that opens on the name and optional captions, and was accepted. A
fresh viewer still found two lines that promised more than the product does, and two
scenes that needed a label.
