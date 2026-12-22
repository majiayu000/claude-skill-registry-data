---
name: docker-checks
description: Checks Dockerfiles, Compose files and image changes. Use before committing changes to a Dockerfile, a compose file or an image build script.
---

# Docker checks

1. Read AGENTS.md, the build scripts and the image workflows first: they define the build context, platforms and smoke tests. Check what a build script does before running it (it may commit, tag or push).
2. Static checks: `docker build --check <context>` (add `-f` for a Dockerfile outside it), `docker compose config -q` for Compose files, `hadolint` if installed.
3. Keep base images and downloads pinned (digest or checksum) and change the version and its checksum together, for every platform.
4. No secrets in `ARG`, `ENV`, copied files or layers; use build secrets. Keep the build context small with `.dockerignore`.
5. For a behaviour change, build the image and repeat the CI smoke test with a local tag and a port bound to 127.0.0.1. A large build or pull needs the owner's authorization.
6. Remove only containers and images you created. Never push, log in to a registry or prune without authorization.
7. Report what ran and what failed or was skipped, including platforms not built.
