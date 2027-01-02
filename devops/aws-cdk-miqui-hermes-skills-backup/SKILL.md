---
name: aws-cdk
description: "Write, deploy and refactor stacks; fix drift and failures."
version: 1.1.2
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [aws, iac, cloudformation, typescript, python]
    related_skills: [cloud-architect, cdk-patterns, aws-cloudformation, aws-cdk-blocks]
---

# AWS CDK

## Overview

CDK construct authoring, deployment workflows, compliance, drift, importing resources, safe refactoring, and troubleshooting CDK CLI / CloudFormation errors. Adapted from `aws/agent-toolkit-for-aws` (see Provenance). Checked against CDK CLI 2.1152.0 and `aws-cdk-lib` 2.279.0.

## When to Use

- Authors, deploys, and troubleshoots AWS infrastructure using CDK with TypeScript or Python. Covers best practices, stack architecture, and construct patterns. Always use when writing CDK constructs, bootstrapping environments, running cdk deploy/synth/diff, fixing CDK or CloudFormation errors, planning stack structure, importing existing resources, resolving drift, or refactoring stacks without resource replacement. Not for raw CloudFormation, SAM, Terraform/Pulumi, or CI/CD beyond CDK Pipelines.
- Start with the most specific linked reference in this skill directory before broad web searching.
- Verify mutable AWS facts such as quotas, runtime versions, CLI behavior, and regional availability against current AWS documentation when precision matters.

## Critical Warnings

**Deadly embrace**: Removing a cross-stack reference deadlocks deployment (`Export ... cannot be deleted as it is in use by ...`). Preferred fix (`aws-cdk-lib` ≥ 2.258.0): weaken first with `CrossStackReferences.of($RESOURCE).produce(ReferenceStrength.BOTH)`, then `WEAK`, then remove (three deploys). Fallback: two-deploy `this.exportValue()`. See [troubleshooting-deployment](references/troubleshooting-deployment.md).

**Construct ID changes cause replacement**: Renaming/moving a construct changes its logical ID → CloudFormation replaces the resource (data loss for stateful resources). Always `cdk diff` before deploy. See [refactor-and-prevent-replacement](references/refactor-and-prevent-replacement.md).

**UPDATE_ROLLBACK_FAILED**: Stack is stuck. Fix with `cdk rollback $STACK` or `cdk rollback $STACK --orphan <LogicalId>`. A stack left failed by an express-mode deploy cannot be rolled back; roll forward. See [troubleshooting-deployment](references/troubleshooting-deployment.md).

**Hotswap and express mode are development-only**: `--hotswap` / `--hotswap-fallback` bypass CloudFormation and create drift; `--express` reports success before resources stabilize and disables automatic rollback by default. You MUST NOT use either in production. See [fast-deployments](references/fast-deployments.md).

**Non-empty S3 buckets persist after destroy**: You MUST set both `removalPolicy: DESTROY` and `autoDeleteObjects: true`. Versioned buckets are worse — delete markers persist even after apparent deletion.

## Common Workflows

| Task | Quick Command | Details |
|------|--------------|---------|
| Bootstrap | `cdk bootstrap aws://$ACCOUNT/$REGION` | [bootstrap-and-project-setup](references/bootstrap-and-project-setup.md) |
| New TS project | `cdk init app --language typescript` — use `tsx`, `eslint-plugin-awscdk` | [bootstrap-and-project-setup](references/bootstrap-and-project-setup.md) |
| New Python project | `cdk init app --language python` — pin deps, use virtualenv | [bootstrap-and-project-setup](references/bootstrap-and-project-setup.md) |
| Deploy | `cdk synth --strict` → `cdk diff` → `cdk deploy` | Always diff before deploy to production |
| Fast dev iteration (dev only) | `cdk deploy --hotswap-fallback`, `cdk watch`, `cdk deploy --express` | [fast-deployments](references/fast-deployments.md) |
| cdk-nag (3.x) | `Validations.of(app).addPlugins(new AwsSolutionsChecks(app))` | [compliance-and-drift](references/compliance-and-drift.md) |
| Drift | `cdk drift $STACK` (`--fail` in CI); fix with `cdk deploy $STACK --revert-drift` | [compliance-and-drift](references/compliance-and-drift.md) |
| Import resource | `cdk import` (`--resource-mapping` for CI), or `cdk deploy --import-existing-resources` | [import-and-migrate](references/import-and-migrate.md) |
| Refactor safely | `cdk refactor --unstable=refactor --dry-run`, then without `--dry-run` (it applies the move) | [refactor-and-prevent-replacement](references/refactor-and-prevent-replacement.md) |

## Fast Deployments — Hotswap vs Express (dev only)

Use `--hotswap` / `--hotswap-fallback` for the fastest loop on hotswappable resources when drift does not matter. Use `--express` (CLI ≥ 2.1129.0) when drift is unacceptable or the resources are not hotswappable. Recovery and IAM enforcement of the production ban: [fast-deployments](references/fast-deployments.md).

## Troubleshooting

| Error | Cause → Fix |
|-------|------------|
| **DeployFailed / DeploymentError** | CDK error isn't the root cause. `cdk deploy $STACK --verbose`, then `cdk --unstable=diagnose diagnose $STACK` (CLI ≥ 2.1120.0); else `aws cloudformation describe-events --stack-name $STACK --filters FailedEvents=true` and take the earliest failure by timestamp. [Details](references/troubleshooting-deployment.md) |
| **NoCredentials / ExpiredToken / AssumeRoleFailed** | `aws sts get-caller-identity` + `cdk doctor`. Expired SSO, missing `env`, missing `sts:AssumeRole`. [Details](references/troubleshooting-credentials.md) |
| **Asset errors** (CannotFindAsset, FailedToBundleAsset, AssetBuildFailed, AssetPublishFailed) | Path wrong, Docker not running, or bootstrap bucket perms. Use `path.join(__dirname, ...)`. [Details](references/troubleshooting-synth.md) |
| **AppRequired** | Add `"app": "npx tsx bin/my-app.ts"` to `cdk.json`. [Details](references/troubleshooting-synth.md) |
| **AnnotationErrors / ValidationFailed** | Fix the underlying issue; acknowledge a cdk-nag rule with `Validations.of(x).acknowledge({id, reason})` only as last resort. [Details](references/troubleshooting-synth.md) |
| **ConcurrentReadLock / ConcurrentWriteLock** | Wait for the other CLI process, or use `--output ./cdk.out.$BUILD_ID`; `rm -rf cdk.out` if none is running. [Details](references/troubleshooting-synth.md) |
| **BootstrapVersionValidation** | Re-bootstrap. Match `--qualifier` everywhere. [Details](references/troubleshooting-credentials.md) |
| **DependencyCycle** | Extract shared resource into third stack or use SSM for late-binding. [Details](references/troubleshooting-synth.md) |
| **UnresolvedAccount** | Set explicit `env: { account, region }` on stack. Commit `cdk.context.json`. [Details](references/troubleshooting-credentials.md) |
| **NoStacksMatched** | Select stacks by construct ID (2nd constructor arg), not CFN name. `cdk list` to find IDs. [Details](references/troubleshooting-synth.md) |
| **Cannot find module** (synth time) | Run `npx tsc --noEmit`, check `cdk.json` app path matches `tsconfig.json` `outDir`, delete stale `.js` files. Python: activate venv. [Details](references/troubleshooting-synth.md) |
| **V1 import paths / duplicate aws-cdk-lib** | V1 `@aws-cdk/*` imports, wrong `Construct` import, duplicate lib copies in monorepos. [Details](references/v1-to-v2-migration.md) |
| **Lambda Cannot find module** (runtime) | Wrong handler value, missing AWS SDK v3 migration, Python deps not bundled. [Details](references/troubleshooting-deployment.md) |
| **API Gateway multi-stage conflicts** | Set `deploy: false` on `RestApi`, create `Deployment` and `Stage` explicitly. [Details](references/troubleshooting-deployment.md) |
| **Change didn't deploy under `--hotswap`** | Non-hotswappable changes are skipped and only logged. Read the output; use `--hotswap-fallback`. [Details](references/fast-deployments.md) |
| **Failed `--express` deploy** | Fix the cause, then `cdk deploy $STACK --express --no-rollback`. Replacements need extra steps. [Details](references/fast-deployments.md) |
| **Drift on a dev stack** | Hotswap and `cdk watch` create it by design. `cdk deploy $STACK --revert-drift` moves live resources back to the template, but cannot see write-only properties such as Lambda code. [Details](references/fast-deployments.md) |

## Construct Patterns

Prefer L2. Use L1 with Mixins/Facades when L2 lacks a property. Escape hatches: `node.defaultChild` → `addPropertyOverride`. See [construct-patterns](references/construct-patterns.md).

## Additional Resources

- Search AWS documentation for "CDK Developer Guide", "CDK API Reference" and "CDK Pipelines" respectively

## Security Considerations

- OIDC for CI/CD credentials (no static keys)
- `--custom-permissions-boundary` on bootstrap (add `--apply-permissions-boundary-to-all-roles` to cover every bootstrap role)
- `grant*()` for inter-resource IAM
- `cdk-nag` + `--strict` in CI
- Stateful resources in own stack with `terminationProtection: true`
- Commit `cdk.context.json`

## Common Pitfalls

1. Treating upstream examples, versions, quotas, or region-specific behaviors as timeless facts without checking current AWS documentation.
2. Using a broad AWS approach when a more specific linked reference in this skill directory addresses the exact service or failure mode.
3. Applying this skill outside its AWS scope when an existing peer skill such as `cdk-patterns`, `terraform-infrastructure`, or `cloud-architect` is the better fit.
4. Using cdk-nag 2.x code (`Aspects.of(app).add(...)`, `NagSuppressions`) with cdk-nag 3.x.

## Verification Checklist

- [ ] The task matches this skill's AWS service or workflow scope
- [ ] The most relevant linked reference in this directory was reviewed first
- [ ] Time-sensitive AWS details were verified against current documentation when needed
- [ ] Any infrastructure or production-impacting change was validated before rollout

## Provenance

Upstream: `aws/agent-toolkit-for-aws`, path `skills/core-skills/aws-cdk`, commit `554ab0a7d67c5f12181c09873c1cf19afa3b270a` (2026-12-24), Apache-2.0. Imported 2026-12-25. SKILL.md and references are modified from upstream (verification corrections).
