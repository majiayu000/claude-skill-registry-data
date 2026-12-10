---
name: iac-security-check
description: Finds security misconfigurations in infrastructure-as-code pre-deploy (Terraform, Kubernetes, Helm, CloudFormation, compose, Dockerfile) with fixed snippets. Use when asked to audit IaC, harden k8s or Terraform, or find public buckets or open ports.
---

# IaC Security Check

Catch the misconfigurations that turn into breaches (a public bucket, SSH open to the world, a privileged pod, a password in a compose file) while they're still a diff, and fix each one with the smallest change that works.

This is a fast first pass, not a full scanner. For full coverage also run [checkov](https://www.checkov.io/), [trivy config](https://trivy.dev/) or [tfsec](https://github.com/aquasecurity/tfsec)/[kics](https://kics.io/) if they're installed, and say so in the report.

## 1. Scan

```bash
python3 scripts/iac_check.py                      # walk the repo
python3 scripts/iac_check.py infra/ k8s/          # only these paths
python3 scripts/iac_check.py --json               # for tooling
python3 scripts/iac_check.py --sarif > iac.sarif  # GitHub code scanning
python3 scripts/iac_check.py --fail-on medium     # stricter gate (default: high)
python3 scripts/iac_check.py --list-rules
```

It reads `Dockerfile*`, `*.dockerfile`, `Containerfile`, `docker-compose*.yml` and `compose*.yml`, Kubernetes YAML (multi-document), Helm templates, Terraform `.tf` and CloudFormation YAML/JSON. Stdlib only. It is read-only and offline, and never prints a secret value.

Exit codes: `0` nothing at or above `--fail-on` · `1` findings at or above it · `2` no IaC files found.

| Target | Rules (severity) |
|---|---|
| Dockerfile | `docker-root-user` (medium) · `docker-latest-tag` (medium) · `docker-no-digest` (low) · `docker-add-url` (medium) · `docker-curl-pipe-sh` (high) · `docker-secret-env` (high for ENV, medium for ARG, low for `NEXT_PUBLIC_`-style client keys) · `docker-sudo` (medium) · `docker-no-healthcheck` (info) |
| Compose | `compose-privileged` (high) · `compose-docker-socket` (high) · `compose-host-network` (medium) · `compose-db-port-exposed` (medium: 5432/3306/6379/27017/9200 not bound to 127.0.0.1) · `compose-plaintext-secret` (medium) |
| Kubernetes | `k8s-privileged`, `k8s-host-namespace`, `k8s-host-path`, `k8s-dangerous-capabilities`, `k8s-env-secret-literal` (high) · `k8s-exposed-db-service` (high for LoadBalancer, medium for NodePort) · `k8s-privilege-escalation`, `k8s-run-as-root`, `k8s-no-memory-limit`, `k8s-latest-tag` (medium) · `k8s-writable-rootfs`, `k8s-capabilities-not-dropped`, `k8s-sa-token-automount` (low) |
| Terraform / CloudFormation | `tf-provider-credentials` (critical) · `s3-public-acl`, `s3-public-access-block`, `sg-open-ingress` (22, 3389 and DB ports from 0.0.0.0/0 or ::/0), `rds-public`, `iam-wildcard`, `gcs-public`, `azure-blob-public` (high) · `rds-unencrypted`, `k8s-api-public-endpoint` (EKS/AKS) (medium) · `s3-no-encryption-config` (info: S3 encrypts with SSE-S3 by default) |

Every finding has `file:line`, the resource, the rule, a severity, why it matters, the fixed snippet and a doc link. Sources and which rules are heuristics: [references/sources.md](references/sources.md).

**Limits.** The script has its own small YAML and HCL readers. YAML: no anchors, aliases or tabs. HCL: no expression evaluation. Anything it can't read as a literal (`var.x`, `local.x`, functions, `dynamic` blocks, `{{ .Values }}`) is treated as unknown and not reported. The same goes for pod specs where Helm injects content with `toYaml`/`include`. Terraform resources are linked per directory only, with no modules and no state. A clean run is not proof. Files it couldn't parse are listed as `skipped`. Never report those as clean.

## 2. Explain

Start with critical and high. For each one, say in a sentence what an attacker gets: "anyone on the internet can try passwords against this Postgres", "this pod can mount the node's disk and read every other pod's secrets". Group the repetitive low/info rules (`docker-no-digest`, `docker-no-healthcheck`, `k8s-writable-rootfs`) into one line each with a count, instead of one item per file.

Some findings depend on context only the user has, so ask rather than assert:
- Is this compose file dev-only or deployed?
- Is the `0.0.0.0/0` on purpose (a public web port is fine, SSH isn't)?
- Does the app call the Kubernetes API (it needs the service account token)?

## 3. Fix as minimal diffs

Show before and after for each change, and keep the user's formatting and comments:

```diff
       securityContext:
-        privileged: true
+        allowPrivilegeEscalation: false
+        runAsNonRoot: true
+        capabilities:
+          drop: [ALL]
```

- Use the `fix` snippet from the finding, adapted to the file (names, indentation, the real port or range).
- **Never weaken things silently.** Don't delete a check, a USER line or an encryption setting to make something "work". Don't add `# iac-check: ignore` without the user agreeing, and always write a reason: `# iac-check: ignore sg-open-ingress public HTTPS LB, ticket SEC-12`. In Terraform `// iac-check: ignore …` works too. JSON CloudFormation has no comments, so it can't be suppressed inline.
- **Ask before anything that can break prod:**
  - network exposure: closing a security group, `publicly_accessible`, Service type, EKS/AKS endpoint access, compose ports;
  - non-root or read-only root filesystem on an image that may need to write or bind to port 80;
  - memory limits, because a limit that's too low gets the pod OOM-killed.
  Offer the safe path: add the allowed range first, or run with `--dry-run=server`/`terraform plan` and review.
- **RDS encryption** can only be set when the instance is created. On an existing database it means snapshot, copy encrypted, restore. Say so; don't just flip the flag.
- **Secrets:** move the value out, to `${VAR}` from an uncommitted `.env`, a `secretKeyRef`, build `--mount=type=secret` or the provider's env/profile. Then tell the user the old value is in git history and must be rotated. Use `env-secrets-guard` if it's installed.
- **Digests:** never invent one. Use `docker buildx imagetools inspect <image:tag>` or leave `<digest>` for the user.

## 4. Re-run

Run the script again and show before and after counts by severity. Anything left should be suppressed with a reason or explained.

## 5. CI

```yaml
# .github/workflows/iac.yml
name: iac
on: [pull_request]
permissions: { contents: read, security-events: write }
jobs:
  iac:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<sha> # v4
      - run: python3 path/to/iac_check.py --sarif > iac.sarif || true
      - uses: github/codeql-action/upload-sarif@<sha> # v3
        with: { sarif_file: iac.sarif }
      - run: python3 path/to/iac_check.py --fail-on high
```

Pin the actions to real SHAs (`gh-actions-auditor` can resolve them).

## Rules

- Read-only until the user approves a change. Don't run `terraform apply`, `kubectl apply`, `helm upgrade` or `docker compose up`.
- Never print, log or paste secret values, including in diffs. Show the variable name and `<redacted>`.
- Don't commit or push without explicit confirmation.
- Say clearly that this complements checkov/trivy/tfsec and doesn't replace them.
