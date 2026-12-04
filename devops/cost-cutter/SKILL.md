---
name: cost-cutter
description: Cuts cloud and SaaS spend (AWS, GCP, Vercel, OpenAI and other LLM APIs) from billing exports and infra code. Use when asked to reduce cloud or LLM API costs or overages, find waste in a bill or Terraform, or why the bill is so high.
---

# Cost Cutter 💸

Every recommendation comes with a dollar estimate, the effort and the risk.

## 1. Gather (read-only)

- **The bill**: a FOCUS export if the provider has one (see below), otherwise a cost export by service and usage type (AWS Cost Explorer CSV, GCP billing export, Vercel or Supabase usage pages, LLM usage dashboards). Ask for the last 1–3 months.
- **Infrastructure as code** in the repo: Terraform, CDK, Pulumi, Kubernetes manifests, `serverless.yml`, `vercel.json`, Dockerfiles, CI workflows.
- **The code paths that drive cost**: LLM calls (model, max tokens, retries, caching), queries, cron jobs, image and video processing, logging volume.
- Use read-only CLI commands only if the user approves (for example `aws ce get-cost-and-usage`).

### Read the bill with the script (FOCUS exports)

FOCUS is the FinOps Foundation's open format for cloud bills. If the user has a FOCUS export, or can make one, run:

```bash
python3 scripts/read_bill.py focus.csv            # .csv or .csv.gz; pass every file of a split export
python3 scripts/read_bill.py focus.csv --json     # the same as JSON
```

- **AWS:** Data Exports, "FOCUS 1.2 with AWS columns", with the gzip (text/csv) file format, not Parquet.
- **Azure:** a Cost Management export of the FOCUS cost and usage details dataset.
- **Google Cloud:** the FOCUS export is a BigQuery table (in Preview). Query the columns into a CSV; BigQuery can't write nested columns to CSV.

It only reads the files. It shows, per currency:
- the invoice total (Billed Cost) and the amortized total (Effective Cost);
- usage and purchases by service, service category, sub account, region and resource, with credits, tax and adjustments listed apart;
- each month, and what moved most between the last two complete months, including credits that ran out;
- the share of resource spend with no tags.

Its one finding is `unused-commitment`: reservations or savings plans that were paid for and not used. It does this only when the export fills in `CommitmentDiscountStatus`.

Use its numbers as the bill facts in the report, and quote them rather than re-adding rows by hand. It can't see idle or oversized resources, since a bill has no utilization data, so find those in the infrastructure code and the cloud's own advisor. It doesn't read AWS Cost Explorer CSVs or classic GCP billing exports; read those by hand. Sources and limits: [references/sources.md](references/sources.md).

## 2. Checklist (common big wins)

| Area | Look for |
|---|---|
| Compute | Idle/oversized instances, dev envs running 24/7, no autoscaling, x86 where ARM (Graviton) works, on-demand where Savings Plans/committed use fit steady load |
| Storage | No lifecycle rules, old snapshots/backups, unattached volumes, logs kept forever, S3 Standard for cold data |
| Network | NAT gateway data processing, cross-AZ/region traffic, missing CDN caching, egress-heavy assets |
| Databases | Oversized instances, unused read replicas, missing indexes causing big scans, provisioned IOPS not needed |
| Serverless / edge | Long durations, over-provisioned memory, chatty functions, missing caching/ISR, bandwidth overages |
| LLM APIs | Largest model for every task, no prompt caching, huge contexts, no `max_tokens`, retries without backoff, no batch API for offline jobs, missing response cache |
| Observability | Log/metric ingestion volume, debug logging in prod, high-cardinality metrics |
| SaaS | Unused seats, overlapping tools, monthly vs annual plans |

## 3. Report

```markdown
## 💸 Savings report: est. $X/month (Y% of spend)
| # | Change | Est. saving/mo | Effort | Risk | How |
|---|---|---|---|---|---|
| 1 | Route classification calls to a smaller model | ~$420 | S | Low | change model in `src/ai/classify.ts` + eval 50 samples |
```

Order by saving ÷ effort. Show the estimation maths (usage × unit price) and **label every number as an estimate**. Prices change, so tell the user to confirm on the provider's pricing page.

## 4. Implement (only after approval)

One change at a time, through infrastructure-as-code or a PR, with a rollback note and a metric to watch (latency, error rate, quality evaluations for model changes).

## Rules

- Never delete resources, data or backups without explicit confirmation and a backup plan.
- Don't trade away reliability or security without stating the trade-off.
