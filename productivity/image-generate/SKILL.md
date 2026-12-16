---
name: image-generate
disable-model-invocation: true
description: "Make the images a brief asks for with the owner's generation command on a rented GPU, keep them in the run folder, and record their sizes and hashes for the judges and the result."
---
# Generate the images

The kit's way in. A run makes images from its brief, has them judged with `image-judge`, and names them in `RESULT.md`. The owner's config decides how: this skill names no character, model, threshold, service or account, and the brief never carries them.

## Workflow

1. **Read the owner's config.** The run is given the path of the kit's config. It lives outside the repository and holds the owner's choices: the rental commands, the GPU, the `generate` command and the judging. Read it, never copy it into the run folder, the brief or a commit, and never edit it. A key the run needs that the config lacks ends the run as blocked, naming the key.
2. **Write the brief.** Put what the task asks for in `<run folder>/brief.md`, in the task's words. The judges score against this file.
3. **Generate on a rented GPU.** Run the config's `generate` command under the `image-rent-gpu` skill, in the run folder, and follow that skill for every exit code. The command reads the brief and writes its images into the run folder. Run nothing on the GPU any other way, and never start a second rental while one is open.
4. **Record the files.** Once the images are final, `node ../image-judge/scripts/check.mjs files <run folder> <image...>` writes `files.json` with each image's path, size and sha256. Name every image the run keeps; leave out drafts.
5. **Hand over.** Go on with `image-judge`. When the check passes, `RESULT.md` names the images of `files.json` under `artifacts` and reports the vote as judged.

## Rules

- Every file the run keeps stays inside the run folder. A file outside it cannot be recorded or checked.
- Do not change, rename or add an image after step 4. To change one, generate again and record the files again before any vote.
- A generation that fails or makes no image ends the run as failed and names the step. Never stand in an image from somewhere else.
- The owner's choices stay in the owner's config. Write none of them into the brief, `RESULT.md`, a skill or a script.
