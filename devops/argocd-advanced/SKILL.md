---
name: argocd-advanced
description: "Build ApplicationSets, image updates and cluster onboarding."
version: 1.2.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [argocd, applicationset, image-updater, gitops, kubernetes, multi-cluster]
    related_skills: [argocd, argo-workflows, deployment-engineer]
---

# ArgoCD Advanced

## Overview

Use this skill when core Argo CD application operations are not enough and the task shifts into higher-order GitOps automation: fleet-style ApplicationSet generation, automated image updates, multi-cluster bootstrap, or standardized workload onboarding.

This skill complements `argocd`; it does not replace it. Start with `argocd` for normal application lifecycle work, and move here when the task is about scale, automation, or platform patterns. If the task is about running workflow graphs on Kubernetes rather than reconciling GitOps applications, route to `argo-workflows`.

## When to Use

- Designing or troubleshooting ApplicationSet generators and templates
- Operating Argo CD Image Updater and git write-back flows
- Bootstrapping new Kubernetes clusters into an Argo CD multi-cluster setup
- Standardizing workload onboarding via ApplicationSet templates and repo patterns

## Scope routing

| If you need to… | Read |
|---|---|
| Implement multi-cluster app propagation with ApplicationSet generators (list / cluster / git / matrix / merge / SCM / pull-request / plugin) | `References/applicationset.md` plus `References/applicationset/` for deep-dive reference docs |
| Automate container image updates for ArgoCD-managed workloads (update strategies, ImageUpdater CRD, git write-back) | `References/image-updater.md` + `References/image-updater/` + `References/ArgocdImageUpdater/` + `Samples/image-updater/` |
| Bootstrap a new Kubernetes cluster into the multi-repo GitOps environment | `References/cluster-bootstrapping.md` + `References/cluster-bootstrapping/` + `References/ArgocdClusterBootstrapping/` |
| Onboard a new workload via the standardized ApplicationSet template | `References/application-install.md` + `Workflows/application-install/` |
| Look up which clusters target which services | `References/ClusterInventory.md` |

## Decision tree

```
Need new cluster registered with ArgoCD?           -> cluster-bootstrapping
Need new service deployed to existing clusters?    -> application-install
Need to fan one app definition across N clusters?  -> applicationset
Need images to roll forward automatically?         -> image-updater
```

## Gotchas

- **Generator order matters.** In a matrix, a child generator that uses parameters of the other child must be listed second. In a merge, the first child is the base, later children only change entries whose merge keys match, and unmatched entries are dropped.
- **Image Updater + git write-back requires a write credential.** With a read-only repo credential the images stay on the old version. The push error is only in the Image Updater logs.
- **Bootstrap cluster secrets must carry the labels your ApplicationSet generators select on.** A cluster registered without the expected label key/value is invisible to existing ApplicationSets — and there is no error, just zero apps.
- **`application-install` assumes one repository layout.** Its workflows expect `infra-team/` and `argo-cd-helm-values/` folders and a `TEMPLATE.yaml` that this skill does not include; cluster names are examples. If you're not in that environment, treat it as a reference pattern, not a runnable recipe.
- **Two template syntaxes.** With `goTemplate: true` parameters are written `{{ .name }}`, without it `{{name}}`. Copying an example between the two leaves the text unrendered or fails. `sync-wave` annotations do not order generated Applications; use `strategy.type: RollingSync`.
- **Removing entries deletes workloads.** When a generator stops producing an entry, its Application is deleted, and so are the resources if the Application has the resources finalizer. Set `applicationsSync: create-update` or `preserveResourcesOnDeletion: true` where that is not wanted.
