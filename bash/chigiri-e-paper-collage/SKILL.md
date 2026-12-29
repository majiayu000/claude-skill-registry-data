---
name: chigiri-e-paper-collage
description: >-
  Transform personal photos into Japanese torn-paper collages
  (Chigiri-e) inspired by Kimura Setsu (木村セツ).
  Each piece comes from a real photograph. Explore the finished
  artwork interactively to discover where every piece came from.
  Use when users want to create or revise torn-paper art, make
  a traceable photo collage, or turn an album into a handmade-style
  illustration.
metadata:
  short-description: Turn everyday photos into traceable torn-paper art.
---

# Chigiri-e · Paper Collage

## Runtime

Resolve scripts and bundled resources relative to this SKILL.md. Resolve user paths from the original working directory. Keep runs outside the installed skill. Prefer the interpreter at `~/.venvs/chigiri-e-paper-collage/bin/python` when present, otherwise the active Python 3 environment. On first use run `python3 scripts/check_environment.py` with that interpreter. If dependencies are missing, see [local setup](references/setup.md). Use the same interpreter for all subsequent commands.

## Choose the route

If the request that invokes this skill begins with a route word, use that route. The words after it give the album, subject, image path and any extra constraints. This applies to `/chigiri-e-paper-collage ref photo.png` in Claude Code and `$chigiri-e-paper-collage ref photo.png` in Codex alike. If `ref` or `direct` arrives without an image, ask for the image. Without a route word, choose the route from the request.

- **`direct <image>` — an unannotated artwork explicitly supplied for direct use**: [register the supplied reference](references/designated-reference.md#直接登记用户提供的无标注定稿) and continue with guide tracing and real-material assembly.
- **`ref <image>` — a specific image designated as the subject reference** (including a finished illustration to be redrawn): follow [designated reference production](references/designated-reference.md). Use the original as the sole image input with the exact designated-subject prompt, then follow v2 for guide tracing and real-material assembly.
- **`album` — album, theme or preference**: develop and compare two candidate scenes.
- **`text <subject>` — subject specified in words**: keep that subject and compose its scene from the album.

For both `album` and `text`, start with section 1 of [the v2 workflow](references/album-v2.md). After summarizing each album’s theme, the agent composing the scene must read [the subject catalogue](references/subject-catalogue.md) before developing candidates or staging the named subject.

For every generated subject reference, including reference-only requests, have a fresh independent agent [read the unlabelled image](references/joint-review.md#independent-reference-reading) before approval or tracing. After a missed identification, repair the reference and get a new blind reading. For album and text-only subject requests, a second miss returns to topic selection within the user's constraints. For a designated image, use that same subject and follow the [visual review and retry steps](references/designated-reference.md#验收与返修). When the call budget runs out, compare all available versions, select the best even if recognition is still imperfect, and finish production with that version.

For album and text-only subject requests, the exact two paragraphs shown to the user are the sole input of the first artwork generation. Preserve their wording and blank line. Follow the [v2 execution contract](references/album-v2-production.md) for the CLI handoff, two geometry reviews, finite-stock trials, final assembly and independent blind reading. Use the image backend order specified below.

## Knowledge at the start of partitioning

On all four routes, keep the experience library out of subject choice, artwork prompts and tracing prompts. After both images are settled, read the entire `quick_reference` returned by `review-guide` or guide `select-best` once, before `outline-extract`. It covers seven stages. **Always read and apply the expanded thin-structure rule** to the clean artwork, both mask checks, material trials and final assembly. Record [visible sides or a specific exception](references/geometry.md#thin-structures) in the existing reviews, including local revisions.

If resuming without the handoff, read [the short sheet](references/knowledge/quick-reference.md) and [the mandatory thickness entry](references/knowledge/entries/KC-thickness.md) before continuing. Open other full entries only for ambiguity, a recurring defect or an example. Reuse the sheet across stages.

## Materials and placement

Once the cut geometry is approved, the agent choosing materials must read all six [Kimura work observations](references/kimura-observation.md) before writing the [material plan](references/album-v2.md#五逐片找料试贴正式贴) or searching for materials. Skip this reading for reference-only requests.

On all four routes, keep the approved composition and all reviewed paper boundaries fixed during selection. Follow [Agent-directed framing](references/materials.md#agent-directed-framing). Inspect the actual material atlas before search. Decide which native marks to show, where they should land and which distracting ones must stay out. Give the defining planes, identity features and visual accents explicit `frames`. Use [group intentions](references/materials.md#creative-selection-and-groups) to delegate ordinary repeated and supporting cuts. Each cut retains its exact source binding.

Use `photo` when recognizable photographic structure matters. Preserve purposeful `quiet` roles such as a smooth highlight. Review source context, the actual graded shape and the surrounding composition together. Compare wider options and inspect small windows. Before selecting, check eyes and other small details for accidental marks, and protect negative space and quiet neighbours. Rehearse swaps with only named pieces allowed to move.

Agent [automatic grading](references/materials.md#automatic-grading-limits) limits each cut’s visible median shift to **16 L\*** and **20 in the a\*b\* plane**. Plan source windows within both limits. Search ranks the actual graded colour against the intended strength alongside native colour and texture. Inspect `limited_piece_ids` and `grade_fit` in the trial, then check the whole subject and its key details. If a cut misses its role, try a closer window or another permitted source. These limits leave the viewer’s manual edits, saved settings and PNG export unchanged.

**Before locking materials on any route**, submit the inspected choices to `choose-materials`. At `AWAITING_TRIAL_REVIEW`, spawn a fresh independent agent without conversation history for the [trial art review](references/materials.md#independent-trial-art-review). Give it only its own task name, the request path and digest. Have the critic submit its own verdict with `review-trial`, then inspect the recorded result. On REVISE, change the flagged material, inspect the new trial and get a fresh critique. Allow two repairs. Never approve your own trial or override a rejection at quota. Only after `TRIAL_APPROVED` repeat the identical selection to lock it. Keep both independent identification readings separate.

After assembling the real materials, place the entire group of papers on the standard delivery canvas. Inspect its size, position, surrounding paper and small details at thumbnail and delivery size. If the group crowds the frame or sits awkwardly, use [`reframe`](references/geometry.md#final-placement) before approving the final image.

## Conversation and delivery

Briefly share the chosen idea, meaningful progress and decisions requiring the user. Keep optional reference or draft previews separate from the delivery gallery. If the host has no separate preview, use a labelled local image link in the update.

For [local revisions](references/joint-review.md#local-revisions-to-a-preferred-version), start from the user's preferred version and preserve the cuts, source framings and overlaps they liked.

Follow [final delivery](references/joint-review.md#delivery). Build the [self-contained viewer](references/joint-review.md#interactive-source-return-page) by default, check the title on desktop and mobile, and open it once in the default browser. Deliver the title, the selected real-material collage embedded once, and links to the original-size PNG and shareable HTML. If only artwork or an unverified assembly exists, keep it locally and report the stage in text.

End the unsigned delivery with one [optional stamp offer](references/optional-capabilities.md#post-delivery-stamp). Ask whether to add a personalized seal and handwritten date, and which name or inscription to use. Explain that the seal uses the first character or letter. Wait for consent.

## Timing

Default to compact recording. Repairs inherit the task mode. Count actual calls in [both modes](references/learning-workflow.md) against the [shared budget](references/iteration.md#continue-rather-than-abandon). For full recording, follow [tool and agent timing](references/timing.md#model-tools-and-agent-work). Stop built-in timers by call ID immediately on return, before inspection. The API times itself. Record planning and reviews, leave gaps unattributed and export the report and timing at delivery.

## Interface

Before `init`, [build the material manifest](references/joint-production.md#material-manifest-and-crop-windows) with measured dimensions, hashes and declared file origins. Register normalized crop windows only after geometry approval.

Follow [backend execution](references/image-backends.md) before freezing inputs. Use the first available backend in order **`chatgpt-imagegen` → `openai-api`**. Keep explicit provider and model choices unless the user changes them. In auto mode switch only for unavailability or call failure and disclose why. Gallery entries require no confirmation. Keep credentials and machine settings outside exports.

Send the exact frozen prompt and ordered images. First album/text calls take no images. Designated subjects, local edits and guide tracing take the single frozen image. Use `start-call` immediately before built-in artwork or guide calls and record actual results with `record-image` or `record-guide` for every backend.

Use [production commands and inspection](references/joint-production.md). Keep large evidence on disk. For older runs use the Git snapshot that created them. Only v16 loads here.

Deliver landscape at `1536×1024` and portrait at `1024×1536`. Explicit orientation wins. With `auto`, follow the selected composition. Reference and tracing share their own pixel grid.

Reuse only [verified paper assets](references/assembly.md#reuse-during-a-repair) within a run. Every formal assembly needs independent layers, full verification and visual review. See [performance measurements](references/performance.md) for full recording.
