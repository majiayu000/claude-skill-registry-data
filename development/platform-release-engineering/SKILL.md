---
name: platform-release-engineering
description: "Plan safe rollouts and rollbacks. Triggers: 灰度, 回滚, 发布值班 SOP, 环境泳道, canary, rollback, promotion gate, 密钥与部署配置. Release scope, merge or tag → release-coordination."
---

# Platform Release Engineering

Use this skill to design or review how changes reach production safely and how they are rolled back: the matrix of environments and lanes, build and deploy pipelines, traffic shifting (canary, blue-green, mirror), promotion gates based on observability evidence, the distribution of secrets and dynamic configuration, approvals, and rollback.

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

## Which other skills to load

- **Which signals show whether a release is healthy** → `platform-observability`. It defines the SLI; this skill defines the gate that uses it.
- **How a request reaches a service or a subset of its pods** → `platform-service-connectivity`. It owns the mesh, the registry, lane routing and VirtualService weights; this skill uses them.
- **Changes inside a service** (handler-level refactor, DB migration mechanics) must route to `software-architecture`.
- **Language-specific library/module tagging mechanics** → the development skill for that language. This skill decides when a tag may ship and how registry publication is verified. If you tag a module in a multi-module repository that uses local path overrides, such as Go `replace`, you must first do that language's check of what an external consumer sees (for Go, see `go-microservice-dev`), and only then push the tag.
- **The production release itself** → `release-coordination`: confirming the scope, authorizing the merge, tag and pipeline evidence, watching the pipelines, and the reset of test branches after the release. This skill must not own that coordination lifecycle.
- **The release document's substance and evidence discipline** → `release-doc-writer`.
- **An active incident** → `defect-diagnosis`. Come back here to close the gap in the rollback process.
- **Publishing a Python wheel or sdist** to a private PyPI-compatible registry, or verifying that a published package installs from the registry without local source overrides or editable installs → `references/python-package-registry-release.md`.

## How a release moves

| Source | Control plane | Data plane |
| --- | --- | --- |
| Code commit, image build, config update, secret rotation | Build and deploy API, approvals, traffic shifting, rollback | Kubernetes and mesh, pods and VirtualServices, secrets and config center state, logs, metrics and traces |

The control plane is the source of truth for what should run where, in which lane, at what weight. Choose one of these patterns, document the choice, and do not mix them:

| Pattern | How it works | Best for |
| --- | --- | --- |
| **Custom orchestration API** | A platform service exposes deploy, canary and review operations to a CLI and a UI, generates the Kubernetes manifests and applies them | Heavy customization, deep integration with internal RBAC and audit logs, lane-first models |
| **GitOps (Argo CD, Flux)** | The desired state lives in a git repository, and a controller reconciles the cluster with it | Standard Kubernetes, declarative discipline, off-the-shelf tools |
| **Pipeline tool (Spinnaker, Tekton, Jenkins)** | A runner executes build, test, deploy and verify stages with approval gates between them | Long pipelines with many stages, complex multi-cluster orchestration |

A hybrid, such as a control plane that writes to a GitOps repository, can work, but only if it is explicit who owns which side.

## Hard rules

### R1: Release to lanes, not to environments

- "Environment" suggests a small fixed set: `prod`, `staging`, `dev`. Real platforms have many lanes at the same time: one per developer or test run, named canary slices, shadow traffic, stress tests. Treat them all the same way.
- A lane has a name, a parent lane for fallback, a list of allowed services, a traffic weight for a canary, an expiry if it is ephemeral, and an owner.
- A new service must declare which lanes it supports. A service that is deployed only to `prod` cannot be tested in the `staging` lane, so deploy it to both.
- `platform-service-connectivity` defines the technical means (a registry tag, a Kubernetes label or both, plus mesh routing). This skill operates them.

### R2: Builds are reproducible

- The same commit and version always give the same image digest.
- Pin the build environment too: builder image, base image and build arguments. Drift there stays invisible until a rollback fails.
- Never use floating tags such as `latest` or a branch name in production. Use immutable version tags or digests.
- Keep the image registry private and control access to it.
- Record the image digest, source commit, build time and builder version. The control plane identifies a deploy by its digest, not by its tag.
- Before you cut or audit a release tag, load `references/deploy-pipeline.md` (`## Release tag tree and provenance verification`). Verify the **committed** tree with `git show <sha>:<file>`, never move a published tag, and enforce protected or signed remote tags.

### R3: Deploys are declarative

- Every regular deploy and update must go through a declarative path: the control plane API or a GitOps controller. Declarative state can be queried, compared and replayed. A script cannot.
- Shell scripts that run `kubectl apply -f` are acceptable only for the one-time bootstrap of a cluster: the mesh, a discovery backend if the chosen mode needs one, and the observability stack.
- A service that is deployed by a `deploy.sh` is an audit and rollback risk. Mark it for migration.

### R4: Promote on evidence, not on time

Promote a canary or a staged rollout to the next stage only if all of these are true:

1. The SLI burn rate of the canary stayed within budget during the bake window. Query the SLIs from `platform-observability`.
2. No P0 or P1 alert fired for the canary in that time.
3. Smoke probes against the canary's endpoints succeed.
4. The designated reviewer, a person, has approved it manually and on record, where the workflow or the risk class requires that.

If any of them fails, abort, roll back and record why. "Wait 30 minutes, then go to 100%" is a guess: build the SLI query into the gate, and reject the promotion if it fails.

### R5: Rollback is one command and takes less than 5 minutes

- Start it from the same control plane as the deploy. A separate rollback tool shows that the model is broken.
- The target is the last release that is known to be good: its image digest and its config snapshot.
- For a canary, set the VirtualService weight of the canary subset back to 0. For blue-green, switch the traffic to the other color. For a plain rolling update, deploy the previous digest again.
- The target is a stable system in less than 5 minutes. Measure it.
- Rolling back a data migration is a separate and harder problem. Declare how you would roll it back in advance, and prefer forward-compatible migrations. See `references/rollback-playbook.md`.
- Practice a rollback every quarter on a non-critical service. If you cannot practice it, you cannot rely on it.

### R6: Secrets never live in a source repository

- Database passwords, API keys, tokens and certificates must come from a secret store, at deploy time or at run time, never from a committed file.
- Acceptable: the KMS or secrets manager of a major cloud provider, a self-hosted secret manager (HashiCorp Vault, or an internal KMS with an audit log), or Kubernetes `Secret` objects that a controller populates from one of these.
- Not acceptable: secrets in a `values.yaml` in git, in a ConfigMap, in any committed config file, in an image, or hardcoded in a manifest. Postmortems show again and again that secrets leak this way.
- Inject secrets at deploy time or at run time, for example with an init container or a sidecar, never into an image. Give each one an expiry, let the pipeline rotate it before then, and make the rotation observable.
- Scan every PR automatically, for example with `gitleaks` or `trufflehog`. CI rejects commits that seem to contain raw credentials.

### R7: Configuration has three tiers

| Tier | Where it lives | When it changes | Examples |
| --- | --- | --- | --- |
| Static | Committed YAML files, one per environment (`conf/<env>.yml`), built into the image | At build time | Connection pool sizes, feature defaults |
| Dynamic | A config center (dcc, Apollo, etcd, Consul KV), read by a client SDK with a cache and pushed updates | At run time, without a restart | Feature flags, rate limits, A/B variants |
| Secret | A secret store | At run time, masked | Credentials, certificates |

Put each new setting into the right tier from day one. A platform that mixes them, for example with feature flags in static YAML that need a redeploy, slows down every release.

### R8: Approval is part of the release path

- For high-impact changes (production deploys, schema migrations, mesh policies, IAM), the deploy API requires an approval record before it executes.
- The record names the reviewer, the change, the risk class, the rollback plan and the observability evidence that the reviewer checked. It is stored in the same audit log as the deploy.
- Lower-risk changes, such as a canary at 1% or an update of a dev lane, may skip the approval. The risk class is declared with the change, and wrong risk classes are reviewed.
- An approval after the deploy is not an approval. It is a justification.

### R9: Multi-cluster and multi-region are deliberate decisions

- One cluster is fine as long as the traffic fits. For more than one, define how clusters are paired, what triggers a failover, the discovery or mesh federation across clusters, and the trust domain of the mesh.
- Calls between clusters use this discovery or federation path, not direct DNS. Configure mesh trust for each pair of clusters.
- Every quarter, send production traffic to the secondary cluster for a limited time. If you cannot practice it, you cannot rely on it.

### R10: Bootstrap is documented and idempotent

- Setting up a cluster (mesh, optional discovery backend, observability stack, control plane) is a documented sequence. Running a step again on a healthy cluster changes nothing.
- Commit the bootstrap script. A step that is commented out or incomplete is either required, so complete and document it, or it is not, so delete it.
- Bring up a new region or cluster with this script and a layer of configuration for the region. Never set it up by hand.

### R11: Migrations of saved settings keep their scope and intent

- Treat persisted user/workspace settings and remotely managed runtime policy as release state: before you change defaults, permission or approval modes, schemas or caches of managed policies, or migrate settings only for some accounts or groups, you must load `references/secret-and-config-management.md` (`## Persisted settings and remotely managed runtime policy migrations (R11)`). Before the release ships, work through its checklist for scope, eligibility, idempotency, reads after a rollback, retention, backup and audit.

### R12: CLI installers and self-updaters are release surfaces

- Before you design, change or review who owns a CLI installation, the staging of signed release metadata, writing the new files so that nothing lands outside their folder (unpacked or not), crash-safe activation, per-version locks, or the cleanup of an installer, you must load `references/deploy-pipeline.md` (`## CLI package distribution and self-update (R12)`).

### R13: Drain busy workers before you disrupt them

- This applies to every pool of workers that executes jobs: CI and build runners, consumers of queues and streams, workers for long-running jobs. Drain it before a disruptive restart, a replacement, a scale-down, or a configuration change that cannot be reloaded while it runs. Before you operate on a busy pool or reconcile interrupted work, you must load `references/rollback-playbook.md` (`## Worker-pool drain and orphan reconciliation (R13)`).

## Workflow

1. **Topology.** Map the long-lived environments, the named canary lanes, the developer lanes and the ephemeral test lanes (R1). Map clusters and regions, and document which lanes live in which cluster. With several clusters, confirm the discovery or federation path (R9).
2. **From source to image.** Make the build reproducible (R2).
3. **Control plane.** Choose one pattern. It needs operations for services, lanes, deploying a service to a lane, review tasks, canary checks and rollback, each callable from the CLI and, where it applies, the UI. It can also offer hooks for traffic policy, if the platform exposes that through the release tool; `platform-service-connectivity` still owns the policy. For every deploy, the audit log records the actor, the target, the previous and the new state, and a link to the approval.
4. **Rollout strategy.** The default is a canary through VirtualService weights. The alternatives are blue-green (two parallel deployments and a switch) and mirroring (a copy of the traffic goes to a target outside production, and users are not affected). Define the canary check: bake time, SLI queries, smoke tests, and thresholds for promoting and aborting.
5. **Promotion gate** (R4) and **rollback** (R5).
6. **Secrets and configuration** (R6, R7), and the migration of saved settings (R11).
7. **Evidence.** A release is done only when you have:
   - the deploy in the audit log, with a link to the approval
   - an end-to-end trace of the canary, and the result of the SLI burn-rate query
   - a rollback command that was tested in the same environment within the quarter
   - no hits from the secret scanner on the change
   - for a CLI installer or updater: the complete evidence on the owner of the installation, signed metadata, activation, fencing (cleanup cannot delete a version that is still running), the rollback candidate and repair that `references/deploy-pipeline.md` defines in its section on R12
   - for a Python package registry: the metadata of the built artifact, the package and version in the registry, the metadata of the simple index, a download from the intended private registry with a verified hash, the index used for dependencies, and an import and version check in a fresh environment. See `references/python-package-registry-release.md`
   - for a disruptive change to a worker pool: the evidence that new jobs were held back (the admission fence), that running work finished within the drain deadline or a break-glass override was used, of how stuck jobs were triaged, and of how orphaned jobs were retried, that `references/rollback-playbook.md` defines in its section on R13

## Decisions

- **Custom control plane or GitOps?** Custom gives deep integration with internal RBAC and audit. GitOps gives you off-the-shelf tools and a strictly declarative workflow. Choose by team size and how much customization you need, not by fashion.
- **Canary by percentage of traffic or by request header (a lane)?** A header is safer, because you control who sees the change. A percentage is simpler. Use a header for high-risk changes and a percentage for a general rollout.
- **Roll back or roll forward?** Roll back if the issue is severe and the target is known to be good. Roll forward if the issue is minor and the fix is small and tested.
- **One shared cluster or one per team?** Clusters per team are expensive to operate. Share as long as you can. What forces a split is usually noisy neighbors, not capacity.
- **Should the mesh or the SDK run the canary?** The mesh. The SDK does not know which pods are deployed.
- **Where does cross-repo integration live: in the deploy repository or in a dedicated one?** Keep one authoritative list of the versions that work together as a system. Take the versions for cross-stack end-to-end tests from it, and roll it back together with the deploy configuration. Load `references/version-authority-and-deprecation.md` (`## Cross-repo integration layer: deploy repo vs dedicated integration repo`) before you decide: it has the default and six reasons for a separate repository.
- **Where does a version number live?** In layers: the tag of the contract, the manifest of version combinations, each consumer's pinned version, and in `AGENTS.md` only a *pointer* to the authority. Never copy the current pin into a document: it is outdated after the next bump. A manifest or status document needs an automated check for drift, because nobody keeps it up to date from memory. See `references/version-authority-and-deprecation.md` for the owner of each layer, the narrow exception for audits and generated artifacts, the freshness gate and the drift check.
- **When can a producer drop an old contract version** that consumers outside your control still use (apps from an app store, distributed SDKs, services that customers deploy)? Base it on a **real signal of adoption or telemetry, not on a calendar date**. A `stale-after` date is a reminder to look again, not permission to drop the version. But if there is no signal, do not keep the version forever without an owner: make an explicit end-of-life decision that somebody owns. See `references/version-authority-and-deprecation.md` for the signals, the fields of that decision, and the split with `testing-strategy`, which owns the tests of the compatibility window.

## Common pitfalls

- When authoring a new CI bootstrap, runner config or deploy script, changing one, or auditing a platform for rough edges, you must load `references/deploy-pipeline.md` (`## Observed pipeline, bootstrap, and runner pitfalls`). Rough edges are, for example, secrets in git or ConfigMaps, bootstrap steps that are commented out, hardcoded build IPs or hostnames, ad-hoc `kubectl apply` scripts, approvals after the deploy, promotion by time only, several control-plane patterns at once, missing DR drills, unbounded downloads in the CI bootstrap, and jobs that stay pending forever on self-hosted runners.

## Verify before you call it done

1. **The setup:** the deploy path is declarative, shell scripts are clearly for the bootstrap only, and the secret scanner runs in CI.
2. **A live canary:** trigger one, check that the gate runs its SLI queries, and simulate an SLI breach to check that it aborts.
3. **A live rollback:** run it on a non-critical service, and check that the system is stable within 5 minutes.
4. **The audit log:** every deploy in the last 30 days has an approval record that was made before the deploy.
5. **The skill itself, if you changed it:** a search finds no internal hostnames, repository names or business terms.

If a check fails, the work is interim, not done.

## When you add a rule to this skill

It has to fit any product. It must not contain names of repositories, control-plane services and clusters, internal hostnames and IPs, registry URLs, artifact paths of a cloud provider, region codes that identify the platform, business terms, tenant types and names of verticals, and credentials, even fake ones. Search the skill for them before you finish. The usual industry terms, such as canary, blue-green, GitOps, control plane, lane, dcc, config center and secret manager, are fine.

## References

- `references/env-and-lane-matrix.md`: lanes, long-lived environments, ephemeral lanes, canary slices, shadow traffic, clusters and regions.
- `references/deploy-pipeline.md`: from build to image, manifest and rollout; the three control-plane patterns; CLI, UI and API; release tags; CLI distribution (R12); observed pitfalls.
- `references/canary-and-rollout-strategy.md`: the canary check, bake window, abort thresholds, blue-green and mirroring.
- `references/promotion-gate-and-review.md`: the gate, wiring the SLIs, approvals, the audit log, and the DORA metrics for releases.
- `references/rollback-playbook.md`: rollback by strategy, data migrations, forward-compatible patterns, drills, draining workers (R13).
- `references/secret-and-config-management.md`: the three tiers, rotation, injection, scanning, migration of saved settings (R11).
- `references/multi-region-and-cluster.md`: cluster pairs, failover, discovery and federation, DR drills.
- `references/lane-orchestration-control-plane.md`: a mature custom control plane in detail: lanes as database entities with strict names, resources for each lane, its API, interactive deploys over WebSocket, comparing error logs as an alternative to a canary based on metrics, and mesh changes that are applied, rolled back and drained in order.
- `references/config-center-via-etcd.md`: etcd v3 as a config center: key layout `/<psm>/<namespace>/<key>`, endpoint discovery, watching for changes, an SDK with an LRU cache and metrics, cache TTLs by type of payload, and operation through the control plane.
- `references/custom-control-plane-boundary.md`: when a custom control plane is right, what it must own and must not own, its API, CLI and web surfaces, its hard rules, and how to migrate from `kubectl` scripts, GitOps or Spinnaker.
- `references/deploy-cli-concrete-recipe.md`: a concrete deploy CLI: its commands, pipeline metadata, image names, calls to the control plane, streamed status, waiting for a review, and how it deploys itself.
- `references/version-authority-and-deprecation.md`: who owns which version number across repositories, and when to drop an old version that consumers still use.
- `references/python-package-registry-release.md`: uploading wheels and sdists to a private registry, recovering from duplicates, checking the simple index, and verifying an install from the registry only.
