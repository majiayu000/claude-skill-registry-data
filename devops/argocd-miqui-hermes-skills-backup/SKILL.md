---
name: argocd
description: Operate GitOps apps, projects, repos, clusters and tokens.
version: 1.2.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [argocd, gitops, kubernetes, deployment, applicationset, cli, api]
    related_skills: [argocd-advanced, argo-workflows, deployment-engineer]
---

# ArgoCD Skill

## Overview

Use this skill for the core operational surface of Argo CD: authenticating, managing Applications, Projects, repositories, clusters, accounts, and routine sync or health troubleshooting.

This skill is the primary routing point for normal Argo CD work. For deeper ApplicationSet automation, image updater flows, and cluster bootstrapping, route to `argocd-advanced`. For workflow execution engines and pipeline DAGs on Kubernetes, route to `argo-workflows`.

## When to Use

- Creating, syncing, diffing, waiting on, rolling back, or deleting Argo CD Applications
- Managing Argo CD Projects, repositories, clusters, and account tokens
- Using the Argo CD CLI or REST API for day-to-day GitOps operations
- Troubleshooting app health, sync status, repo connectivity, cluster auth, and RBAC issues

Do not use this skill for:
- Argo Workflows DAG/steps/CronWorkflow authoring or Hera Python SDK work
- Advanced ApplicationSet platform patterns, image updater automation, or new-cluster bootstrapping when `argocd-advanced` is the better router

## Authentication Setup

Generate and use bearer tokens for all operations:

```bash
# Log in (prompts for the password; or use --sso)
argocd login "$ARGOCD_SERVER" --username admin

# Generate a token for a service account that has the apiKey capability.
# The built-in admin account only has `login`, so it cannot generate tokens by default.
ARGOCD_TOKEN=$(argocd account generate-token --account cibot --expires-in 7d)

# Export for subsequent commands
export ARGOCD_SERVER="argocd.example.com"
export ARGOCD_AUTH_TOKEN="$ARGOCD_TOKEN"
```

**Service account setup** (in argocd-cm ConfigMap):

```yaml
data:
  accounts.cibot: apiKey,login
  accounts.cibot.enabled: "true"
```

## REST API Pattern

All API calls use this pattern:

```bash
curl -s -H "Authorization: Bearer $ARGOCD_AUTH_TOKEN" \
  -H "Content-Type: application/json" \
  "https://$ARGOCD_SERVER/api/v1/{endpoint}"
```

## Quick Reference

### Applications

```bash
# List all applications
argocd app list -o json

# Create application
argocd app create myapp \
  --repo https://github.com/org/repo.git \
  --path manifests \
  --dest-server https://kubernetes.default.svc \
  --dest-namespace default \
  --sync-policy automated \
  --auto-prune \
  --self-heal

# Sync with options
argocd app sync myapp --timeout 300

# Also delete live resources that are no longer in Git (preview first)
argocd app diff myapp
argocd app sync myapp --prune --timeout 300

# Sync specific resources only
argocd app sync myapp --resource apps:Deployment:nginx

# Dry run
argocd app sync myapp --dry-run

# Wait for health
argocd app wait myapp --health --sync --timeout 300

# Get status
argocd app get myapp -o json | jq '{health: .status.health.status, sync: .status.sync.status}'

# Rollback: starts at once, no confirmation or dry run; refused while auto-sync is on.
# The highest ID is the current deployment, so pick a lower one.
argocd app history myapp
argocd app rollback myapp <history-id>

# Delete the app AND its resources (cascade is the default; asks for confirmation)
argocd app delete myapp
# Delete only the Application and keep the resources
argocd app delete myapp --cascade=false

# Terminate running operation
argocd app terminate-op myapp
```

### ApplicationSets

```bash
# Create/update ApplicationSet
argocd appset create appset.yaml --upsert

# List
argocd appset list

# Get details
argocd appset get myappset -o yaml

# Delete (also deletes the generated Applications and their resources; asks for confirmation)
argocd appset delete myappset
```

### Projects

```bash
# Create project
argocd proj create myproject -d https://kubernetes.default.svc,default -s https://github.com/org/*

# Add destinations/sources
argocd proj add-destination myproject https://kubernetes.default.svc 'team-*'
argocd proj add-source myproject 'https://github.com/org/*'

# Manage roles
argocd proj role create myproject deployer
argocd proj role add-policy myproject deployer -a sync -p allow -o '*'
argocd proj role add-group myproject deployer my-sso-group

# Generate role token
argocd proj role create-token myproject deployer --expires-in 24h

# Sync windows
argocd proj windows add myproject \
  --kind allow --schedule "0 22 * * *" --duration 2h
argocd proj windows list myproject
```

### Repositories

```bash
# Add HTTPS repo with token
argocd repo add https://github.com/org/repo --username git --password $GH_TOKEN

# Add SSH repo
argocd repo add git@github.com:org/repo.git --ssh-private-key-path ~/.ssh/id_rsa

# Add Helm repo
argocd repo add https://charts.example.com --type helm --name myrepo

# Add OCI registry
argocd repo add registry.example.com \
  --type helm --enable-oci --username user --password pass

# Credential template (applies to matching repos)
argocd repocreds add https://github.com/myorg/ --username git --password $TOKEN

# List/remove
argocd repo list
argocd repo rm https://github.com/org/repo
```

### Clusters

```bash
# Add cluster from kubeconfig context
argocd cluster add my-context --name production

# List clusters
argocd cluster list

# Get cluster details
argocd cluster get https://production.example.com

# Rotate credentials
argocd cluster rotate-auth production

# Remove cluster
argocd cluster rm https://production.example.com
```

### Accounts

```bash
# List accounts
argocd account list

# Generate token
argocd account generate-token --account cibot --expires-in 7d --id deploy-token

# Check permissions
argocd account can-i sync applications '*'
argocd account can-i get applications 'myproject/*'

# Update password
argocd account update-password --account admin

# Get user info
argocd account get-user-info
```

## REST API Examples

See `References/api-reference.md` for complete endpoint documentation.

### Create Application via API

```bash
curl -X POST -H "Authorization: Bearer $ARGOCD_AUTH_TOKEN" \
  -H "Content-Type: application/json" \
  "https://$ARGOCD_SERVER/api/v1/applications" \
  -d '{
    "metadata": {"name": "myapp", "namespace": "argocd"},
    "spec": {
      "project": "default",
      "source": {
        "repoURL": "https://github.com/org/repo.git",
        "path": "manifests",
        "targetRevision": "HEAD"
      },
      "destination": {
        "server": "https://kubernetes.default.svc",
        "namespace": "default"
      },
      "syncPolicy": {
        "automated": {"prune": true, "selfHeal": true},
        "syncOptions": ["CreateNamespace=true"]
      }
    }
  }'
```

### Sync Application via API

```bash
curl -X POST -H "Authorization: Bearer $ARGOCD_AUTH_TOKEN" \
  -H "Content-Type: application/json" \
  "https://$ARGOCD_SERVER/api/v1/applications/myapp/sync" \
  -d '{
    "revision": "HEAD",
    "prune": true,
    "dryRun": false,
    "strategy": {"hook": {}},
    "syncOptions": {"items": ["CreateNamespace=true"]}
  }'
```

### Get Application Status

```bash
curl -s -H "Authorization: Bearer $ARGOCD_AUTH_TOKEN" \
  "https://$ARGOCD_SERVER/api/v1/applications/myapp" | \
  jq '{name: .metadata.name, health: .status.health.status, sync: .status.sync.status}'
```

## Application Spec Reference

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: myapp
  namespace: argocd
  finalizers:
    - resources-finalizer.argocd.argoproj.io
spec:
  project: default

  source:
    repoURL: https://github.com/org/repo.git
    targetRevision: HEAD
    path: manifests

    # Helm options
    helm:
      releaseName: my-release
      valueFiles: [values.yaml, values-prod.yaml]
      parameters:
        - name: image.tag
          value: v1.0.0

    # Kustomize options
    kustomize:
      namePrefix: prod-
      images: [gcr.io/image:v1.0.0]

  destination:
    server: https://kubernetes.default.svc
    namespace: default

  syncPolicy:
    automated:
      prune: true
      selfHeal: true
    syncOptions:
      - CreateNamespace=true
      - ServerSideApply=true
      - PruneLast=true
    retry:
      limit: 5
      backoff:
        duration: 5s
        factor: 2
        maxDuration: 3m

  ignoreDifferences:
    - group: apps
      kind: Deployment
      jsonPointers: [/spec/replicas]
```

## ApplicationSet Generators

See `References/api-reference.md` for complete generator patterns. The parameters a template can use depend on the generator: `clusters` gives `.name` and `.server`, `git` directories give `.path.path` and `.path.basename`, and `list` gives whatever keys you define.

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: cluster-apps
  namespace: argocd
spec:
  goTemplate: true
  goTemplateOptions: ["missingkey=error"]
  generators:
    # Matrix generator (every selected cluster x every app directory)
    - matrix:
        generators:
          - clusters:
              selector:
                matchLabels:
                  environment: production
          - git:
              repoURL: https://github.com/org/apps.git
              revision: HEAD
              directories:
                - path: apps/*

  template:
    metadata:
      name: '{{.name}}-{{.path.basename}}'
    spec:
      project: default
      source:
        repoURL: https://github.com/org/apps.git
        targetRevision: HEAD
        path: '{{.path.path}}'
      destination:
        server: '{{.server}}'
        namespace: '{{.path.basename}}'
```

A list generator on its own:

```yaml
  generators:
    - list:
        elements:
          - cluster: dev
            url: https://dev.example.com
          - cluster: prod
            url: https://prod.example.com
```

## Sync Options Reference

| Option | Description |
|--------|-------------|
| `Prune=false` | Never prune (as an annotation on one resource, or for the whole app); `Prune=confirm` waits for approval |
| `PruneLast=true` | Prune after sync completes |
| `Replace=true` | Use replace instead of apply |
| `ServerSideApply=true` | Use server-side apply |
| `CreateNamespace=true` | Create namespace if missing |
| `ApplyOutOfSyncOnly=true` | Only sync changed resources |
| `Validate=false` | Skip kubectl validation |
| `Force=true` | Delete and recreate; causes downtime. Works only with `Replace=true` or client-side apply |
| `RespectIgnoreDifferences=true` | Respect ignoreDifferences on sync |

## Resource Hooks and Waves

```yaml
metadata:
  annotations:
    # Sync wave (lower = earlier)
    argocd.argoproj.io/sync-wave: "-1"

    # Hook phase
    argocd.argoproj.io/hook: PreSync|Sync|PostSync|SyncFail|PostDelete

    # Hook deletion policy
    argocd.argoproj.io/hook-delete-policy: HookSucceeded|HookFailed|BeforeHookCreation
```

## Health Status Values

| Status | Description |
|--------|-------------|
| `Healthy` | Resource running correctly |
| `Progressing` | Deployment in progress |
| `Degraded` | Health check failed |
| `Suspended` | Resource paused |
| `Missing` | Resource doesn't exist |
| `Unknown` | Cannot determine health |

## CLI Global Flags

| Flag | Description |
|------|-------------|
| `--server` | ArgoCD server address |
| `--auth-token` | Bearer token |
| `--grpc-web` | Use gRPC-web (for proxies) |
| `--insecure` | Skip TLS verification |
| `--plaintext` | Disable TLS |
| `--config` | Config file path |
| `-o json/yaml/wide` | Output format |

## Error Handling

```bash
# Check if app exists before operations
if argocd app get myapp &>/dev/null; then
  argocd app sync myapp
else
  argocd app create myapp ...
fi

# Wait with timeout and handle failure
if ! argocd app wait myapp --health --timeout 300; then
  echo "App failed to become healthy"
  argocd app get myapp
  exit 1
fi

# Idempotent upsert pattern
argocd app create myapp --upsert ...
argocd repo add https://repo --upsert ...
```

## Common Workflows

### Deploy and Wait Pattern

```bash
argocd app sync myapp --async
argocd app wait myapp --health --sync --timeout 300
```

### Canary/Blue-Green with Argo Rollouts

```bash
# See which actions are available now
argocd app actions list myapp --kind Rollout --resource-name my-rollout

# Continue from a pause, or skip the remaining steps and promote fully
argocd app actions run myapp resume --kind Rollout --resource-name my-rollout
argocd app actions run myapp promote-full --kind Rollout --resource-name my-rollout
```

### Multi-Cluster Deployment

```bash
# Register clusters
argocd cluster add dev-context --name dev
argocd cluster add prod-context --name prod

# Use ApplicationSet with cluster generator
```

## Admin Operations

```bash
# Get initial admin password
argocd admin initial-password -n argocd

# Export all resources for backup (the file contains repository and cluster credentials)
argocd admin export -n argocd > backup.yaml

# Import from backup: preview, then apply. The `-` (stdin) argument is required.
argocd admin import -n argocd --dry-run - < backup.yaml
argocd admin import -n argocd - < backup.yaml

# Start local dashboard (core mode)
argocd admin dashboard

# Validate RBAC policy
argocd admin settings rbac validate --policy-file policy.csv

# Test RBAC permission
argocd admin settings rbac can role:developer sync applications 'myproject/*' --policy-file policy.csv

# Notification management
argocd admin notifications template get -n argocd
argocd admin notifications trigger get -n argocd
```

## Troubleshooting Quick Reference

```bash
# Check diff for out-of-sync apps
argocd app diff myapp

# Force refresh from Git
argocd app get myapp --hard-refresh

# View detailed sync operation
argocd app get myapp --show-operation

# Check application conditions
argocd app get myapp -o json | jq '.status.conditions'

# Terminate stuck sync
argocd app terminate-op myapp

# Check controller logs
kubectl logs -n argocd -l app.kubernetes.io/name=argocd-application-controller --tail=100

# Apps not healthy
argocd app list -o json | \
  jq -r '.[] | select(.status.health.status != "Healthy") | .metadata.name'

# Apps out of sync
argocd app list -o json | \
  jq -r '.[] | select(.status.sync.status != "Synced") | .metadata.name'
```

For complete API endpoint documentation, see `References/api-reference.md`.
For complete CLI command reference, see `References/cli-reference.md`.
For troubleshooting guide, see `References/troubleshooting.md`.

---

## Absorbed sub-skills (post-consolidation)

This skill now subsumes the former `argocd-command` and `argocd-review` skills. Their original SKILL.md content (still useful as deep reference) lives under `References/`:

| Subject | Path |
|---------|------|
| Step-by-step CLI workflows (login, apps, clusters, repos, projects) and a CLI wrapper | `References/command-workflows/` + `References/command-tools/` |
| Application review, diff, rollback, history, sync troubleshooting | `References/review.md` + `References/review-workflows/` + `References/review-tools/` |

For multi-cluster ApplicationSets, Image Updater, cluster bootstrapping, and workload onboarding, see the sibling **`argocd-advanced`** skill. For workflow orchestration, DAGs, steps, CronWorkflows, artifact passing, and Hera Python authoring, see **`argo-workflows`**. For general deployment strategy and rollout design, see **`deployment-engineer`** or **`deployment-pipeline-design`**.

---

## Gotchas

- **`OutOfSync` with empty diff:** Usually a Helm chart `releaseName` change or kustomize hash mismatch after a CRD upgrade. `argocd app diff` shows nothing — run `argocd app manifests` to see the rendered output.
- **`ignoreDifferences` silently ignored under SSA:** With Server-Side Diff enabled, schema-validation errors on unknown fields (e.g. Job `podReplacementPolicy` on K8s 1.29+) fire before ignoreDifferences runs. Disable SSA per-app via `argocd.argoproj.io/compare-options: ServerSideDiff=false`.
- **A namespace created by `CreateNamespace=true` is left behind** after a cascading delete, because it is not tracked as an app resource. It is deleted only if a Namespace manifest is part of the app. Use `--cascade=false` to detach the Application while keeping workloads.
- **Tokens can be revoked one at a time** with `argocd account delete-token --account <name> <token-id>`. Always pass `--id` to `generate-token` so you can tell which token is which.
- **Auto-sync tries each commit and parameter set only once.** After a failed attempt it does not retry on its own; fix the cause, or run a plain `argocd app sync`. `--force` is not needed for that: it deletes and recreates resources that cannot be patched.
- **`finalizers: [resources-finalizer.argocd.argoproj.io]` is required** for `kubectl delete application` to remove cluster resources. Without it, that command orphans everything the app deployed. `argocd app delete` adds the finalizer itself unless you pass `--cascade=false`.
