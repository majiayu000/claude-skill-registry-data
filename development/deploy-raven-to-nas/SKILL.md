---
name: deploy-raven-to-nas
description: >-
  Use when deploying Raven to the NASes it runs on, Vhagar and Meleys, both every time unless one is named alone: "deploy raven", "deploy to the NAS", "deploy to vhagar", "deploy to meleys", "put this build on the NAS", "is vhagar on the latest", "is meleys on the latest", "roll vhagar back", "make raven public", "turn on remote access", "take raven off the internet", or after a merge to main that changed Raven. Covers the GHCR path that update.sh follows, the hand-built image when GHCR is not an option, Remote Access (the port forward and DSM reverse proxy that make Raven public), how to run the root steps without a root shell, and how to check what is running.
---

# Deploy Raven to the NASes

Raven runs on two NASes, and a deploy covers both unless the user names only one. A deploy is done when both are verified; if one fails, still finish the other and report each.

|                                          | Vhagar                                           | Meleys                                                                                     |
| ---------------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Role                                     | the main server, public through Remote Access    | a second server, for testing one account across several                                    |
| Address                                  | `192.168.50.6:8484`                              | `192.168.50.2:8484`                                                                        |
| Transcoding (`encoder` in `/api/health`) | Intel GPU, `vaapi`                               | no `/dev/dri`, `software`                                                                  |
| `docker-compose.yml`                     | a copy of `apps/raven/docker-compose.vhagar.yml` | its own, not in the repo, with no GPU and its own mounts: never overwrite it with Vhagar's |

Both keep it in `/volume1/docker/raven`: `docker-compose.yml`, `update.sh` (a copy of `apps/raven/vhagar-update.sh`), `proxy.conf` (a copy of `apps/raven/vhagar-proxy.conf`), `live.conf` (which slot is live, written by `update.sh`), `.env`, `secrets/`, `data/` with the index, and `backups/`. A key or password belongs in `secrets/`, one file each (`apps/raven/docs/vhagar.md`, "Secrets"), but most still sit in each NAS's `.env`, so look in both; a file in `secrets/` wins.

Every merge to `main` publishes `ghcr.io/codebend3r/raven:latest`, `:<version>` (the merge's build, `X.Y.Z.N`, which Raven's side menu shows) and `:<full commit sha>`. On each NAS, DSM's Task Scheduler runs `update.sh` as root every five minutes; it pulls `latest`, and when that is not the image the live slot runs, copies the index to `backups/<stamp>/` with sqlite3's online backup, starts the new image in the idle slot (`raven-blue` or `raven-green`), points the `raven-proxy` nginx at it once it answers `/api/health`, and drains the old slot, so nothing playing is cut (`apps/raven/docs/vhagar.md`, "Releases without downtime"). So after a merge, both follow on their own within about ten minutes, and a deploy often finds them already there: say so, with the commit each runs.

## Facts that cost a round trip each

- `ssh vhagar` and `ssh meleys` land as `crivas`, who cannot talk to the docker socket, and `sudo -n` fails. The `synology-nas-ssh` skill's script runs root steps with the password from the Keychain: `$nas sudo <nas> '<command>'` and `$nas docker <nas> '<args>'`, with `nas=~/.claude/skills/synology-nas-ssh/scripts/nas` set in the same shell call, since variables do not outlive one. Plain `ssh <nas> sudo ...` hangs on the prompt.
- `$nas docker` takes one docker subcommand per call, not a chain with `;`. Inside `$nas sudo`, call `/usr/local/bin/docker`: root's `PATH` has no `docker`.
- Docker Compose is 2.20.1 on both. It cannot read `env_file: [{ path, required: false }]`, so both compose files use plain `env_file: [.env]`, and `update.sh` touches an empty `.env` when none exists. Keep the real `.env` on each; never overwrite it.
- Files under `/volume1/docker/raven` are owned by `crivas`, so staging a file is `ssh <nas> 'cat > /volume1/docker/raven/<name>' < <local file>`. `scp` does not work on these boxes.
- The DSM task is `Raven update` on both, and the check below prints its id and schedule, which must say `Repeat every [5] min (s) until [23]:[55]`. It once said `until [0]:[30]` on Vhagar, so it updated only just after midnight and every merge looked undeployed. The fix, if it comes back, is `repeat min=5` and `last work hour=23` in `/usr/syno/etc/synoschedule.d/root/<id>.task`, then `/usr/syno/bin/synoschedtask --sync`, or the same in DSM's Task Scheduler.

## Check what is running

```bash
nas=~/.claude/skills/synology-nas-ssh/scripts/nas
git fetch -q origin main && git rev-parse origin/main
for host in vhagar meleys; do
  echo "== $host"
  ssh "$host" 'curl -s -m 10 http://localhost:8484/api/health; echo; tail -n 20 /volume1/docker/raven/update.log'
  slot=$(ssh "$host" 'grep -oE "blue|green" /volume1/docker/raven/live.conf')
  $nas docker "$host" "inspect --format '{{.Name}} {{.State.Status}} {{.Config.Image}} {{index .Config.Labels \"org.opencontainers.image.revision\"}}' raven-$slot"
  $nas sudo "$host" '/usr/syno/bin/synoschedtask --get | grep -B1 -A14 "Name: \[Raven update\]"'
done
```

The `inspect` line is the live slot, its image and the commit that image was built from, which equals `origin/main` when the NAS is current.

An `update.log` full of `✗ update failed on line <n>`, where line n is the `compose pull` (`grep -n 'compose pull' apps/raven/vhagar-update.sh`), means the pull is failing: either the compose points at an image that is not on GHCR (a hand-loaded tag), or the GHCR package is private. Check the manifest without credentials:

```bash
token=$(curl -s 'https://ghcr.io/token?scope=repository:codebend3r/raven:pull&service=ghcr.io' | python3 -c 'import sys,json;print(json.load(sys.stdin)["token"])')
curl -s -o /dev/null -w '%{http_code}\n' -H "Authorization: Bearer $token" \
  -H 'Accept: application/vnd.oci.image.index.v1+json, application/vnd.docker.distribution.manifest.list.v2+json' \
  https://ghcr.io/v2/codebend3r/raven/manifests/latest
```

`200` means the normal path works.

## Deploy the current main (the normal path)

1. Confirm the main smoke test published: `gh run list --workflow main-smoke-test.yml --limit 3` shows success for the merge, and the manifest check above answers `200`.
2. Put the repo's script and proxy config in place on both, and the compose on Vhagar only:

   ```bash
   ssh vhagar 'cat > /volume1/docker/raven/docker-compose.yml' < apps/raven/docker-compose.vhagar.yml
   for host in vhagar meleys; do
     ssh "$host" 'cd /volume1/docker/raven && cat > update.sh.new && chmod 755 update.sh.new && mv update.sh.new update.sh' < apps/raven/vhagar-update.sh
     ssh "$host" 'cat > /volume1/docker/raven/proxy.conf' < apps/raven/vhagar-proxy.conf
   done
   ```

   `update.sh` is moved into place because a run may be draining a slot, and bash reads a script as it runs it. `proxy.conf` is written in place because the proxy binds that very file. The compose and `proxy.conf` take effect at the next release.

   When `apps/raven/docker-compose.vhagar.yml` changed since the last deploy, carry what is not about the GPU or the mounts (a variable, an address, a volume the script needs) into Meleys's own compose by hand, keeping a copy of the old one beside it. Its network addresses must stay the ones `update.sh` and `proxy.conf` name.

3. Run the update now on each rather than waiting for the task, each as its own background command, so one's drain does not hold up the other:
   ```bash
   $nas sudo <nas> 'bash /volume1/docker/raven/update.sh'
   ```
   It prints nothing; follow `update.log`. A line `✓ raven-<slot> is live on <id>; the index from before is in backups/<stamp>` is success; the run then waits for the old slot to drain (up to 12 hours), so stop waiting once the `✓` line is there. A run that finds nothing new, or another run still draining, exits without logging.
4. Verify both with "Check what is running": each `/api/health` answers `"status":"ok"` with `"tmdb":"ok"`, and each live slot's revision is `origin/main`'s commit. Report the two side by side.

## Set the image a NAS runs

A branch build, a rollback and the way back to `main` all change the one `image:` in the compose's `x-raven` block, whatever it names now:

```bash
ssh <nas> 'sed -i "s#image: .*raven:.*#image: <image>#" /volume1/docker/raven/docker-compose.yml && grep image: /volume1/docker/raven/docker-compose.yml'
```

`ghcr.io/codebend3r/raven:latest` follows `main`. For any image on GHCR, run `update.sh` afterwards, as in step 3 of the normal path. Any image but `latest` stays until this is set back.

## Deploy a branch build (when GHCR is not an option)

The NASes' docker has no buildx, so the image is built once on the Mac (Docker Desktop running) and loaded on both:

```bash
docker buildx build --builder desktop-linux --platform linux/amd64 -f apps/raven/Dockerfile -t raven:<branch> --load .
docker save raven:<branch> | gzip -1 > <scratchpad>/raven-image.tar.gz
for host in vhagar meleys; do
  ssh "$host" 'cat > /volume1/docker/raven/raven-image.tar.gz' < <scratchpad>/raven-image.tar.gz
  $nas docker "$host" 'load -i /volume1/docker/raven/raven-image.tar.gz'
done
```

Set the image to `raven:<branch>` on each, then copy the index aside and recreate the live slot on it. This cuts what the slot is playing for the restart; `update.sh` cannot release a local tag, since its `compose pull` fails on it:

```bash
for host in vhagar meleys; do
  $nas sudo "$host" 'cd /volume1/docker/raven && b=backups/$(date +%Y%m%d-%H%M%S) && mkdir -p $b && sqlite3 data/raven.db ".backup $b/raven.db" && /usr/local/bin/docker compose up -d --no-deps --force-recreate raven-$(grep -oE "blue|green" live.conf)'
done
```

To go back, set the image to `latest` and run `update.sh` on both. Delete `raven-image.tar.gz` and `docker image rm raven:<branch>` on both afterwards; neither is cleaned up by the task.

## Public through Remote Access

This section is about Vhagar alone. Raven is public the way Plex is: the router forwards one public port to DSM's reverse proxy, which terminates TLS for a DDNS hostname and proxies to `localhost:8484`. Admin's Remote Access section holds the hostname and the ports and says whether Raven is "Fully accessible outside your network" (`apps/raven/docs/remote-access.md`; the design is `docs/superpowers/specs/2026-11-04-raven-remote-access-design.md`). Netlify's copy of the web app proxies `/api` to the public origin, core's `DEFAULT_SERVER_ORIGIN`, which `apps/raven/web/netlify.toml`'s `/api` rule names too (a test checks they match), signed with the site's `RAVEN_PROXY_SECRET`, which Vhagar holds as well; the same secret signs Raven's reachability check, which stays `unchecked` without it.

Going public is the user's call, every time: it puts every unlocked library on the internet. The router, DDNS, certificate and reverse proxy steps are the user's to do in DSM and the router; never do them from here. Before it, Raven needs `ADMIN_PASSWORD` (check with `ssh vhagar 'cd /volume1/docker/raven && { test -s secrets/ADMIN_PASSWORD || grep -q "^ADMIN_PASSWORD=." .env; } && echo set'`) unless accounts are `ready`, or the admin lock holds for the owner too. Check from the Mac once it is set up:

```bash
curl -s https://<name>.synology.me:<port>/api/health
```

To take Raven off the internet: untick Enable in Admin, Remote Access, and remove the router's port forward.

## Roll back

Roll back both, unless only one is asked for. On each, set the image to `ghcr.io/codebend3r/raven:<version>` (`0.5.3.4`, as the side menu and the GitHub Releases name it) or `:<full commit sha>` of the build to go back to, and run `update.sh`. Set it back to `latest` once `main` holds the fix. The index from before each update sits in `backups/<stamp>/`; with both slots stopped, copy its files back into `data/`.

## Do not

- Do not edit `update.sh` on a NAS to get a root shell or to skip the pull; change `apps/raven/vhagar-update.sh` in the repo and copy it to both.
- Do not force the image through `docker compose pull` by hand with credentials; the package is public and must stay pullable without them, since the task runs as root with none.
- Do not leave either compose pointing at a local tag once the branch has merged: the task will log a failed pull every five minutes.
