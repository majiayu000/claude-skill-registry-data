---
name: using-aws
description: "When the user wants to inspect AWS spend, CloudWatch logs or metrics, or audit EC2, ECS, Lambda, RDS, or S3 resources, read this before your first AWS step."
requires_tools: [SearchAppActions, RunAppAction]
---

# AWS

Use `SearchAppActions` with `app="aws"` for exact input schemas and `RunAppAction` against the user's connected AWS account. Never ask for an AWS Access Key ID, Secret Access Key, or Session Token in chat.

## Common workflows

1. **AWS cost analysis:**
   - Call `get_cost_and_usage` with `start_date` and `end_date` (`YYYY-MM-DD`, end exclusive), `granularity` (`DAILY` or `MONTHLY`), and optional `group_by` (such as `SERVICE`, `REGION`, `INSTANCE_TYPE`, or `LINKED_ACCOUNT`).
   - Cost Explorer always queries `us-east-1` automatically regardless of the connection's default region.
2. **CloudWatch log triage and metrics:**
   - Call `describe_log_groups` with a `prefix` (for example `/aws/lambda/` or `/ecs/`) to find the exact log group name.
   - Call `filter_log_events` with `log_group_name`, an optional `filter_pattern` (for example `ERROR`), and bounded `start_time_ms`/`end_time_ms` and `limit`.
   - Call `get_metric_statistics` with `namespace` (such as `AWS/EC2`, `AWS/Lambda`, `AWS/RDS`), `metric_name`, ISO-8601 `start_time` and `end_time`, `period` (multiple of 60), `statistics`, and optional `dimensions`.
3. **Read-only infrastructure audits:**
   - Verify the connected account and IAM principal with `get_caller_identity`.
   - Inspect compute, storage, and database inventory with `describe_ec2_instances`, `list_ecs_clusters`, `list_lambda_functions`, `describe_rds_instances`, and `list_s3_buckets`.
   - Regional actions default to the connection's configured AWS region and accept an optional commercial `region` override when inspecting another region.

## Boundaries

- AWS access is strictly read-only (`get_caller_identity`, `list_s3_buckets`, `describe_ec2_instances`, `list_ecs_clusters`, `list_lambda_functions`, `describe_rds_instances`, `describe_log_groups`, `filter_log_events`, `get_metric_statistics`, `get_cost_and_usage`).
- Never attempt to stop, reboot, modify, scale, or delete AWS resources, or change IAM policies; instead report findings and recommend the exact change for the user's ops owner.
