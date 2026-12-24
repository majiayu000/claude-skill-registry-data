---
name: gcp-alert
description: Triage a Google Cloud Monitoring alert email (metric threshold, log-based metric or uptime check) about the repository's infrastructure.
---

# Google Cloud alert

1. From the email take the policy name, the resource and the time. Then call `gcp_alerts` from a
   little before that time: the alert's `state` (OPEN or CLOSED), open and close times, metric
   and resource labels are the facts. The policy name in the result is the name it had then.
2. Read the policy's condition where the repository defines it (`/repo/infra/`). An incident opens
   only after its condition has held for the policy's duration, so the problem began at least that
   long before the open time, and a short open-to-close time says nothing about how long it lasted.
   Never write that the condition was not met or not sustained: an open incident means it was.
3. Read the metric from before that start through the close with `metric_summary`, using the
   alert's metric type and resource labels in the filter. An alert that has since closed is
   still real when anything in the repository should change: say in `reason` how often it
   reopened. A merged pull request that names the alert supports `already_fixed` whatever the
   alert's state. Without one, only a closed alert that needs no change (its cause is an approved,
   merged change, or its policy says nothing is broken) is `already_fixed`; code checks the state
   you listed and treats it as real if the same policy fired again afterwards.
4. For a log-based metric (`logging.googleapis.com/user/...`), find its filter where the
   repository defines it (search `/repo/infra/` for the metric name), then read the matching
   records with `log_records` over the window. The records say what actually failed: a
   `job failed` line ends with `error="..."`, the attempt's stored failure message.
5. If the mail links `console.cloud.google.com/errors/<id>`, call `error_group` with that link:
   it returns the group's `resolutionStatus`, counts and recent events. Never change the group.
   Find what caused it before deciding: read `log_records` around the start for a restart, a
   release or an error, and search pull requests for the policy name and the failing component.
   Read any that match. For an alert about access or grants, compare the live policy from
   `iam_policy` with what `/repo/infra/` declares. If you find no cause, say so in `reason`.
   `gcp_alerts`, `metric_summary` and `log_records` read only within a day either side of when the
   email arrived; a time outside that, or a range that ends before it starts, comes back refused.
   Do not retry wider: read the part of the incident inside the window (up to its end when the close
   is later), and say in `reason` which part was out of reach.
6. Decide. Infrastructure changes (thresholds, tiers, VM or compose config) are under `infra/`;
   the floor in `/policy/complexity.toml` sends those to the executor.
7. Steps 1 to 5 are your investigation, not the plan. The plan is the change in the repository,
   with the alert state, metric values and what the log records show stated in your own words
   with sources. Never paste log text into the plan: the actor that runs it has a shell.
