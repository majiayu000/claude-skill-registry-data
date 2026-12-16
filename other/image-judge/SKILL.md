---
name: image-judge
disable-model-invocation: true
description: "Have several judges score each generated image against the brief, record every vote, tally them, and prove the image files and the rental release with a check the core reruns."
---
# Judge the images

A vote is judged, never proven. The files and the rental release are proven by `scripts/check.mjs`, which the core can rerun.

## Workflow

1. **Record the files.** `node scripts/check.mjs files <run folder> <image...>` writes `files.json` with each image's path, size and sha256. Run it once the images are final.
2. **Collect the votes.** Each judge named under `judging` in the kit's config scores each image in `files.json` against the brief. Record every answer as it arrives: `node scripts/vote.mjs record --votes <run folder>/votes.jsonl --brief <brief file> --judge <name> --image <path> --score <n> [--reason <text>]`. A judge that gives no usable answer is recorded with `--no-answer`, never as a score.
3. **Tally.** `node scripts/vote.mjs tally --votes <run folder>/votes.jsonl --config <kit config> --files <run folder>/files.json --out <run folder>/vote.json`. An image passes when it has at least the quorum of scores and their mean reaches the threshold.
4. **Check.** `node scripts/check.mjs` in the run folder, the check the core reruns, exits 0 only when every file matches its size and hash inside the run folder, every rental in `rental.json` is released, and `vote.json` matches a recount of `votes.jsonl`. Its `judged` field lists the images that passed and failed the vote. Report that verdict as judged.

## Rules

- The judges, the quorum and the threshold are the owner's config. Never write them into the brief, a skill or a script.
- Do not change a file after step 1 or a vote after step 3. The check fails on either.
