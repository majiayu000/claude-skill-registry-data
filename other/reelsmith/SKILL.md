---
name: reelsmith
description: Make a finished short video (Instagram Reel, YouTube Short, TikTok, LinkedIn or X video) end to end with Reelsmith. Finds a topic worth posting, researches it, writes the script in the creator's voice, edits their clip or builds a story video with no footage, checks the real frames and writes the post copy for each platform. Use whenever the user wants a reel, short or video post, asks what to post, hands over a clip, a topic or a script, or asks for a hook, caption or posting plan, even if they never say "Reelsmith".
---

# reelsmith

One skill for the whole job, from "what should I post?" to a checked video and the words that go
with it. Reelsmith's MCP tools do the editing and draw every pixel. This skill is how to make the
choices they need: the topic, the script, the words to feature, the visuals, the checks and the post.

## The pipeline

| Step               | What you do                                                                     | Read                               |
| ------------------ | ------------------------------------------------------------------------------- | ---------------------------------- |
| 1. Creator profile | Load it, or make it with the user the first time                                | `references/creator-profile.md`    |
| 2. Topic           | No topic yet? Find fresh ones, rank them, let the user pick                     | `references/find-topics.md`        |
| 3. Research        | Open the primary sources; two sources for every key number                      | `references/find-topics.md#verify` |
| 4. Script          | Hook, stakes, body, twist, one CTA, in the creator's voice                      | `references/script.md`             |
| 5. Source          | Their clip (`analyze`), their voice only, or no footage (`story`)               | "Choosing the source" below        |
| 6. Beat map        | Map every beat to the words and visuals that carry it                           | `references/visual-beats.md`       |
| 7. Plan and render | `list_assets`, then `plan_edit` and `render`, following the style's guide       | the style's planning guide         |
| 8. Check           | `look` at the real frames, fix with `revise`, render again until they pass      | `references/qc.md`                 |
| 9. Post            | Copy for each platform, a cover frame, and a plan for the week if they want one | `references/post.md`               |

Start where the user is. A finished script skips to step 5; a clip with no script goes straight to
`analyze`, and its transcript becomes the script you check against step 4.

## Choosing the source

- **A clip of the creator talking:** `analyze` it. A real face and voice beat any backdrop, so ask
  for a clip whenever the creator is willing to record one.
- **A voice recording but no video:** `story` with `voiceoverPath`. Words are timed from the voice.
- **Nothing recorded:** offer both. Either they record a take reading your script (tips in
  `references/script.md#recording`), or you make a `story` video from the script now.
- **A long talk or podcast:** `analyze`, then cut one idea out of it. One idea per video.
- **Their past reels as a reference:** `clone_style` on 3–5 local files learns their cut pace and
  caption habits. Put the profile in the plan.

The `edit_reel` prompt starts an edit with the style's guide loaded; use it when the user asks for
"a reel" with no other context.

## Hard rules

1. **Reelsmith draws, you decide.** Never write animation, motion or frame-drawing code, and never
   make frames yourself. If Reelsmith can't show something, change the plan or tell the user.
2. **The style's planning guide is mandatory.** It arrives with `list_assets`, `analyze`, `story`
   and `edit_reel`. Where this skill and a guide differ on an engine choice, the guide wins.
3. **Facts come from sources you opened this session.** Every number, date, price, benchmark and
   quote. Data visuals take their numbers from the spoken words, never from your memory.
4. **First person only when true.** "I built", "I tried", "I use" only for what the creator really
   did. Ask when unsure; never invent an experience to make a script land.
5. **Footage stays on this computer.** Never upload it and never fetch videos from links.
6. **Say the size before any download** with `install_assets`.
7. **Not done until checked.** Don't call a video finished before its frames pass
   `references/qc.md`.

## What to hand back

- The video file paths, one line per canvas.
- The script as spoken, and the post copy for each platform in its own block, ready to paste.
- The sources: a link behind every number.
- What you checked, what you couldn't check, and the three changes you'd make next.
