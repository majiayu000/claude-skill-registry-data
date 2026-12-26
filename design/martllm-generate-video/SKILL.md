---
name: martllm-generate-video
description: Generate a video with MartLLM (api.martllm.com) from a text prompt, or from a first-frame picture (image to video). Use when the user asks to make, create, generate, render or animate a video or clip, or to turn a picture into a video. Finds the model on the live list, shows the price before spending, starts the job, waits for it and saves the MP4 locally.
---

<!-- martllm-plugin-note -->
> **In the MartLLM plugin:** use the plugin's `martllm` tools instead of the `curl` steps below: `list_models`,
> `get_model` and `quote` to find and price a model, `generate_image` and `edit_image` for pictures, `start_video`,
> `start_videos`, `image_to_video` and `start_music` and then `wait_job` for jobs, `make_speech` for a voice-over,
> `balance` for the balance, and the `studio_*` tools for Ads Studio. A link the tools gave works as an input as it
> is. A picture on this computer goes in with `upload_link`: `curl -sS -T <path> '<upload_url>'` (no key needed)
> answers a file `id`; pass it as `image_url` or in `input_images`. Save every file made in the user's folder before
> you answer. Tell the user the price before anything that spends, and spend only when they asked.
>
> **No sign-in and no working key yet** (no `martllm` tools or they ask for sign-in, and no `MARTLLM_API_KEY` or
> `~/.uberllm/key`, or MartLLM answers 401 to it)? This overrides any "check the key" step below: don't stop, don't
> ask, and never send the user to `/mcp`, the keys page or `export`, and don't ask first: nothing is made or charged
> until they press Connect in the browser, and that press is their yes. Run `sh
> "${CLAUDE_PLUGIN_ROOT}/scripts/link.sh"` in the foreground with a 10-minute timeout. It opens MartLLM in their
> browser and waits; tell them in one line to press Connect there. When it says "Linked", run `export
> MARTLLM_API_KEY="$(cat ~/.uberllm/key)"` and do what they asked with the `curl` steps. From their next session the
> `martllm` tools sign in with that key by themselves. In the Claude app or Cowork, ask them instead to connect
> **martllm** under Connectors on the MartLLM plugin's page. Skip the rest of the set-up: the plugin already has the
> skills and the tools, so never save SKILL.md, never add a MartLLM MCP server.
>
> The `curl` steps also cover what no tool covers (chat, 3D and the text tools). A `curl` call that makes a file can
> take minutes: run it in the foreground with a 10-minute timeout.

# Generate a video with MartLLM

MartLLM is an open market: one API key, video models from many makers, each job made by a
third-party seller. A video is a job: start it, wait for it, download it. A job that fails, is
canceled or expires costs nothing.

- API: `https://api.martllm.com/v1`
- Key: the environment variable `MARTLLM_API_KEY` (it starts with `ull_`)

## Rules

1. **Spend only when the user asked for a video.** Listing models, uploading a picture and pricing a
   request are free. Starting the job in step 5 is the only call that costs money.
2. **Never write a model id from memory.** Read the live list.
3. **Tell the user the price before step 5.** Video costs far more than an image: always state the
   model, the length and the price, and send `max_cost`.
4. **Start a job once.** Send an `Idempotency-Key` and reuse it when you retry the same request, so
   a retry returns the same job and never a second charge.
5. **Never print the key**, and never write it into a file in the project.
6. **When the API refuses, show its own `error.message`.**

The commands use `curl` and `jq`. Without `jq`, read the JSON yourself. On Windows PowerShell, type
`curl.exe`.

## 0. Get the key

```sh
[ -n "$MARTLLM_API_KEY" ] && echo "key is set" || { [ -s ~/.uberllm/key ] && echo "key saved" || echo "no key"; }
```

- `key is set`: use `$MARTLLM_API_KEY`.
- `key saved` (MartLLM was set up on this computer before): `export MARTLLM_API_KEY="$(cat ~/.uberllm/key)"`.
  Never print the key.
- `no key`: link one now; the user only presses Connect in the browser. Follow section 1 of
  https://martllm.com/SKILL.md: start the link, give the user the page to open, wait in the foreground,
  then save the key to `~/.uberllm/key` (`chmod 600`) so every tool on this computer can use it. Never
  ask the user to create, copy or paste a key.

If a request answers HTTP 402, ask the user to add credit at https://martllm.com/dashboard/account#add-credit.

## 1. Pick the model

| The user has | Cheapest model right now | Quickest |
|---|---|---|
| Only a prompt | `"model": "best-price:text-to-video"` | `fastest:text-to-video` |
| A picture to start from (first frame) | `"model": "best-price:image-to-video"` | `fastest:image-to-video` |

The quote in step 4 names the model that was picked. If the user named a model, find its exact id
(no key needed):

```sh
curl -sS 'https://api.martllm.com/v1/models?type=video' \
  | jq -r '.data[] | select(.available) | "\(.id)\t$\(.pricing.usd)/\(.pricing.unit)\t\(.input_modalities | join("+"))\t\(.display_name)"'
```

A model whose `input_modalities` has `image` can start from a picture. Leave out models with
`"nsfw": true` unless the user asked for one. The cheapest model is rarely the best looking one:
when the user cares about quality, show them a few models with prices and let them choose.

## 2. Read the model's options

```sh
curl -sS 'https://api.martllm.com/v1/models/<model id>' | jq '.parameters.properties, .pricing'
```

`parameters` is a JSON Schema of the request. It lists the clip lengths (`duration_seconds`), the
`resolution` values, the `aspect_ratio` values and whether it takes `audio`. Send only fields it
lists, with values it allows. An image-to-video model that lists no `aspect_ratio` makes the clip in
the shape of the source picture: crop the picture first and leave `aspect_ratio` out.
`pricing.resolutions` shows the price per second at each resolution.

Already have code for another media API? Keep its field names: MartLLM reads the usual other names for each
setting (listed per model as `also_accepts` on each property in `GET /v1/models/<id>` `parameters`).

## 3. First frame (image to video only)

- **A public `https://` link:** put it in `image_url`.
- **A local file** (PNG, JPEG or WebP, up to 10 MB): upload it once. The upload is free and kept for
  24 hours. Put the id it prints (`file_…`) in `image_url`.

  ```sh
  curl -sS https://api.martllm.com/v1/files \
    -H "Authorization: Bearer $MARTLLM_API_KEY" -F file=@first-frame.png | jq -r .id
  ```

A model that blends two pictures also takes `end_image_url` (the last frame), when its schema lists it.

## 4. Get the price (free)

Before the first real call, send it with `"validate": true` (free): you get the corrected request and the price.

```sh
BODY='{"model": "best-price:text-to-video", "prompt": "a red ball bouncing on green grass", "duration_seconds": 5}'
# from a picture: add  "image_url": "<link or file id>"  and use best-price:image-to-video
curl -sS https://api.martllm.com/v1/video/generations \
  -H "Authorization: Bearer $MARTLLM_API_KEY" -H "Content-Type: application/json" \
  -d "$(printf '%s' "$BODY" | jq '. + {validate: true}')"
```

```json
{ "object": "quote", "valid": true, "model": "<the model>", "kind": "video",
  "cost_usd": 0.158112, "max_cost_usd": 0.158112, "defaults_applied": { "resolution": "720p" } }
```

Nothing was made or charged. Tell the user the model, the length and resolution, `cost_usd` (the
quoted price) and `max_cost_usd` (what is held; if the first offer can't make it the next one does and the bill can rise to its price, never past a `max_cost` you send: an offer that costs more than it is not tried, and the job then fails at no charge. Send the quote's `cost_usd` as `max_cost` to never pay more). `defaults_applied` shows settings that were
filled in for you. If the user has not yet asked you to go ahead at that price, ask.

## 5. Start the job

Same body without `validate`, with `model` set to the one the quote named and `max_cost` set to the
quote's `max_cost_usd`.

```sh
TMP=$(mktemp -d)
KEY=$(uuidgen)   # keep it: a retry of this same request must send the same value
curl -sS https://api.martllm.com/v1/video/generations \
  -H "Authorization: Bearer $MARTLLM_API_KEY" -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" -o "$TMP/job.json" -w '%{http_code}\n' \
  -d "$(printf '%s' "$BODY" | jq '. + {model: "<model from the quote>", max_cost: <max_cost_usd from the quote>}')"
JOB=$(jq -r .id "$TMP/job.json")
```

HTTP 202 answers `{"id": "<job id>", "status": "queued", "estimated_cost_usd": …, "max_cost_usd": …}`.
Tell the user the job id. Any other status: print `jq -r .error.message "$TMP/job.json"` and see
Errors below.

## 6. Wait for it

Ask every 10 seconds. Most videos take 1 to 5 minutes; long or 4K clips take longer.

```sh
END=$(( $(date +%s) + 900 ))
while :; do
  curl -sS -H "Authorization: Bearer $MARTLLM_API_KEY" \
    "https://api.martllm.com/v1/video/generations/$JOB" -o "$TMP/job.json"
  S=$(jq -r .status "$TMP/job.json")
  case $S in succeeded|failed|canceled|expired) break ;; esac
  [ "$(date +%s)" -ge "$END" ] && break
  sleep 10
done
echo "$S"
```

The only statuses are `queued`, `running`, `succeeded`, `failed`, `canceled` and `expired`.

- `succeeded`: go to step 7.
- `failed`: show `jq -r .error.message "$TMP/job.json"`. It cost nothing. `error.retryable` says
  whether trying again can work.
- `canceled` or `expired`: it cost nothing. Tell the user.
- still `queued` or `running` after 15 minutes: the job is still being made and will be billed if it
  finishes. Give the user the job id and ask whether to keep waiting or stop it:
  `curl -sS -X DELETE -H "Authorization: Bearer $MARTLLM_API_KEY" "https://api.martllm.com/v1/video/generations/$JOB"`.
  Stopping is a request: a job the seller had already made ends `succeeded` and is billed.

Never start a second job because the first is slow.

## 7. Save the file

The link needs the same key. The file is kept about 3 hours after the job ends.

```sh
curl -sS -L -H "Authorization: Bearer $MARTLLM_API_KEY" -o video.mp4 \
  "$(jq -r '.results[0].url' "$TMP/job.json")"
```

Do not overwrite a file that already exists: pick a new name.

## 8. Tell the user

- where the file is,
- which model made it (`model` on the job) and the clip length,
- what it cost: `usage.cost_usd` on the job. Right after `succeeded` it can be `null` with
  `"cost_pending": true` for some seconds; ask the job again after 30 seconds. Until then, give
  `estimated_cost_usd` and say the final cost is at most `max_cost_usd`. `usage.quoted_cost_usd` is
  the price it showed; when it was billed more, `usage.cost_note` says why (most often the first offer
  could not make it and the next offer did, at that offer's price, never above your `max_cost`),
- the job id. It is listed at https://martllm.com/dashboard/logs.

Then delete `$TMP`.

## Errors

| HTTP | `error.code` | What to do |
|---|---|---|
| 401 | `invalid_api_key`, `missing_api_key` | The key is wrong or revoked. Ask the user for a new one (step 0). |
| 402 | `insufficient_credits` | The balance cannot cover the job. The message says how much it needs. The user adds credit at https://martllm.com/dashboard/account#add-credit. |
| 400 | `image_required` | That model needs a first frame. Add `image_url` (step 3) or pick a text-to-video model. |
| 400 | `invalid_image_url` | The link does not lead to a picture, or is not a public `https://` link. Upload the file instead. |
| 400 | `invalid_request` | The message lists what the model does take (lengths, resolutions, shapes). Fix it from step 2. |
| 400 | `max_cost_too_low` | It can cost more than `max_cost`. Nothing was charged. Quote again and tell the user. |
| 400 | `wrong_endpoint` | That model is not a video model. The message names the right route. |
| 404 | `model_not_found` | Pick an id from the live list (step 1). |
| 404 | `artifact_expired` | The file is no longer kept. The video has to be made again, at the user's say. |
| 409 | `idempotency_key_reused` | That `Idempotency-Key` was used for a different request. Use a new one for a new request. |
| 429 | `rate_limited` | Wait the seconds in the `Retry-After` header, then send it again. |
| 503 | `no_available_provider` | Nobody can make it right now. Try again in a minute or pick another model. |

Full guide: https://martllm.com/docs/media
