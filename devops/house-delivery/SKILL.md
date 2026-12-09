---
name: house-delivery
description: "House CI/CD and delivery rules for any forge or cloud. Use for build specs, workflows, Helm/Kubernetes releases, Terraform/OpenTofu/Bicep, deploy credentials, runners, and ZAP/Trivy/TruffleHog/Strix scans. Not for shell script syntax or service telemetry."
metadata:
  author: "Komputa"
  version: "0.1"
---

# House delivery

These rules hold on any forge or cloud, including OneDev, Azure DevOps, GitHub
and Kubernetes. A rule that names one tool says so. Flags and product facts were
verified on 2026-11-29.

`house-architecture` holds versioning and dependency rules. `house-shell` holds
the form of a script in a pipeline step. `house-otel` holds health checks and
alerts.

Where any other installed skill says otherwise, this skill wins. A repo's
`AGENTS.md` or `CLAUDE.md` or an ADR wins over this skill for that repo. A
client's written standard goes in that repo's `AGENTS.md` or `CLAUDE.md` or an
ADR.

## What a pipeline pulls in

- **Pin what the pipeline fetches at run time to a ref that cannot move.** Use a
  full commit SHA for a third-party action or template. A protected release tag
  is enough only for a template you own. A tag elsewhere can be force-pushed.
  - GitHub: a workflow lockfile covers actions. Reference a reusable workflow by
    full commit SHA, because the lockfile does not cover it.
  - Azure Pipelines: always set `ref` on a repository resource. With no `ref`,
    the pipeline takes `refs/heads/main`.
  - OneDev: set a tag or commit as the import's revision.
- **A job moves pins through reviewed PRs.** A pin is a lock entry, not a
  forgotten constant. An automated dependency job proposes updated SHAs and
  digests in a PR after the seven-day cooldown (`house-architecture`). A pin
  with no job or review cadence goes stale.
- **Pin scanners the same way, with verification matched to privilege.** A
  security tool runs with CI credentials and is a supply chain risk like any
  other step. Pin every scanner image by `@sha256:` digest and every downloaded
  binary by SHA-256 plus signature/attestation where published. Update scanner
  pins through PRs after the seven-day cooldown and verification (for example,
  automated Sigstore/cosign checksum verification for Trivy, and human changelog
  review before merging bumps to high-privilege scanners that hold LLM keys or
  Docker socket access).

## Build and promote

- **Build once. Promote the same artefact by digest.** Build in the first stage,
  then deploy that digest to each environment. Do not rebuild per environment.
  A tag can move. A digest cannot. Config comes from the environment.
- **A build runs in a fresh environment, and nothing survives to the next job.**
  Use the platform's per-job option: a container executor on OneDev, "Fresh agent
  every time" on Managed DevOps Pools, a just-in-time runner on GitHub. A release
  build and any job that holds a secret have no exception.
- **A mounted Docker socket is not isolation.** A job that can reach the host's
  daemon can reach the host. Do not give it to a job that holds a secret, or one
  that builds code from outside.
- **A cache must not change the output.** Key each cache on the lock file. Do not
  share a cache between trusted jobs and jobs that build outside code.
- **An artefact that leaves us carries an SBOM and signed provenance.** This means
  a package, image or installer that another party runs. The build platform signs
  the provenance, not a build step. Where the forge cannot, sign in a separate job
  that runs no project code, and do not claim SLSA Build L3. Verify it at deploy
  where the platform can. An internal service needs this only when its client's
  contract asks for it.
- **Smoke-check the deployed container on the changed path before handing back to
  the operator.** Unit tests with mocked upstreams do not catch container
  packaging gaps (missing runtime libraries, Linux `file://` URI behaviour) or
  proxy/stream regressions. Run a read-only live smoke check against the newly
  deployed image exercising every newly added or changed endpoint, sidecar, or
  media stream segment before asking a human to test, and batch related fixes
  into one rollout instead of restarting a live service mid-click.

## Multi-platform client packaging

- **Derive every client package version from the repo's single SemVer source**
  (`house-architecture`). Inject it into Android manifests
  (`ApplicationDisplayVersion` / monotonic `ApplicationVersion`), macOS bundle
  manifests, Linux desktop entries, and native installer definitions from build
  scripts — never hardcode a second `0.1.0` or `1.0.0` string in a packager
  config.
- **Redirect `NuGetLockFilePath` per RID during locked cross-RID single-file
  publishes** (for example into a temporary work directory) when
  `RestorePackagesWithLockFile=true` is enabled globally; otherwise cross-RID
  publishes fail locked-mode validation.
- **Preserve POSIX executable bits inside macOS `.app` ZIP archives** (for
  example via ZipInfo external file attributes) so downloaded bundles launch
  cleanly after extraction.
- **Isolate commercial packager configs and licence keys from public OSS repos**:
  keep portable archive scripts (`scripts/package-desktop.sh`) in the product
  repo, and wrap commercial native installer tooling (such as AvaloniaUI Parcel)
  in a separate private packager repo or isolated CI job.
- **Tier clean-snapshot Windows VM verification to match its cost**: a clean
  `dotnet publish -r win-x64` on Linux or macOS does not prove native DLL
  resolution, installer scripts, or Windows rendering, but gating every routine
  daytime publish on a shared Windows VM slows delivery. Run clean-VM smoke
  verification (silent install/extract, `--smoke-exit-ms`, interactive
  framebuffer screenshot, clean uninstall) as a **pre-release gate only when
  Windows-specific surface changes** (installer/packager definitions, bundled
  native DLLs, Windows OS hooks, rendering/DPI configuration, or .NET/Avalonia
  upgrades), and cover routine releases with a **scheduled off-peak overnight
  or weekly regression batch** that opens a tracked issue on failure
  (`house-dotnet`).
- **Refresh all client platform artefacts atomically**: rebuild and publish
  mobile APKs, desktop portable archives, native installers, and the server's
  SHA-256 downloads manifest together whenever shared client code or contracts
  change, so desktop and mobile builds never drift out of sync.

## Credentials

- **A deploy credential is short-lived, and only the deploy job can get it.** Use
  workload identity federation where the forge and cloud support it: OIDC on
  GitHub, a workload identity federation service connection on Azure DevOps.
  Restrict trust to the branch and environment, with no wildcard.
- **Where federation is not available, scope the secret.** Limit it to the deploy
  job on the protected branch. On OneDev, set job authorization on the production
  executor. Build code from outside with no deploy secret.

## Release to Kubernetes

- **A failed release ends at the last good state, and the pipeline goes red.**
  - Helm 4: `helm upgrade --rollback-on-failure --cleanup-on-fail --timeout <t>`.
    `--rollback-on-failure` sets `--wait=watcher`. Without it or `--wait`, Helm
    waits for hooks only. Size `--timeout` to the slowest rollout; the default
    is 5m.
  - `--atomic` is the deprecated Helm 3 name for that flag. Do not write it in a
    new pipeline. Helm 3 reached EOL in November 2026 — use Helm 4 for new
    charts and migrate existing ones.
  - On a first install, `--rollback-on-failure` uninstalls the release.
  - Flux: use `.spec.upgrade.remediation`. Argo CD only inflates the chart with
    `helm template`, so Helm's flags do nothing there: use its own sync and health
    checks.
- **A rollback restores manifests, not data.** Every migration in a release must
  work with the previous version of the code (`house-architecture`: add, migrate,
  delete).
- **Capture the failure before the rollback removes it.** Keep the release's
  events and pod logs as job output.

## Infrastructure as code

- **Lint and scan each change on the PR**: the tool's format and validate, its
  linter, then a misconfiguration scanner. tfsec is now part of Trivy.
- **Show the plan on the PR. Apply the plan that was reviewed.** Use a saved
  `terraform plan` or `tofu plan`, or `what-if` for Bicep. What-if can report false
  changes, and cannot see template spec references, so read it as a prediction.
- **Write tests only for logic**: a module with conditions, loops or computed
  names. A test that repeats a flat config proves nothing.
- **`terraform test` and `tofu test` create real resources by default.** On the PR
  use `command = plan` or mock providers (Terraform 1.7 or later). Run real-resource
  tests on a schedule in a throwaway account.
- **Choose Terraform or OpenTofu once per estate, and record it in an ADR.**
  Terraform is under the Business Source License. OpenTofu is MPL 2.0.

## Names

- **Each estate has one naming pattern, in one place in code**: a module or
  shared locals that every resource uses. Validate it in the gate. A convention
  that lives only in a document drifts.
- **A name holds only what stays true.** Use type, workload and environment. Add
  region when the name must differ per region, and an instance number when there
  can be more than one. Most cloud names cannot change, so owner, cost centre and
  the like go in tags or labels.
- **Names carry no sensitive data**, and global names become public DNS.
- **Check the provider's limits.** Length, characters and scope differ per resource
  type. A storage account allows no hyphen.

## Non-production

- **A non-production environment billed by the hour has an owner and an off
  schedule.** Use the platform's own schedule or scale to zero first. A pipeline
  is the fallback. Skip this where the saving is less than the work.
- **Starting must be proven.** Run the wake-up on the schedule and check its
  health. Tell the alerts: an environment that is off is not an outage
  (`house-otel`).

## Dynamic scanning

- **An HTTP service with a non-production deployment gets a dynamic scan.** This
  rule does not apply to a library or a CLI. ZAP is the default (official image
  `ghcr.io/zaproxy/zaproxy`). Pin ZAP and every other scanner container image by
  `@sha256:` digest (for example `ghcr.io/zaproxy/zaproxy@sha256:<digest> # 2.x.y`),
  never by a mutable tag such as `:stable` or `:latest` alone.
- **The baseline scan runs on each deploy to non-production.** It is passive. Its
  spider runs for one minute by default and it reports every alert as WARN, so a
  pipeline with no rules file never fails. Commit the rules file, and give each
  IGNORE a reason.
- **The active scans run on a schedule, or before a release.** Full scan and API
  scan attack the target. Run them only on a non-production target you own, or
  have written permission to test. Give the API scan the OpenAPI file, and log in
  first where the service needs it.
- **A finding becomes one tracked issue.** A confirmed finding at the severity the
  rules file sets to FAIL opens an issue, deduplicated by rule and URL. A report
  that nobody opens is not a control.

## Security scanning

- **Each scan runs where its cost fits.**
  - **Every PR (fast, deterministic):** scan dependency lock files for known
    vulnerabilities (Trivy for Python, TypeScript and .NET; `cargo deny` for
    Rust).
  - **Nightly (slow history scan):** scan full git history for verified live
    secrets (TruffleHog `--only-verified`).
  - **Scheduled or manual on `main` (expensive, non-deterministic):** run
    agentic/deep security reviews for services and apps with a mandatory spend
    cap.
- **Pin every scanner to an exact release at least seven days old.** Require
  `@sha256:` digest pins on all scanner container images (even when paired with
  a human-readable version tag or comment) and verify downloaded binaries by
  SHA-256 plus cryptographic signature/attestation where published (e.g.,
  Sigstore/cosign for Trivy). Never run floating tags or `latest` (for context,
  Trivy v0.69.4 to v0.69.6 were compromised in March 2026, CVE-2026-33634).
  Move pins via PRs with cooldown and verification — automated where
  cryptographically verified, human-reviewed where the tool holds high-privilege
  secrets.
- **Isolate scanners that hold both a Docker socket and an LLM key on a
  dedicated VM**, not a shared container runner. Restrict egress to the forge,
  LLM API and package/image registries, enforce an explicit spend cap, and turn
  off scanner telemetry.
- **Run agentic code-reading security scans on the default branch only.** Never
  run them on untrusted PRs where repo code can carry prompt injections against
  the job's secrets; enforce the boundary in the forge's secret scoping, not
  only in branch-editable scripts.
- **A finding becomes one deduplicated tracked issue**, as in Dynamic scanning.

For the Copier template's concrete Trivy, TruffleHog and Strix job scripts, pin
files (`trivy.pin`, `security.pin`), budget flags and forge secret scoping, see
[references/security-scans.md](references/security-scans.md).
