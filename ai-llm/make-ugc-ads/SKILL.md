---
name: make-ugc-ads
metadata: {packVersion: 1.14.0}
description: >-
  Makes a funny short UGC video ad for what the user sells out of one of twelve finished ads,
  whose scripts and film requests are in this folder: it keeps the idea, writes it new for their
  product or service, and films it in one call on Muse Video 2 through the Novoads REST API. Use
  for an ad "like one of your examples", one of the twelve by name (Croissant Hair, That's My
  Husband, Are You The Chicken?), "a funny ad for my shop", "an ad people watch to the end",
  "ideas for a UGC ad", a street interview ad or a podcast ad. Writes the script and the film
  request with no API key, then prices the film live and asks before it spends. Not for an ad
  with a script or a plan already, or a plain one where somebody talks about the product
  (novoads-api, where it is installed); not for somebody else's video ad (clone-video-ad); not for an app with a screen
  recording (hook-app-ad).
---

# UGC ads with an idea

Twelve finished ads of ours, each with its film, its script, its film request and its actor. This skill
takes one, keeps the idea and writes it new for what the user sells. Muse Video 2 then films it in one
call: one upright film with its own voices and sound, 12 to 26 seconds long.

**These ads stay on Muse in every language**, because the idea needs one film: the rules in `novoads-api`
that send an ad to `omni-flash`, by its language, the date or the hour, are for a plain talking ad. We have
filmed English and Spanish this way. In another language, say before the price that it is a first try.

**This skill owns the idea, the script and the film request. The HTTP mechanics belong to the pack:**
uploads, polling, status codes, credits and video QA are in
[`../novoads-api/SKILL.md`](../novoads-api/SKILL.md) and
[`reference.md`](../novoads-api/reference.md). How a request is written for this model is in the
[Muse guide](../../shared/skills/muse-video-2/prompting/guide.md).

## If `../novoads-api/` or `../../shared/` is not on disk

In a full copy `shared/` and `logs/` stand at the repo root: look there first. Not there: this skill was
installed alone, or with the other skills and nothing else. Fetch each missing file from
`https://raw.githubusercontent.com/novoads/agent-skills/main/<path>`, where `<path>` is
`skills/novoads-api/SKILL.md`, `skills/novoads-api/reference.md`,
`shared/skills/muse-video-2/prompting/guide.md` or `logs/README.md`. Some installers bring this page
alone: then its own files are missing too, and `<path>` is `skills/make-ugc-ads/` and
`references/ads/<name>.md` for the ad they chose, `actors/<name>.jpg` for its actor's photo, or
`scripts/check-film-request.py` (`<name>` is the one in the table's link). Or take everything at once with
`git clone https://github.com/novoads/agent-skills.git`. That install has no
`scripts/check-novoads-env.sh` either, so set `NOVOADS_API_KEY` in the environment yourself and let the
first call report the key. Installed on its own, this skill also takes a plain ask ("a UGC ad for my
face cream"): go to step 1 and offer the ideas that fit.

## Before anything

**Writing needs no key.** Steps 1 to 4 end with a script and a film request the user keeps, and they
charge nothing. The key is for step 5 on.

- **Base URL:** `https://api.novoads.ai/v1` (host overridable with `NOVOADS_BASE_URL`, host only).
- **Auth:** `Authorization: Bearer $NOVOADS_API_KEY`, read from `.env` at the repo root.
- **Check:** `./scripts/check-novoads-env.sh`. If it is missing, run `./scripts/setup.sh`.
- **Never** print API keys, commit `.env`, or paste a key into `MASTER_CONTEXT.md`.

> **REST key required. A Novoads MCP connector is not a substitute.** If
> `NOVOADS_API_KEY` is missing or still the placeholder, stop before any
> generation work and tell the user: "Before continuing, create an API key at
> <https://novoads.ai/dashboard/settings?tab=api> and paste it into `.env`."
> That holds even when `mcp__novoads__*` tools are connected and authenticated in
> the session. Never call `mcp__novoads__*` tools from this repo's workflows: they
> are a different surface with different tools and behavior.
> Repo installs verify with `./scripts/check-novoads-env.sh`; a solo
> install checks `NOVOADS_API_KEY` in the environment.

**Pack version.** Every `/v1` response carries `X-Novoads-Pack-Version`; mention a newer pack at <https://github.com/novoads/agent-skills> only when that header names a version NEWER than this file's `metadata.packVersion` — equal or older is nothing to say, and it is never a reason to stop.

A `401` means the key is wrong, revoked, or from another account. A `403` with
`error.details.reason` of `plan_required` or `subscription_inactive` means the key is fine and the
account has no live subscription: plans are at <https://novoads.ai/pricing>. No account yet:
**<https://novoads.ai/?utm_source=claude-code&utm_medium=github&utm_campaign=skill-pack>**

## The twelve ads

Every brand and every face in them is made up. The name opens the ad's file: its film, what never
changes, what changes, the script and the film request.

| Ad | Kind | The idea | It fits when |
|---|---|---|---|
| [Please Don't Tell Him](references/ads/please-dont-tell-him.md) | UGC | People stuck in a small trouble stand in a museum | it ends a small trouble one can see on a person |
| [Croissant Hair](references/ads/croissant-hair.md) | UGC | She looks silly and says it first; then we see what it was for | using it looks silly for a while |
| [Those Are Not Socks](references/ads/those-are-not-socks.md) | UGC | A mess, called by the wrong name, and one move that ends it | it takes a mess away, a messy bill too |
| [Which Cup Is Mine?](references/ads/which-cup-is-mine.md) | UGC, a voice over quick pictures | A riddle, and the marks the old thing leaves everywhere | the old thing leaves a mark behind |
| [Can You Hear Me?](references/ads/can-you-hear-me.md) | Talking face | The ad gives you a small test, and you fail it | a yes-or-no question would surprise its buyers; services too |
| [That's My Husband](references/ads/thats-my-husband.md) | Talking face | She drinks her coffee while the old way goes wrong behind her | the old way looks bad from some steps away |
| [You Only Ironed The Front](references/ads/you-only-ironed-the-front.md) | Talking face | She sees at one look that you did half the job | people do this job only halfway |
| [There Is No Zero](references/ads/there-is-no-zero.md) | Street interview | "One to ten?" "Zero." We see why for one second | the trouble has one terrible picture |
| [Are You The Chicken?](references/ads/are-you-the-chicken.md) | Street interview | A man in an odd spot answers with a straight face | it changes somebody's situation: a course, a job, an app |
| [I Drive, He Works](references/ads/i-drive-he-works.md) | Street interview | The owner and his odd helper: which of you is in charge? | any business, a small firm most of all |
| [The Paint Is Innocent](references/ads/the-paint-is-innocent.md) | Podcast | A very serious story from work: people blame the wrong thing | people blame the wrong thing when it goes bad |
| [The Wrong Direction](references/ads/the-wrong-direction.md) | Podcast | His proudest moment was a big mistake | any product |

## The flow

1. [Which ad](#1-which-ad)
2. [What they sell](#2-what-they-sell)
3. [Gate 1: the script](#3-gate-1-the-script), approved on its own
4. [The film request](#4-the-film-request), written and checked
5. [Gate 2: the price](#5-gate-2-the-price): film and captions, one yes
6. [The film](#6-the-film), sent once
7. [Look before they do](#7-look-before-they-do)
8. [Captions, and hand over](#8-captions-and-hand-over)

### 1. Which ad

- **They named one:** that one.
- **They named none:** choose the two or three that fit what they sell best, from the last column. Show
  each with its name, one line on what would happen in **their** ad, and the link to our film. Ask which
  one. Never all twelve.
- **They leave it to you:** take the best one and say why in one line.
- **None fits, or they have an idea of their own:** say so, and go to `novoads-api`.

Read the chosen ad's file whole. "Fits badly when" is there to be said: an ad that needs its joke
brought in from outside is a weak one, and another of the twelve is one line away.

### 2. What they sell

Look before you ask: `MASTER_CONTEXT.md`, `references/products/`, and the page they linked. Then ask
once for what is still missing:

- what it is called, what it does for a person in the user's own words, and who buys it;
- **one photo of it**, when it is a thing. Without one the film shows a product that the model makes up:
  say so. A service, an app or a place needs none;
- the language of the ad.

A price, a number, a result or a promise stands in the ad only when they gave it to you.

### 3. Gate 1: the script

Take the ad's script as your model and write the whole script new for their product, in the same form:
title, length, then each clip with what is seen and what is said.

- **Keep the idea and the order things happen in.** "What stays" stays; "What changes" is yours.
- **64 spoken words at most.** 12 seconds hold about 22, 15 about 30, 20 about 45, 25 about 60. `LENGTH` in
  our files is the finished ad, and some were filmed up to 4 seconds longer. Yours is what the check says.
- **Their name is said once, out loud.** The name of our own brand is in no line and on no label.
- Somebody always talks, and only grown-ups do: no child, no animal and no thing says a word. When two
  talk, one is a man and one is a woman.
- No music, and no writing over the picture. What people should know, a price or a site too, is said the
  way people say it.
- An app or a site: a phone shows us its back. The film cannot show a screen that must be read.
- **The ad's own actor plays it.** Never ask who should. When they want somebody else: another of the
  twelve in [`actors/`](actors/), a face in `references/influencers/`, or one from `GET /v1/actors`.
  Then change only the words that depend on it: the age, he or she, a husband or a wife. Never somebody
  famous, a child, or a real person who has not agreed.

Show the script in the chat, with its spoken words counted, and ask what they would change or whether
this is the one. **A yes to the script is not a yes to a price.**

### 4. The film request

Read the [Muse guide](../../shared/skills/muse-video-2/prompting/guide.md). Then rewrite the ad's film
request for the new script: ours shows the form and how much to say, the guide says what this model gets
wrong. All of it in English but the spoken lines.

- **The pictures:** the photo of what they sell is `@Image1` and the actor is `@Image2`. With no photo,
  the actor is `@Image1`. Look at their photo yourself and say what is on it: the shape, the colours,
  the name on it in capitals.
- **It is one film**, filmed by a phone in daylight, four hard cuts at most. Which Cup Is Mine? may have
  seven.

Save both, then let the script beside this file read them:

```bash
mkdir -p outputs/<name>
# outputs/<name>/script.txt   the approved script
# outputs/<name>/request.txt  the film request, alone
python3 <this folder>/scripts/check-film-request.py --script outputs/<name>/script.txt \
  --request outputs/<name>/request.txt --pictures 2 --example croissant-hair
```

`--pictures` is how many you send, and `--example` is the ad it came from (the name of its file). It
prints one line for each fault: mend only that, and run it until it says `ready`. Then it gives the
`durationSeconds` to send and says which picture goes first. Go once through the guide's
[second reading](../../shared/skills/muse-video-2/prompting/guide.md#read-it-a-second-time): it asks
what code cannot see.

**No key yet:** give them both files and say what is left. The canonical line above says how to get one.

### 5. Gate 2: the price

Price the film and its captions in one call. It charges nothing. Here and in step 6, 22 stands for the
seconds the check gave you and `en` for the ad's own language:

```bash
jq -n --rawfile p outputs/<name>/request.txt '{kind:"list",items:[
  {kind:"video",model:"muse-video-2",durationSeconds:22,aspectRatio:"9:16",language:"en",prompt:$p},
  {kind:"caption",preset:"tiktok-no-box"}]}' |
curl -sS -X POST https://api.novoads.ai/v1/estimates \
  -H "Authorization: Bearer $NOVOADS_API_KEY" -H "Content-Type: application/json" --data-binary @-
```

**No Whisper on this computer** (`novoads-api`, step 7): add `{kind:"transcript"}` to the list, because
hearing the finished ad then uses credits too.

Show the film, the captions, the transcript when it is in the list, the total and the balance, each from
the answer, and the wait: usually 3 to 7 minutes, sometimes 20, on a bad day more. **Run `date -u +%H`
first:** from 21 to 03 this model is often slow or fails, so say that too. Say that a film that fails
gives its credits back and is sent once more by itself, for the same price. Then ask for one yes. They can
leave the captions out. Not enough credits: *Credits short* in `novoads-api`. The estimate's `warnings`
are written for other models: the check of step 4 wins.

### 6. The film

Upload the pictures, each with its exact size in bytes (`novoads-api`, step 1). Put their ids in
`referenceAssetIds` in the order the check printed, `picture 1` first: in another order the film shows the
wrong person or the wrong thing. Then send the film **once**:

```bash
jq -n --rawfile p outputs/<name>/request.txt '{model:"muse-video-2",durationSeconds:22,
  aspectRatio:"9:16",language:"en",prompt:$p,
  referenceAssetIds:["PRODUCT_ASSET_ID","ACTOR_ASSET_ID"],idempotencyKey:"a-new-key-for-this-film"}' |
curl -sS -X POST https://api.novoads.ai/v1/videos \
  -H "Authorization: Bearer $NOVOADS_API_KEY" -H "Content-Type: application/json" --data-binary @-
```

It answers `202` with a `jobId`, charged now. Write the line in `logs/novoads-api.jsonl` (the format is
in [`logs/README.md`](../../logs/README.md)), and poll `GET /v1/generations/{jobId}` every 15 seconds.
`queued` with a `queue` means it waits for a place and starts by itself. **Never send the same film
again while one runs.** Save it with `/watch` as `outputs/<name>/film.mp4`.

### 7. Look before they do

Run the video QA of `novoads-api` (step 7). With Whisper it costs no credits; without it, hear the words
with the `POST /v1/transcripts` they said yes to. Then read four things:

- **The words** are the script's, each once, and their name sounds like their name.
- **The end:** the last word is whole.
- **The thing they sell** looks like their photo, with its name spelled right, and there is only one.
- **The face** is one person from the first shot to the last, and nobody has a hand too many.

Something is wrong: say what, with the second it happens at. A new film is a new price and a new yes:
change only the lines of the request that caused it.

### 8. Captions, and hand over

The captions they said yes to go on now, with `POST /v1/captions` and `"preset":"tiktok-no-box"`, the
look most of our twelve have. A name that was heard wrong: send the words yourself in `lines`
(`novoads-api`, *Burned-in captions*).

Give them the folder, the film with and without captions, and what it cost, added up from each job's
`creditsCharged`. Offer one next step: another of the twelve for the same product, or a new first line.

## When something is refused

| Answer | What to do |
|---|---|
| The film is `failed` or `blocked` | Its credits came back. `blocked`, or a `reasonCode` of `moderation`: change what was refused, show it, and price it again. Any other: send it once more with a new key; the yes covers it. After an `input_image_...` reason, mend that picture first ([`reference.md`](../novoads-api/reference.md)). Failed again: stop and say so |
| `422` | Refused for what it says, and nothing stays charged. Change that, show it, and ask again |
| `503`, `details.reason: model_unavailable` | Muse takes no job just now, and nothing was charged. Wait some minutes and send the same call with the same key |
| `429` | Too many jobs wait already. `details.reason` says which; wait, never loop |
| `402` | Not enough credits, and nothing was charged: *Credits short* in `novoads-api` |
| `400` | Nothing was charged. The message names the field. Send no `resolution`, no `audioEnabled` and no start picture beside `referenceAssetIds` |
| `500` or a timeout | It may have run. Send the same body with the same `idempotencyKey`: it never charges twice |

**Muse will not make it today, and they need an ad now:** the idea lives in these seconds and cuts, so
do not send the request to another model. Offer a plain talking ad with `novoads-api`.

## Boundaries

| The user wants | Skill |
|---|---|
| A plain ad: somebody talks about the product, or a script they already have | `novoads-api` |
| Somebody else's video ad, rebuilt for their product | `clone-video-ad` |
| An ad for an app, from their own screen recording | `hook-app-ad` |
| An ad in the look of an animated film or of clay | `pixar-ad`, `claymation-ad` |
| A still picture ad | `chatgpt-image-ad`, `nano-banana-image-ad`, `clone-image-ad` |
| Captions on a video they already have | `caption-video` |
