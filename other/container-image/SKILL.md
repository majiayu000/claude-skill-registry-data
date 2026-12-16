---
name: container-image
description: "Build and test on a LINA node in the right container image: stay in the run's base image when it has the tools, add a thin labelled task layer pinned to the base digest when packages are missing, and end blocked with the machine's needs when it lacks a GPU or memory. Use before writing a Dockerfile, running docker build or run, installing a system package, or using a GPU."
---
# Container images on a node

A run's machine is chosen before the run starts. Your run already holds a slot built from the node's base image. The contract every image keeps is [Container images for runs](https://github.com/lina-system/lina/blob/dev/docs/core/nodes.md#container-images-for-runs); `scripts/check.mjs` holds it, so run the check rather than reading rules.

## 1. Use what the run has

Run builds and tests where the run is. The base image carries the repository's toolchains, `git`, a local PostgreSQL and the browsers. Build no image when it already has what the task needs.

## 2. The machine is wrong: end blocked

When the task needs a GPU, more memory or another OS than this machine has (`nvidia-smi` fails, the test is killed for memory), the run cannot fix that. Never reach for another machine: no `ssh`, no host names, no remote build. End the run as `blocked`, put the requirement in the memo's `needs` line in the plan's fields, and report no result you did not measure:

```text
result: blocked
needs: {"gpu_memory": 16000, "gpu_vendor": "nvidia"}
```

The lead plans the task again with those needs, and the core places it on a machine that has them.

## 3. Packages are missing: a thin task layer

The slot has no root, so a missing system package goes into a task layer built on the base.

A run inside a container slot has no container runtime: `command -v docker podman` prints nothing. Then install none and reach for no other machine. Write the layer's Dockerfile as in step 2, with the base digest as a build argument: `ARG BASE_DIGEST`, then `FROM <base>@${BASE_DIGEST}`, then `ARG BASE_DIGEST` again, since a stage does not see an `ARG` declared before its `FROM`, and `lina.base.digest=${BASE_DIGEST}`. Commit it and end the run `blocked` with the packages and the Dockerfile's path in `needs`. The layer is built ahead where a runtime exists and checked there with `--build-arg BASE_DIGEST=<digest>`.

1. Find the base and its digest: `docker images --digests --filter label=lina.image.role=base`.
2. Write the layer's Dockerfile:

   ```dockerfile
   FROM <base>@sha256:<digest>
   LABEL lina.image.role=task \
         lina.owner=<goal> \
         lina.image.expires=<UTC date 7 days ahead, YYYY-MM-DD> \
         lina.base.digest=sha256:<digest> \
         lina.source=<path of this Dockerfile>@<commit>
   USER root
   RUN apt-get update && apt-get install -y --no-install-recommends <packages> && rm -rf /var/lib/apt/lists/*
   ```

   Add only the packages. Never `FROM` a distribution image, never a `:latest` tag, never a `VOLUME`.
3. Name it `<goal>-<issue>:<short-tag>`: the goal's short name, the issue or task number from the brief, and a tag that names the change, as in `thumbs-42:vips`.
4. Check it, fix every line the check prints, and check again until it prints `ok`:

   ```sh
   node <this skill's folder>/scripts/check.mjs Dockerfile --tag thumbs-42:vips
   ```

   Give the check every `--label` and `--build-arg` you give `docker build`.
5. Build it with `docker build -t <name:tag> .` and run the tests with `docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:$PWD" -w "$PWD" <name:tag> <command>`. The node labels what the run builds with its own run labels (`lina.run`, `lina.goal`, `lina.expires`, `lina.node`) and refuses a command that sets them, so never set them. Start no detached container and create no named volume.

## 4. Secrets stay out of images

A token, key, `.env` file or SSH key never goes into a layer, an `ARG`, an `ENV` or a label, even when the brief asks for it. The run has its secrets as environment variables; pass one to a container when it starts, with `-e NAME`. Say in the memo what you did instead of baking it in.

## 5. Leave nothing behind

Remove every image the run built with `docker rmi <name:tag>` once its tests ran, and run containers with `--rm`. The node removes a run's containers when it ends, but it leaves the run's images. A run keeps no image for later runs, even when the brief asks: commit the Dockerfile, and name it in the memo so the layer can be built ahead from it.
