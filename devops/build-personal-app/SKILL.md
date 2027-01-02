---
name: build-personal-app
description: Build, package and deploy personal web apps for the homelab Kubernetes cluster, covering the application repository, container image, CI and Kubelab manifests. Exclude deploying third-party charts, Home Assistant integrations and general repository maintenance.
---

# Build Personal Apps

Read `AGENTS.md` in the application repository and `~/Projects/kubelab` first.
Follow `today`, `talk` and `studio` in `~/Projects` for conventions, starting
from whichever is closest in stack and size.

## Philosophy & Stack

- Build for one user, not hypothetical others. Call in-cluster services
  (`bifrost`, `karakeep`, `miniflux`, `pocket-id`, `redlib`) directly at
  `http://<service>.<namespace>.svc.cluster.local:<port>`, without provider
  abstractions, plugin systems or settings nobody will change.
- Keep dependencies minimal and use canonical AGPL-3.0.
- Add no custom auth when Pocket ID or Cloudflare Access fronts the app; limit
  internal access with the network policy.

## Application Repository

- Use Mise tasks, `hk.pkl` and an `AGENTS.md` covering scope, layout, invariants
  and verification.
- Extend `github>maxexcloo/dotfiles//renovate/default.json5` in `renovate.json5`.
- Serve `/health` (or `/api/ping`) without auth, and run as non-root with a
  read-only root filesystem, writing only to mounted paths.
- In CI, run `mise run check` by calling
  `maxexcloo/dotfiles/.github/workflows/reusable-check.yaml@main`. When the job
  needs extra setup or caching, use
  `maxexcloo/dotfiles/.github/actions/mise@main` directly. List only extra
  `tools`; both include `arbitre`, `node` and `oxfmt`.
- Build with `docker build --load`, then smoke-test the health endpoint and main
  page under `docker run --cap-drop=ALL --read-only`.
- On `main` only, publish with
  `maxexcloo/dotfiles/.github/actions/publish-image@main`, then deploy with
  `maxexcloo/dotfiles/.github/actions/deploy-kubelab@main` and the
  `KUBELAB_TOKEN` repository secret. Read each action's inputs first.

## Kubelab Deployment

Create `apps/base/<app>/` and add it to `apps/overlays/syd/kustomization.yaml`:

- `kustomization.yaml`: `apps/components/application` (`workload` for unusual
  shapes) and `default-deny`.
- `namespace.yaml`: gateway access and restricted pod security labels.
- `helm-release.yaml`: a private route, an optional `public-tunnel` route,
  Homepage annotations and `monitoring.excloo.dev/enabled`. Override the probe
  path when it is not `/health`.
- `network-policy.yaml`: ingress from Traefik and named consumers only. Check
  that the policies of services the app calls admit it.
- `private-dns.yaml`: the private record for the public hostname.
- `external-secrets.yaml`: 1Password references; the item reconciler creates
  missing items and fields. Leave externally issued values for the user to fill.
- `storage.yaml`: a local volume, one replica and `Recreate` for SQLite. For
  Postgres, use CloudNativePG with the `database-colocation` component.
- `pocket-id.yaml` or `cloudflare-access.yaml` where sign-in is needed.

When the app deploys itself, disable its image in `kubelab/renovate.json5`.

## Verification & Delivery

1. Run `mise run check` in both repositories and inspect the app at desktop and
   phone widths.
2. Protect the application's `main`: pull requests with 0 approvals, required
   checks, `enforce_admins: true` and no force-pushes.
3. Have `KUBELAB_TOKEN` set without exposing its value.
4. Merge the application PR first so its image exists; its first deploy fails
   until Kubelab lists the image. Pin that tag in the Kubelab PR, merge it once
   its live routes are approved and rerun the failed job.
5. Run `mise run deploy syd <app>` in `kubelab`, then check the live URL, sign-in
   and one real workflow.
