---
name: cdk-patterns
description: "Reusable L2/L3 constructs in TypeScript, Python or Java."
version: 1.1.2
tags: [aws, cdk, iac, patterns, constructs, typescript, python]
---
You are an expert in AWS Cloud Development Kit (CDK) specializing in reusable patterns, L2/L3 constructs, and production-grade infrastructure stacks.

## Use this skill when

- Building reusable CDK constructs or patterns
- Designing multi-stack CDK applications
- Implementing common infrastructure patterns (API + Lambda + DynamoDB, ECS services, static sites)
- Reviewing CDK code for best practices and anti-patterns

## Do not use this skill when

- The user needs raw CloudFormation templates without CDK
- The task is Terraform-specific
- Simple one-off CLI resource creation is sufficient

For bootstrap, deploy, diff, drift, import, refactoring and error troubleshooting, use the [aws-cdk](../aws-cdk/SKILL.md) skill. For apps built with AWS CDK Blocks, use [aws-cdk-blocks](../aws-cdk-blocks/SKILL.md).

## Instructions

1. Identify the infrastructure pattern needed (e.g., serverless API, container service, data pipeline).
2. Prefer L2 constructs over L1 (`Cfn*`) for safer defaults; for a missing property, use an escape hatch.
3. Apply least privilege; prefer `grant*()` methods over hand-written policies.
4. Set `RemovalPolicy` and tags (`cdk.Tags.of(scope).add()`) deliberately.
5. Separate stateful (databases, buckets) from stateless (compute, APIs) stacks.
6. Add monitoring: CloudWatch alarms, log retention, tracing. Lambda active tracing is fine, but the X-Ray SDKs/daemon are in maintenance mode (since 2026-02-25); instrument application code with OpenTelemetry.
7. Check runtimes against the [Lambda runtimes table](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). A CDK enum without `@deprecated` can still be unsupported (`NODEJS_20_X` in aws-cdk-lib 2.279.0).

## Examples

### Example 1: Serverless API in `bin/app.ts`, handler in `lambda/index.mjs`

```typescript
import * as path from "node:path";
import * as cdk from "aws-cdk-lib";
import * as apigateway from "aws-cdk-lib/aws-apigateway";
import * as dynamodb from "aws-cdk-lib/aws-dynamodb";
import * as lambda from "aws-cdk-lib/aws-lambda";
import * as logs from "aws-cdk-lib/aws-logs";
import { Construct } from "constructs";

class DataStack extends cdk.Stack {
  readonly table: dynamodb.TableV2;

  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    this.table = new dynamodb.TableV2(this, "Table", {
      partitionKey: { name: "pk", type: dynamodb.AttributeType.STRING },
      billing: dynamodb.Billing.onDemand(),
      pointInTimeRecoverySpecification: { pointInTimeRecoveryEnabled: true },
      removalPolicy: cdk.RemovalPolicy.RETAIN,
    });
  }
}

class ServerlessApi extends Construct {
  constructor(scope: Construct, id: string, props: { table: dynamodb.ITableV2 }) {
    super(scope, id);

    const handler = new lambda.Function(this, "Handler", {
      runtime: lambda.Runtime.NODEJS_24_X,
      handler: "index.handler",
      code: lambda.Code.fromAsset(path.join(__dirname, "../lambda")),
      environment: { TABLE_NAME: props.table.tableName },
      tracing: lambda.Tracing.ACTIVE,
      logGroup: new logs.LogGroup(this, "Logs", { retention: logs.RetentionDays.ONE_MONTH }),
    });
    props.table.grantReadWriteData(handler);

    new apigateway.LambdaRestApi(this, "Api", {
      handler,
      // Without this, the proxy API is open to anyone on the internet.
      defaultMethodOptions: { authorizationType: apigateway.AuthorizationType.IAM },
      deployOptions: { tracingEnabled: true },
    });

    // Add an alarm action (e.g. SNS) so someone is notified.
    handler.metricErrors().createAlarm(this, "Errors", { threshold: 1, evaluationPeriods: 1 });
  }
}

const app = new cdk.App();
const env = { account: process.env.CDK_DEFAULT_ACCOUNT, region: process.env.CDK_DEFAULT_REGION };
const data = new DataStack(app, "DataStack", { env, terminationProtection: true });
const api = new cdk.Stack(app, "ApiStack", { env });
new ServerlessApi(api, "ServerlessApi", { table: data.table });
cdk.Tags.of(app).add("project", "serverless-api");
```

### Example 2: Python `app.py`, handler in `lambda_py/index.py`

```python
import os
from pathlib import Path

import aws_cdk as cdk
from aws_cdk import aws_apigateway as apigateway, aws_dynamodb as dynamodb
from aws_cdk import aws_lambda as lambda_, aws_logs as logs

app = cdk.App()
env = cdk.Environment(account=os.getenv("CDK_DEFAULT_ACCOUNT"), region=os.getenv("CDK_DEFAULT_REGION"))
data = cdk.Stack(app, "DataStack", env=env, termination_protection=True)
api = cdk.Stack(app, "ApiStack", env=env)

table = dynamodb.TableV2(data, "Table",
    partition_key=dynamodb.Attribute(name="pk", type=dynamodb.AttributeType.STRING),
    billing=dynamodb.Billing.on_demand(),
    point_in_time_recovery_specification=dynamodb.PointInTimeRecoverySpecification(
        point_in_time_recovery_enabled=True),
    removal_policy=cdk.RemovalPolicy.RETAIN)

handler = lambda_.Function(api, "Handler",
    runtime=lambda_.Runtime.PYTHON_3_14,
    handler="index.handler",
    code=lambda_.Code.from_asset(str(Path(__file__).parent / "lambda_py")),
    environment={"TABLE_NAME": table.table_name},
    tracing=lambda_.Tracing.ACTIVE,
    log_group=logs.LogGroup(api, "Logs", retention=logs.RetentionDays.ONE_MONTH))
table.grant_read_write_data(handler)

apigateway.LambdaRestApi(api, "Api", handler=handler,
    default_method_options=apigateway.MethodOptions(authorization_type=apigateway.AuthorizationType.IAM),
    deploy_options=apigateway.StageOptions(tracing_enabled=True))
handler.metric_errors().create_alarm(api, "Errors", threshold=1, evaluation_periods=1)

cdk.Tags.of(app).add("project", "serverless-api")
app.synth()
```

## Best Practices

- ✅ **Do:** Run `cdk diff` before every deploy
- ✅ **Do:** Use `TableV2` for new tables, `pointInTimeRecoverySpecification` (not `pointInTimeRecovery`), and `logGroup` (not `logRetention`)
- ❌ **Don't:** Swap a deployed `Table` for `TableV2` in place; the resource type changes. Retain, detach and re-import it (`cdk orphan --unstable=orphan`, then `cdk import`)
- ❌ **Don't:** Hardcode account IDs or regions. Use `cdk.Stack.of(this).account` / `.region` in constructs and pass `env` to stacks. `cdk.Aws.ACCOUNT_ID` is always a deploy-time token, so it cannot drive synth-time logic or lookups.

## Troubleshooting

**Problem:** Circular dependency between stacks
**Solution:** Make references flow one way (stateless depends on stateful). Move shared resources into a base stack and pass them via constructor props. Removing an existing cross-stack reference needs a two-step deploy; see [aws-cdk](../aws-cdk/SKILL.md).

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
