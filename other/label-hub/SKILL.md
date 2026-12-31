---
name: label-hub
description: "Label pictures with a model and the user in a browser hub."
when_to_use: "Use when pictures need labels for training, a model's labels need checking, or a classifier or detector should learn from the user's corrections; not for design approval (ac:review-hub)."
---

# Label hub

Whether a model has to be trained at all, and which kind, is `ac:vision-model`; come here once pictures need labels. A model labels each picture with a confidence, the user answers in the browser only the doubtful items and a random blind sample, and `export` writes the dataset. Tasks live in `.ac/label/`.

## Rules

- The answers are the user's: never answer, discard or finish a queue for them, or a model label is recorded as human.
- A stated percentage is not accuracy (in trials it said 0.95 on every easy picture, and 0.6 where the model was right 6 times in 7). Only the blind sample says how often the model is right; quote its interval, not the point value.
- Draw the sample before the first review: an item answered with the suggestion in view cannot measure the model, so `sample` leaves it out. Draw it at full size: once the user has reviewed items, or a dataset with training items was exported, it can shrink but not grow, because only the easy items would be left to draw.
- Never tell the user which items are blind with what the model said about them, or read them a pending item's prediction from `predictions/*.jsonl`: the blind answer would become agreement.
- Claude labels. Use Kiro (`--runner kiro`) only when the user names it for this job, and then instead of Claude, not beside it.
- Pictures go to the model provider behind the runner, and so does one you open. Ask before sending people, plates, homes, documents or customer data, unless the user already named the runner for these pictures.
- Predictions are immutable: a better prompt, model or guide is a new run. Change the store only through `ac label`.
- Try the flow with your own test answers only in a scratch copy, never in the user's task.

The CLI is `node "${CLAUDE_PLUGIN_ROOT}/cli/ac.js" label`, written `ac label` below; run it from the project root or pass `--dir <root>`. `--help` lists every flag. In a later session start with `ac label status <task>`.

## 1. Write the task with the user

Look at 10 to 20 pictures, then agree on the fields, options and guide: what counts as yes, border cases, when "unsure" is right. The guide is the model's prompt and the user's instructions, so ambiguity costs twice. Fields that need different pictures or attention are separate tasks.

For a `box` field where one large thing fills the picture, set `overlap` to 0.7, because a box drawn blindly over the middle of the picture often reaches the default 0.5. Such a trivial answer is scored in section 4.

Read `${CLAUDE_SKILL_DIR}/references/task-schema.md` before writing a task, items, predictions or answers file. Keep the task draft outside `.ac/`; `init` on it again applies edits.

```bash
ac label init shelf --from labelling/shelf.json
ac label add shelf --items labelling/items.jsonl
```

The items file holds the pictures of each item and `meta`, such as the time or drive id a later split needs; items are not edited later. A one-picture task can use `add --images <dir>` instead. Pictures must lie inside the project.

## 2. Draw the sample

```bash
ac label sample shelf --size 100
```

Fewer than 30 measures nothing. With 100, 95 right means 89% to 98%. When the user wants only a spot check, a size of 3 to 5 is fine: it shows a badly wrong model and no accuracy, so say that instead of quoting a percentage. A smaller `--size` later releases unanswered items at random and keeps the answered ones, so for 5 more checks after 6 answers pass 11.

## 3. Pilot

Try two or three pairs of model and `--per` (pictures per prompt) on the sample. Read the prompt with `--dry-run`, then run each with Bash `run_in_background: true`:

```bash
ac label run shelf --sample --runner claude --model haiku --per 5 --dry-run
ac label run shelf --sample --runner claude --model haiku --per 5
```

Open the page (step 6) meanwhile; the user answers the sample blind. Start cheap: Claude `haiku` or Kiro `claude-haiku-5.5`, 5 pictures per prompt for plain fields, 1 for shapes. Accuracy short: a stronger model (`sonnet`). Accuracy fine: more pictures, up to 20 (Claude) or 10 (Kiro). General models are far behind a trained detector on exact boxes, so for shapes prefer the project's own or an off-the-shelf detector through `predict`, and ask Claude or Kiro what is in the picture.

## 4. Compare and choose

```bash
ac label compare shelf
```

Once the sample is answered, take the cheapest run whose `weakest field` has a lower bound that reaches the target (`sample accuracy` pools the fields and hides a bad one; `*` marks a run that lacks answers another run gave: finish it before you choose it, its place in the table is not comparable); overlapping intervals are no proof of a difference. The sample picks and measures the model, so the winner's number is slightly flattering. Tell the user the choice, projected cost (a pilot prints it) and time (`s/100` divided by `--parallel`) before the rest.

Where one large thing fills the picture, also score the box over the middle of it before you trust a number. Do it right after section 5, when the run over all items has turned active: `predict` that box on every item as a run of its own, with confidence 0, and read it in `compare`. Never `activate` it. Predicted first, it would turn active by itself, and with a high confidence be accepted as labels.

## 5. Label everything

```bash
ac label run shelf --runner claude --model haiku --per 5 --max-usd 5
```

Run it in the background. The same command resumes and asks only what is missing; while the first process still works it is refused. After `--max-usd` stopped a run, ask the user before raising it. After changing the guide pass `--run <new-name>`, or the old run resumes and nothing is asked again.

To leave the user as little as possible, use a cascade instead of one model:

```bash
ac label threshold shelf 60%
ac label cascade shelf --models haiku:10,sonnet:5,opus:5 --max-usd 5 --activate
```

When the user asked for Kiro: `--runner kiro --models claude-haiku-5.5:10,auto:5,auto:5`, without `--max-usd`.

- The first model labels everything. Each later one gets the items with a field under the threshold, and its answer replaces the earlier one. What the last one leaves under the threshold goes to the user. Set the threshold first: it is the only limit, and it is part of the result's name.
- The last model also audits a random 10% of the items an earlier model was sure about (`--audit <share>`, 0 turns it off). A field it answers differently is stored at confidence 0 and goes to the user. More than a few percent of disagreements means a cheap model is wrong while sure: raise the threshold or the audit share, and tell the user.
- Every step is a plain run (`claude-haiku-p10`), so the same command, or one with another audit share, threshold or model list, reuses what is finished. `--max-usd` counts everything these step runs ever cost, pilots included.
- Exit 0 means a finished result. Exit 1 after `stopped: ...` or `items got no answer yet`: repeat the same command, which asks only for what is missing; do not activate a step instead. `no model answered N items` beside a stored result is final and leaves those to the user; the output names them, and `ac label discard <task> <id>` takes out a broken picture.
- Thresholds of 0 and 1 are refused. `audited X of Y sure items` says how many of the sure ones were checked; report both numbers.
- After changing the guide pass `--run <new-name>`: the steps then get runs of their own and ask everything again.
- Models state few confidences under 0.6, the strong ones almost none. When nothing is passed on, that is not proof of quality; the audit and the blind sample are.

The project's own model goes in as JSON Lines (`--pixels` when shapes are in pixels):

```bash
ac label predict shelf --run own-v1 --from preds.jsonl
ac label activate shelf own-v1
```

The first run over the whole task turns active by itself while no run is active, after pilots too, and so does a cascade. A run that is already active is never replaced: the output prints the `activate` command, or pass `--activate`.

### When a detector draws and a model judges

A detector told in words finds the thing but often draws a part, a neighbour or the whole room, and Claude judges boxes better than it draws them. So let the detector draw several and Claude choose:

1. Run the detector with a low limit and keep near doubles (overlap up to 0.85), so that the right way to draw the thing is among them. Check on a few pictures that the words find the thing: a detector takes any word, nonsense too, and then finds little or nothing. So never give its empty list a confidence at or above the task's threshold, because that is accepted without review.
2. Draw at most nine numbered boxes on a copy of each picture and `add` the copies to a second task with two fields: `right` (`multi`, options `1` to `9`: for each thing the one box that holds it whole and little else; with several kinds, print the kind beside the number and ask for it too) and `all_boxed` (`boolean`: every thing has a right box). Label it with `sonnet`, `--per 1`.
3. Turn the answers into a predictions file for the first task: the chosen boxes with the judge's confidence, and a confidence of 0 where `all_boxed` is not yes, where it names a number that is not on the picture, and where two chosen boxes overlap by half, so that the user draws there. Keep an answer without any box under the threshold too: in the trial below the judge twice missed a thing that was there. `predict` it as a new run.

In one trial on 23 photos of large machines the detector's surest box was good (overlap 0.7) for 12. The judge settled 11 and left 12 to the user; all 11 were right, but they show 9 machines in one room, which proves no more than 66 %. So have the user answer a blind sample (section 4) before you trust it with the rest.

## 6. Review

```bash
ac label serve --detach --open
node "${CLAUDE_PLUGIN_ROOT}/cli/ac.js" lease add --kind pid --pid <pid from the SERVE line> --match "label serve"
```

`ALREADY url=... pid=...` means a server already runs: use its URL, do not lease it again. Load `Monitor` with `ToolSearch` query `select:Monitor`, then:

```
Monitor({ description: "label answers", timeout_ms: 1800000,
  command: "node \"${CLAUDE_PLUGIN_ROOT}/cli/ac.js\" label watch shelf" })
```

Tell the user the URL and how many items wait, then end the turn. `SENT <task>: answered N, left M` is a finished pass; `DONE <task>: queue empty, ...` means nothing waits. `watch` reports only what happens after it starts, so check `status` before re-arming (30 minutes). Without Monitor, run `ac label watch shelf --until-send` in a background Bash.

## 7. Set the threshold

`status` proposes a threshold per field with the reason; the user decides. The proposal is the best of many tries on one sample, so call it slightly optimistic, above all when the lower bound barely reaches the target.

```bash
ac label status shelf
ac label threshold shelf 0.9 --field stocked
```

- `set 1 to review every item`: no confidence reaches the target, yet the current threshold still passes predictions. A threshold of 1 accepts nothing. Set it, and improve the guide or model in a new run.
- `too small to show the target`: even all answers right could not (16 are needed for 0.8, 35 for 0.9, 73 for 0.95). Before the first review, raise `sample --size` and have the user answer the new ones; later, measure on new pictures in a new task.

## 8. Export

```bash
ac label export shelf --format metadata --out dataset/shelf
```

`metadata` (Hugging Face image folder) holds every field and alone keeps lines; `classes` needs a boolean or choice field; `yolo` and `coco` need a box or polygon field. Only items with every field settled go in; report the `left out` line.

- Frames of one drive or minute in both train and test make the test meaningless: `--group-by <meta key>`, plus `--block-minutes` for a time. A few long blocks can leave val or test empty (the export says so): use shorter blocks or another `--split`.
- With few places, homes, devices or drives, name the one kept for the exam, because a split by hash can leave test empty: `--group-by <meta key> --hold-out <value>` (repeatable, not with `--block-minutes`). Exactly those items are test; the rest share train and val as `--split` says, and blind sample items among them go to val, where a training picks its best epoch: trust the test split then, not `compare`.
- Re-exporting with the same `--split`, `--seed`, grouping and held-out values moves no old item, so the test split stays stable.
- `--only-human` drops what the model was trusted with.
- Blind sample items never go into train (`heldOut` in the output), because the next model is measured on them. With few items that can empty train: add items, or pass `--train-on-sample` and measure the next model in a new task with new pictures.
- `metadata` spells lists, shapes, `_source`, `_confidence` and `_meta` as JSON text; `dataset.json` names them in `jsonColumns`.
- `--replace` deletes the whole earlier dataset directory, trainer files added to it included.
- EXIF-rotated pictures get upright labels; the trainer has to apply the rotation.
- `classes` keeps an empty folder for a class that a split has no picture of, so that class numbers agree; load it with `ImageFolder(..., allow_empty=True)`. `dataset.json` maps each class to its folder.
- `dataset.json` records the task, run, thresholds and sample accuracy.

## 9. Next round

Train (`ac:vision-model` says what first and how to prove it), `predict` with the new model as a new run, `compare` on the same sample, `activate`: the queue then holds only what the new model is unsure about. The comparison is fair only for a model that never trained on the sample; when the export warned that sample items share a group with training items, go by its result on the test split. New pictures: `add` and label them with the active run. To measure on them, use a new task: `init` with the same draft under another id, and `sample` before the first review. The page's "Model differed" list shows where the guide is unclear or the user slipped; its count appears once the sample is answered.

## Known limits

Kiro reports credits, not dollars, and saves a session per call. `--max-usd` misses calls that timed out, and calls already running when it is reached still finish, so the bill can end a little above it. Pictures over 1568 px on the long side may get shapes in scaled pixels; check a few on the page first.

## What to commit

A `.gitignore` that ignores `.ac/` is patched to let `.ac/label/` through, since the user's answers are worth keeping. `predictions/<run>.failed` and `<run>.alone` list the items a cascade step got no answer for and belong with them. The dataset directory is generated and usually stays out. Commit nothing unless the user asks.
