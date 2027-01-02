---
name: muse-talk
description: Make, update and change a Muse space for talking with a character by voice — the character's face icons for ten emotions made by image generation, a voice made with irodori-cpu or koneko-cpu, replies from Muse's agent spoken sentence by sentence while the face changes. Use when given github.com/nyosegawa/muse-talk, or asked to make a space to talk with a character, a talking companion, an AI friend with a voice and face (話し相手のスペース、キャラと話せるスペース、声で話せる、和角色聊天的空间, 캐릭터와 대화하는 스페이스, un espacio para hablar con un personaje), or to change such a space's character, faces, voice or look (ガワ、見た目、立ち絵、顔、声を変えて). Not for reading text aloud once (use the skill of irodori-cpu or koneko-cpu) or for spaces with no character.
---

# muse-talk

This skill makes a space where the user talks with a character. The user types (or, in the phone apps, speaks);
your Muse agent answers as the character in a task; each sentence of the reply carries an emotion, and the page shows
the face for that emotion while the sentence's voice plays.

**The character's language** is `ja`, `en`, `zh-Hans`, `ko` or `es`: `language` in `character.json`. It sets the page's words,
the language of the replies, and what speaks and listens:

| | `ja` | `en`, `zh-Hans`, `ko`, `es` |
|---|---|---|
| speaks (in this VM) | irodori-cpu | koneko-cpu |
| a sentence whose voice is late | is read in a spare voice, chibi-tts | is shown first, and spoken when the voice comes |
| listens (in the user's browser) | chibi-asr | Moonshine |

Talk to the user in the language they write to you in.

How it works, so that you can fix it when something goes wrong:

- The page's `talk` action starts a task with `ctx.agent.spawnTask`. **Another agent** takes it, not the conversation
  you are in, so the prompt carries the character, the last turns and what the character remembers
  (`server/src/talk.ts`).
- That agent sends the sentences (`saveReply`), then runs `scripts/speak-reply.py`, which keeps the server of
  irodori-cpu or koneko-cpu running in this VM and writes `<space>/shared/voice/turn-<id>-<n>.wav`. The space's
  privileged handler cannot speak itself: it starts afresh for every call and cannot reach 127.0.0.1.
- The page reads each file as it lands (`readVoice`). In Japanese, a sentence whose voice does not come in time is read
  with chibi-tts inside the handler (`chibiSpeak`), from model files kept in `<space>/voice/chibi/`.

| Where | What |
|---|---|
| `/home/hatch/muse-talk/` | a clone of this repository: `template/`, `scripts/`, this skill |
| `/home/hatch/workspace/ts-spaces/<slug>/` | the space (its folder, as your space tools make it) |
| `/home/hatch/irodori/voices/<id>.voice.gguf` | a Japanese character's voice, and `voices/notes.md` |
| `/home/hatch/muse-talk-data/<id>/` | the character's source images, kept for remaking faces, and `voice.json`, the voice of a character of another language |
| `/home/hatch/muse-talk-data/koneko-cpu/` | koneko-cpu and its model |

Only `/home/hatch` survives a replaced VM; everything above is under it.

## 0. Every time: update the clone, read it from there

A page of GitHub you read on the web may be an old cache. Run this, then read this file again from the clone:

```sh
if [ -d /home/hatch/muse-talk/.git ]; then git -C /home/hatch/muse-talk pull -q --ff-only
else git clone -q --depth 1 https://github.com/nyosegawa/muse-talk /home/hatch/muse-talk; fi
git -C /home/hatch/muse-talk log -1 --format='%h %cI %s'
```

## Choose the workflow

| The user asks | Do |
|---|---|
| to make a space to talk with a character | [Make a new space](#make-a-new-space) |
| to change how the space looks (ガワ, 背景, 色, レイアウト) | read [references/skin.md](references/skin.md) |
| to change the character's face, or remake one expression | read [references/faces.md](references/faces.md), then rebuild |
| to change the voice | read [references/voice.md](references/voice.md), then `speak-reply.py --setup` |
| to change the character's name, personality or way of talking | edit `server/src/character.json` (fields below), rebuild |
| for the character to remember or forget something | call the space's `remember` action (`{ "text": ... }`), or `listMemories` and `forget` |
| to update the space to a newer muse-talk | [Update a space](#update-a-space) |
| why the voice does not come, or comes late | [When something goes wrong](#when-something-goes-wrong) |

## Make a new space

### 1. Say what you will do, once

Before anything else, tell the user in a few lines, and ask once to go ahead: you will install irodori-cpu and its
model (Japanese, about 1.7 GB) or koneko-cpu and its model (other languages, 1.6 GB) if they are not here, make about
ten face images, make a voice (a few minutes, and the user picks from candidates), and build a space. The sample
character's faces and voice are ready. [references/voice.md](references/voice.md) says what each kind of voice fetches.
Muse checks requests that fetch and run code from outside; one clear list lets the user approve it in one step.

### 2. Ask about the character

Ask only what you cannot decide. If the user wants the sample, use 逆瀬川ちゃん from
`/home/hatch/muse-talk/examples/sakasegawa/` (her faces and voice are ready: skip step 3, and of step 4 do only the setup).
In another language, translate the fields of the template's `character.json`; her name is Sakasegawa in `en` and `es`,
逆濑川酱 in `zh-Hans` and 사카세가와 in `ko`.

- The language the character speaks. Take the one the user writes in, unless they say otherwise.
- Name, and an ASCII id for files (`sakasegawa`).
- How the character looks: an image the user attaches (best), or words.
- Personality and way of talking; first person (わたし, ぼく); what to call the user.
- The voice: the user's own recording, a recording of someone who agreed, or words (「明るく若い女性の声」).

### 3. Make the faces

Follow [references/faces.md](references/faces.md). The result is ten 512 px webp files, one per emotion, that the user
has seen as one sheet and accepted.

### 4. Make the voice

Follow [references/voice.md](references/voice.md). The result is a voice file that the user has heard and accepted.

### 5. Build the space

Follow [references/space.md](references/space.md): make a TypeScript space with your usual tools, copy the template in,
write `character.json`, put the faces, build and publish.

`server/src/character.json` fields: `language`, `name`, `title` (the space's title), `userName`, `firstPerson`, `persona`,
`speakingStyle`, `greeting` (shown before the first reply), `voice` (for Japanese `irodori.voiceFile`,
`chibi.voice`, which is `mio` or `yamato`, and `styleByEmotion`, how to speak each emotion as irodori-cpu's
`instructions`; for other languages `koneko.voiceFile`), `install.repoDir`,
`install.spaceDir` (this space's folder). Write the fields that people read (`title` to `greeting`) in the character's
language.

### 6. Start the voice and check one reply

Start the voice first:

```sh
python3 /home/hatch/muse-talk/scripts/speak-reply.py --config <space>/server/src/character.json --setup
```

It starts the server with the character's voice (up to about 15 s).

Then call the space's `talk` action yourself with
`{ "text": "はじめまして！" }` (a greeting in the character's language) and, within a minute, check that `getTurn` has
`segments` in that language and that
`<space>/shared/voice/turn-<id>-1.wav` exists. If either is missing, see
[When something goes wrong](#when-something-goes-wrong) before handing over.

### 7. Hand it over

Tell the user, briefly:

- On a PC, type and press Enter; the character answers aloud. The PC app opens spaces in a frame without a microphone,
  so there is no microphone button there.
- In the Android and iPhone apps, the microphone button lets them talk by voice. The first tap downloads the model that
  listens: 18 MB for Japanese, 36 MB for Spanish and Chinese, 49 MB for English, 76 MB for Korean.
- Muse restarts its VM now and then, which stops the voice's server. Opening the space after ten minutes without
  talking starts a small task that gets the voice ready (about 20 s). Until then a Japanese character uses a spare voice
  (chibi-tts); in other languages the sentence is shown and the voice follows.
- They can ask you to change the look, the faces, the voice, or to remember things.

## Update a space

Pull the clone (step 0). For a character of another language than Japanese, run `scripts/fetch-koneko.py` again: the
first release of koneko-cpu made voices hoarse. It leaves that release's `koneko-cpu/data/cpp/student_w4/` (0.3 GB)
behind, which you can delete. Copy from `template/` only what [references/space.md](references/space.md) lists as core
(`client/src/core/`, `client/src/App.tsx`, `client/src/Widget.tsx`, `server/src/actions.ts`, `privileged.ts`, `schema.ts`, `talk.ts`, `client/build.mjs`, new
migrations). Do not overwrite `server/src/character.json` or `client/src/character/`: those are the
user's. A `character.json` without `language` is Japanese, and stays as it is. One of another language without
`voice.koneko` was made before those had a voice: replies stay text until you make one
([references/voice.md](references/voice.md)) and add it. Compare `<space>/package.json` with
[references/space.md](references/space.md) too. For `client/src/skin/`, ask first: if the user never changed the look, copy the template's whole folder; if they
did, carry their changes over to it, since an old skin may use parts of core that have changed. Take away files the
template no longer has. Rebuild, and run `speak-reply.py --setup` if `scripts/` changed.

## When something goes wrong

| What the user sees | Look at | Usually |
|---|---|---|
| 「返事が届きませんでした」 ("No reply came") | whether a task ran for the turn | spawnTask failed or the task agent did not call `saveReply`; try once more |
| always the spare voice, or none | `<space>/shared/voice/status.json`, `/home/hatch/muse-talk/run/serve.log` | the server is down: run `speak-reply.py --setup`; or the voice file moved |
| the spare voice only in the first reply | when the server was started | the user spoke before the voice was ready (`warmVoice` in `actions.ts` starts it when the page opens) |
| the spare voice takes seconds | `<space>/voice/chibi/` | the models are missing: run `scripts/fetch-chibi.py <space>` |
| the page reloads by itself after a reply | `actions.ts` | an action the agent calls must not call `ctx.invalidateQueries()` |
| the microphone button is missing in a phone app | `micSupport()` in `core/input.ts` | the screen gives no microphone; typing still works |
| two characters of different languages, and each reply starts late | `speak-reply.py` | the VM has memory for one engine at a time, so the other's server is stopped and started again |

The voice files stay for a day; `speak-reply.py` removes older ones.
