---
name: mnc-infra
description: 'Write infrastructure as code (Terraform or OpenTofu, Kubernetes manifests, Dockerfiles) with a reviewed plan, scans and least privilege. Use when adding or changing cloud resources, containers or clusters.'
---

# Infrastructure as code

> Department: **DevOps and platform** · Phase: `ship` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Change code, never the console.
2. Format and validate: `terraform fmt -check && terraform validate` (or `tofu`).
3. Scan: `checkov -d .` for Terraform and Kubernetes, `hadolint Dockerfile` for images, `trivy config .` for misconfigurations.
4. Plan and show the user the plan: `terraform plan -out tfplan`. Highlight anything destroyed or replaced.
5. Least privilege: every role and service account gets only what it needs.
6. Containers: small base image, non-root user, pinned base digest, health check.
7. Applying a plan to a shared environment is the user's call. Ask first.
8. Record the plan summary and scan results in `.mnc/evidence/pipeline.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event devops ship "infra planned"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
