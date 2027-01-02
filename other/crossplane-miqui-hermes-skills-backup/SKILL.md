---
name: crossplane
description: Build self-service infrastructure APIs on Kubernetes.
version: 2.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [crossplane, iac, kubernetes, platform-engineering, managed-resources, xrd, composition, functions, providers, multi-cloud]
    related_skills: [cloud-architect, terraform-infrastructure, cdk-patterns]
---

# Crossplane

## Overview

Crossplane turns Kubernetes into a control plane for cloud infrastructure and higher-level platform APIs. Use it to model external resources as Kubernetes objects, then layer reusable abstractions on top so application teams request infrastructure through stable, self-service APIs instead of provider-specific YAML.

This skill describes **Crossplane v2** (checked against 2.5). For v1 clusters and older manifests see [Crossplane v1](#crossplane-v1).

Core hierarchy:

```text
Composite Resource / XR (namespaced by default)
  -> Managed Resources, and any other Kubernetes resources
    -> External cloud resources
```

Effective Crossplane work usually means:

- installing only the provider packages you actually need
- creating secure `ProviderConfig` objects for each account or environment
- exposing opinionated APIs through XRDs
- composing resources with a pipeline of composition functions
- debugging reconciliation through conditions, events, and provider logs
- treating compositions and provider versions like APIs that require rollout discipline

## When to Use

Use this skill when you need to:

- build internal platform APIs for infrastructure on Kubernetes
- design or review Crossplane providers, managed resources, XRDs, or compositions
- translate cloud-specific resources into safer self-service abstractions
- decide between direct managed resources and composite abstractions
- move from Crossplane v1 to v2
- troubleshoot why an XR or managed resource is not becoming ready
- plan production patterns for multi-account, multi-team, or multi-environment setups

Do not default to Crossplane when the task is only a small one-off resource change and the organization does not already operate Kubernetes as a platform control plane.

## Core Concepts

### Providers and ProviderConfigs

- **Provider** installs a controller package that reconciles a family of external resources.
- **ProviderConfig** tells those resources how to authenticate and which account, project, or subscription to use.

Guidance:

- Prefer scoped providers or provider families when practical instead of a giant install footprint.
- Treat provider package versions as verified inputs, not copy-paste constants.
- Keep credentials and account selection out of tenant-controlled paths unless that is an intentional platform feature.
- Prefer workload identity mechanisms over long-lived static secrets when available.

Package names must include the registry. Crossplane v2 has no default registry.

```yaml
apiVersion: pkg.crossplane.io/v1
kind: Provider
metadata:
  name: provider-aws-s3
spec:
  package: xpkg.crossplane.io/crossplane-contrib/provider-aws-s3:<verified-version>
```

v2 providers offer two kinds of configuration:

- `ClusterProviderConfig` can be used by managed resources in every namespace.
- `ProviderConfig` can be used only by managed resources in its own namespace.

```yaml
apiVersion: aws.m.upbound.io/v1beta1
kind: ClusterProviderConfig
metadata:
  name: platform-prod
spec:
  credentials:
    source: IRSA  # IAM role of the provider's ServiceAccount on EKS; no stored key
```

For a cluster without workload identity, use a Secret and rotate the key:

```yaml
apiVersion: aws.m.upbound.io/v1beta1
kind: ClusterProviderConfig
metadata:
  name: platform-dev
spec:
  credentials:
    source: Secret
    secretRef:
      namespace: crossplane-system
      name: aws-creds
      key: creds
```

A `ClusterProviderConfig` is open to everyone who may create managed resources in any namespace. To keep an account for one team, use a `ProviderConfig` in that team's namespace.

Recommended pattern:

- one provider configuration per environment or account
- explicit names like `platform-dev`, `platform-staging`, `platform-prod`
- compositions select the right config unless tenant choice is intentional

### Managed Resources

Managed resources are the lowest practical abstraction. They are useful for:

- early exploration
- platform team experiments
- cases where abstraction adds little value
- debugging the exact provider schema before wrapping it in a composite

Example:

```yaml
apiVersion: s3.aws.m.upbound.io/v1beta1
kind: Bucket
metadata:
  name: app-data
  namespace: team-a
spec:
  forProvider:
    region: us-west-2
    tags:
      ManagedBy: crossplane
      Environment: dev
  providerConfigRef:
    kind: ClusterProviderConfig
    name: platform-dev
```

The `.m.` in the API group marks the namespaced version. The same provider also installs the older cluster-scoped version (`s3.aws.upbound.io`), which Crossplane treats as legacy.

> **Deleting a managed resource deletes the cloud resource.** Namespaced resources go when their namespace goes, so `kubectl delete namespace team-a` would also delete this bucket. See [Safe deletion behavior](#safe-deletion-behavior).

Use managed resources directly only when consumers truly need provider-specific control. Otherwise, promote them behind an XR.

## Designing XRDs

### XRDs

An XRD defines the API you want platform users to consume. Keep it:

- small
- opinionated
- validated
- versioned
- decoupled from raw provider fields

Good XRDs expose business-meaningful parameters like `size`, `region`, `backupRetentionDays`, or `highAvailability`, not dozens of provider knobs.

Example skeleton:

```yaml
apiVersion: apiextensions.crossplane.io/v2
kind: CompositeResourceDefinition
metadata:
  name: postgresqlinstances.database.example.org
spec:
  scope: Namespaced
  group: database.example.org
  names:
    kind: PostgreSQLInstance
    plural: postgresqlinstances
  versions:
    - name: v1alpha1
      served: true
      referenceable: true
      schema:
        openAPIV3Schema:
          type: object
          properties:
            spec:
              type: object
              properties:
                parameters:
                  type: object
                  properties:
                    size:
                      type: string
                      enum: [small, medium, large]
                    storageGB:
                      type: integer
                      minimum: 20
                      default: 20
                    highAvailability:
                      type: boolean
                      default: false
                  required:
                    - size
                writeConnectionSecretToRef:
                  type: object
                  properties:
                    name:
                      type: string
                  required:
                    - name
              required:
                - parameters
                - writeConnectionSecretToRef
            status:
              type: object
              properties:
                address:
                  type: string
```

`writeConnectionSecretToRef` is an ordinary field that this API defines itself; the composition below reads it. Every field that a composition writes back, such as `status.address`, must be in the schema.

### Scope

The `scope` field of the XRD decides where XRs live:

| Scope | Meaning |
|---|---|
| `Namespaced` (default) | XRs live in a namespace and compose resources in that namespace |
| `Cluster` | XRs are cluster-scoped and can compose resources in any namespace |
| `LegacyCluster` | v1 behavior with claims; see [Crossplane v1](#crossplane-v1) |

Implications:

- the XR itself is the self-service interface; v2 XRs do not support claims
- grant app teams RBAC on the XR kind in their namespace, not on managed resources
- compositions ignore a namespace set in the template of a namespaced XR

Example XR:

```yaml
apiVersion: database.example.org/v1alpha1
kind: PostgreSQLInstance
metadata:
  name: orders-db
  namespace: team-a
spec:
  parameters:
    size: medium
    storageGB: 100
    highAvailability: true
  writeConnectionSecretToRef:
    name: orders-db-conn
```

## Writing Compositions That Age Well

A composition maps an XR to one or more resources. In v2 every composition is a pipeline of functions (`mode: Pipeline`). A composition can create any Kubernetes resource, but Crossplane needs a ClusterRole with the label `rbac.crossplane.io/aggregate-to-crossplane: "true"` for kinds that are neither managed resources nor XRs.

## Output Discipline for Manifest-Only Requests

When the user asks to "complete the code for the yaml files," "only fill the manifests," or otherwise constrains the deliverable to Kubernetes/Crossplane YAML, treat that as a hard output-shape requirement.

Required behavior:

- return only the requested manifest files, in the requested filenames and order
- do not add README work, PR/publish workflow, repo-maintenance steps, or extra explanatory deliverables unless the user explicitly asks for them
- keep architectural claims synchronized with the manifests that actually exist; do not describe flexibility, resources, or post-processing that the YAML does not implement
- represent hard-coded values, placeholders, and manual follow-up points in the manifests themselves or in terse file-local comments, not in a separate speculative document
- when the request is for the standard Crossplane bundle shape, default to `providers.yaml`, `functions.yaml`, `provider-config.yaml`, `xrd.yaml`, `composition.yaml`, and `xr.yaml`

See `references/manifest-bundle-output.md` for a concise checklist tailored to manifest-only Crossplane tasks.

### Prefer stable platform inputs over raw cloud inputs

Good composition design:

- accept `small|medium|large`
- map to instance class with transforms
- choose network defaults centrally
- apply platform tags automatically
- expose only the connection details users need

Install the functions first:

```yaml
apiVersion: pkg.crossplane.io/v1
kind: Function
metadata:
  name: function-patch-and-transform
spec:
  package: xpkg.crossplane.io/crossplane-contrib/function-patch-and-transform:<verified-version>
---
apiVersion: pkg.crossplane.io/v1
kind: Function
metadata:
  name: function-auto-ready
spec:
  package: xpkg.crossplane.io/crossplane-contrib/function-auto-ready:<verified-version>
```

Example:

```yaml
apiVersion: apiextensions.crossplane.io/v1
kind: Composition
metadata:
  name: postgresqlinstances.aws
  labels:
    provider: aws
    service: postgres
spec:
  compositeTypeRef:
    apiVersion: database.example.org/v1alpha1
    kind: PostgreSQLInstance
  mode: Pipeline
  pipeline:
    - step: patch-and-transform
      functionRef:
        name: function-patch-and-transform
      input:
        apiVersion: pt.fn.crossplane.io/v1beta1
        kind: Resources
        # Secret for the user of the XR, built from connectionDetails below
        writeConnectionSecretToRef:
          patches:
            - type: FromCompositeFieldPath
              fromFieldPath: spec.writeConnectionSecretToRef.name
              toFieldPath: name
        resources:
          - name: db
            base:
              apiVersion: rds.aws.m.upbound.io/v1beta1
              kind: Instance
              spec:
                forProvider:
                  region: us-west-2
                  engine: postgres
                  username: dbadmin
                  autoGeneratePassword: true
                  passwordSecretRef:
                    key: password
                  storageEncrypted: true
                  publiclyAccessible: false
                  skipFinalSnapshot: false
                providerConfigRef:
                  kind: ClusterProviderConfig
                  name: platform-prod
            patches:
              - type: FromCompositeFieldPath
                fromFieldPath: spec.parameters.size
                toFieldPath: spec.forProvider.instanceClass
                transforms:
                  - type: map
                    map:
                      small: db.t3.micro
                      medium: db.t3.medium
                      large: db.m6i.large
              - type: FromCompositeFieldPath
                fromFieldPath: spec.parameters.storageGB
                toFieldPath: spec.forProvider.allocatedStorage
              - type: FromCompositeFieldPath
                fromFieldPath: spec.parameters.highAvailability
                toFieldPath: spec.forProvider.multiAz
              # Secrets are per XR, so their names must differ
              - type: FromCompositeFieldPath
                fromFieldPath: metadata.name
                toFieldPath: spec.forProvider.passwordSecretRef.name
                transforms:
                  - type: string
                    string:
                      type: Format
                      fmt: "%s-master-password"
              - type: FromCompositeFieldPath
                fromFieldPath: metadata.name
                toFieldPath: spec.writeConnectionSecretToRef.name
                transforms:
                  - type: string
                    string:
                      type: Format
                      fmt: "%s-db-raw"
              # Without this name AWS refuses to delete the database
              - type: FromCompositeFieldPath
                fromFieldPath: metadata.uid
                toFieldPath: spec.forProvider.finalSnapshotIdentifier
                transforms:
                  - type: string
                    string:
                      type: Format
                      fmt: "final-%s"
              - type: ToCompositeFieldPath
                fromFieldPath: status.atProvider.address
                toFieldPath: status.address
            connectionDetails:
              - name: host
                type: FromConnectionSecretKey
                fromConnectionSecretKey: host
              - name: port
                type: FromConnectionSecretKey
                fromConnectionSecretKey: port
              - name: username
                type: FromConnectionSecretKey
                fromConnectionSecretKey: username
              - name: password
                type: FromConnectionSecretKey
                fromConnectionSecretKey: password
    - step: ready
      functionRef:
        name: function-auto-ready
```

This hands the master user to the app team. For production, create a separate database user with fewer rights and expose that one.

Render a composition locally before you apply it. This needs the Crossplane CLI and Docker, but no cluster:

```bash
crossplane composition render xr.yaml composition.yaml functions.yaml
```

### Composition selection

Use intentionally:

- `spec.crossplane.compositionRef` when the exact composition should be fixed
- `spec.crossplane.compositionSelector` when label-based selection is part of the platform design
- XRD defaults when users should not need to choose

Avoid making composition choice a tenant burden unless it is itself a supported product feature.

### Composition updates affect live systems

Treat composition changes carefully.

Do not assume a composition edit is safe because no new XRs are being created. The default update policy is `Automatic`: every existing XR moves to the new revision at once.

To roll out in steps, set `defaultCompositionUpdatePolicy: Manual` in the XRD, or `spec.crossplane.compositionUpdatePolicy: Manual` on an XR, and then change `spec.crossplane.compositionRevisionRef` for one XR at a time.

Operational advice:

- review composition changes like API changes
- promote through dev, staging, and prod
- use composition revisions intentionally
- document which fields may cause replacement or disruptive drift
- communicate rollout expectations to application teams

## Composition Functions and Conditional Resources

Use another function when `function-patch-and-transform` becomes too rigid. It has no loops or conditionals.

Best use cases:

- conditional resource creation
- loops or fan-out logic
- nontrivial naming or derived values
- combining multiple sources into rendered resources

Common choices are `function-go-templating`, `function-python` and `function-kcl`. Every resource listed in a `function-patch-and-transform` input is always part of desired state. If you truly need conditional creation, prefer:

1. separate compositions for distinct product tiers, or
2. a function that emits the resource only when it is wanted

Minimal conditional example with `function-go-templating`, for an XR with a boolean `spec.backupBucket`:

```yaml
apiVersion: apiextensions.crossplane.io/v1
kind: Composition
metadata:
  name: appplatforms.aws
spec:
  compositeTypeRef:
    apiVersion: platform.example.org/v1alpha1
    kind: AppPlatform
  mode: Pipeline
  pipeline:
    - step: render
      functionRef:
        name: function-go-templating
      input:
        apiVersion: gotemplating.fn.crossplane.io/v1beta1
        kind: GoTemplate
        source: Inline
        inline:
          template: |
            {{ if .observed.composite.resource.spec.backupBucket }}
            apiVersion: s3.aws.m.upbound.io/v1beta1
            kind: Bucket
            metadata:
              annotations:
                gotemplating.fn.crossplane.io/composition-resource-name: backup
            spec:
              forProvider:
                region: us-west-2
              providerConfigRef:
                kind: ClusterProviderConfig
                name: platform-prod
            {{ end }}
    - step: ready
      functionRef:
        name: function-auto-ready
```

If the condition later becomes false, Crossplane deletes the resource, and the bucket with it.

Guidance:

- use separate compositions if the variation is large or product-level
- use a function when the variation is tactical and maintainable
- do not fake conditionals with placeholder resources
- keep the rendered resource set predictable and testable

## Debugging Workflow

When Crossplane is failing, debug from top to bottom.

### 1. See the whole tree

```bash
crossplane resource trace postgresqlinstance orders-db -n team-a
```

This lists the XR and everything below it with its conditions. Start with the lowest resource that is not ready.

### 2. Inspect the XR

```bash
kubectl describe postgresqlinstance orders-db -n team-a
kubectl get postgresqlinstance orders-db -n team-a -o yaml
```

Look for:

- `Ready` and `Synced` conditions
- events, including messages from functions
- under `spec.crossplane`: the selected composition, its revision and `resourceRefs`
- whether the connection secret was written

### 3. Inspect managed resources

```bash
kubectl get managed -A
kubectl describe <managed-kind> <managed-name> -n <namespace>
```

Look for:

- provider auth errors
- invalid cloud parameters
- missing dependencies such as subnet groups or security groups
- external-name mismatch or immutable field problems

### 4. Inspect providers and package health

```bash
kubectl get providers
kubectl get functions
kubectl describe provider provider-aws-s3
kubectl get clusterproviderconfigs.aws.m.upbound.io
kubectl get providerconfigs.aws.m.upbound.io -A
kubectl logs -n crossplane-system -l pkg.crossplane.io/provider
kubectl logs -n crossplane-system deployment/crossplane
```

Focus on:

- unhealthy provider package
- missing or broken credentials
- API throttling
- CRD or provider schema mismatch after upgrades

## Production Patterns

### Version discipline

- pin provider and function packages to versions you have verified
- upgrade deliberately, not implicitly
- re-check examples against installed CRDs before applying them
- expect provider schema drift over time

### Secure account isolation

- separate prod and non-prod accounts or projects
- bind them to separate `ProviderConfig` or `ClusterProviderConfig` objects
- use least-privilege credentials
- prefer workload identity over static keys

### Safe deletion behavior

- by default the cloud resource is deleted together with the managed resource
- for critical data stores, leave out `Delete`: `managementPolicies: ["Observe", "Create", "Update", "LateInitialize"]`. The cloud resource then stays and needs manual cleanup
- namespaced managed resources have no `deletionPolicy` field; it exists only on the legacy cluster-scoped ones
- block accidental deletion with a `Usage` (`protection.crossplane.io/v1beta1`), and with the cloud's own deletion protection
- remove managed resources before you uninstall a provider or Crossplane; nothing cleans up afterwards
- document deletion semantics clearly for tenants

### Connection secret hygiene

- expose only necessary keys
- connection secrets are written to the namespace of the resource, so everyone who can read secrets there can read them
- avoid leaking admin credentials broadly
- standardize secret key names across XRDs

### API design discipline

- keep XRDs focused on one logical product
- encode guardrails with enums, min/max, patterns, and defaults
- publish examples for the supported happy path
- document mutable vs disruptive parameters

## Common Pitfalls

1. **Using stale package versions.** Provider and function examples age quickly; verify current package coordinates and schemas before reuse. See `references/official-docs.md` for canonical Crossplane and Marketplace links.
2. **Confusing scope.** In v2, XRs and managed resources are namespaced by default. In v1 only claims were.
3. **Exposing raw provider fields in the XRD.** This makes the platform API brittle.
4. **Assuming composition updates only affect new resources.** Existing XRs adopt new revisions automatically unless the policy is `Manual`.
5. **Trying to do conditional creation with patch-and-transform.** Use separate compositions or a templating function.
6. **Letting tenants choose ProviderConfigs without guardrails.** That can create privilege or account-isolation problems.
7. **Ignoring immutable fields.** Many provider fields trigger replacement or are not updatable in place.
8. **Skipping tags and labels.** You lose ownership, cost visibility, and debugging context.
9. **Writing oversized “do everything” XRDs.** Smaller APIs are easier to validate, compose, and version.

## Crossplane v1

Version 1.20 was the last v1 release. Crossplane v2 still runs v1-style resources: an XRD with `apiVersion: apiextensions.crossplane.io/v1` defaults to `scope: LegacyCluster`, which keeps cluster-scoped XRs, `claimNames`, and the composition fields directly under `spec` instead of `spec.crossplane`. Cluster-scoped managed resources (API groups without `.m.`) also keep working.

These v1 features are gone in v2, or limited to `LegacyCluster` XRs:

| Removed or limited | Use instead |
|---|---|
| `spec.resources` in a Composition (native patch and transform) | `mode: Pipeline` with `function-patch-and-transform` |
| Built-in connection secrets of XRs (`connectionSecretKeys`, `writeConnectionSecretsToNamespace`): `LegacyCluster` only | A composed Secret, as in the example above |
| `ControllerConfig` | `DeploymentRuntimeConfig` |
| External secret stores | Kubernetes Secrets or External Secrets Operator |
| Package names without a registry | Full names such as `xpkg.crossplane.io/...` |

Before the upgrade:

1. Go to v1.20 first, then one minor version at a time.
2. With the v1.20 CLI, run `crossplane beta upgrade check` against the cluster.
3. Convert old compositions with the same CLI: `crossplane beta convert pipeline-composition old.yaml -o new.yaml`.

There is no tool that moves existing cluster-scoped XRs and managed resources to the namespaced kind. Do not edit a composition that live XRs use to point at the `.m.` groups; Crossplane could replace the cloud resources. Create a new composition for new XRs.

## References

- Crossplane docs home: https://docs.crossplane.io/latest/
- Install Crossplane: https://docs.crossplane.io/latest/get-started/install/
- Composition overview: https://docs.crossplane.io/latest/composition/
- Managed resources: https://docs.crossplane.io/latest/managed-resources/
- Packages: https://docs.crossplane.io/latest/packages/
- Upbound Marketplace: https://marketplace.upbound.io/
- What changed in v2: https://docs.crossplane.io/latest/whats-new/
- Upgrade to v2: https://docs.crossplane.io/latest/guides/upgrade-to-crossplane-v2/
- Supplemental reference file: `references/official-docs.md`

## Verification Checklist

- [ ] Provider and function packages are pinned to currently verified versions.
- [ ] Each managed resource resolves a valid `ProviderConfig` or `ClusterProviderConfig`, and names the `kind`.
- [ ] XR and managed resource scopes are reflected correctly in RBAC and docs.
- [ ] XRD schemas use validation, defaults, and clear required fields.
- [ ] The composition hides provider-specific complexity behind stable platform inputs.
- [ ] Connection secrets land in the correct namespace with the correct keys.
- [ ] Conditional resources are implemented with separate compositions or functions.
- [ ] Composition update behavior for existing composites is understood before rollout.
- [ ] Management policies and deletion protection match environment and data-retention expectations.
- [ ] Conditions, events, package health, and provider logs are part of the operating workflow.
