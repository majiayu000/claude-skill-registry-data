---
name: kb-cloud-container
description: "Cloud/container: runc, cgroup escape, Docker API, Redis, Nacos, vCenter, ESXi"
metadata:
  tags: "runc, cgroup, docker, redis, postgresql, nacos, nexus, vcenter, grafana, veeam, esxi"
  category: "exploit"
---

# Cloud / Container / Middleware (14 entries)
> Entries are compiled from public sources (see "References" at the end); `exploitation steps` are unverified hypotheses. Verify against the target version before reporting and set `verified` to true.

The criterion is always "**can this service be reached directly**". The three most common findings on gambling/score sites: `bucket` publicly listable (ID photos, deposit receipts), `3306/27017` weak credentials exposed, `Redis` running wide open. These are worth more than any CVE.

## Entries

| File | Vulnerability | Severity | Entry point |
|---|---|---|---|
| [cve-2019-7238-nexus-rce.md](references/cve-2019-7238-nexus-rce.md) | Nexus Repository unauthenticated RCE (CVE-2019-7238) | critical | EL injection via POST /service/extdirect |
| [cve-2019-9193-postgres.md](references/cve-2019-9193-postgres.md) | PostgreSQL COPY PROGRAM command execution (CVE-2019-9193) | high | COPY ... TO PROGRAM |
| [cve-2021-21972-vcenter-upload.md](references/cve-2021-21972-vcenter-upload.md) | vCenter Server unauthenticated file upload → RCE (vROPS plugin) | critical | POST /ui/vropspluginui/rest/services/uploadova |
| [cve-2021-29441-nacos.md](references/cve-2021-29441-nacos.md) | Nacos authentication bypass (User-Agent whitelist) | critical | - |
| [cve-2021-43798-grafana-file-read.md](references/cve-2021-43798-grafana-file-read.md) | Grafana plugin path traversal arbitrary file read (CVE-2021-43798) | high | /public/plugins/<plugin>/../../../../etc/passwd |
| [cve-2022-0492-cgroup-release-agent.md](references/cve-2022-0492-cgroup-release-agent.md) | cgroups release_agent container escape | high | Mount cgroup v1 and write release_agent |
| [cve-2022-22954-workspace-one-ssti.md](references/cve-2022-22954-workspace-one-ssti.md) | VMware Workspace ONE Access template injection RCE | critical | /catalog-portal/ui/oauth/verify?deviceUdid= |
| [cve-2023-27532-veeam-credential-dump.md](references/cve-2023-27532-veeam-credential-dump.md) | Veeam Backup credential disclosure (CVE-2023-27532) | high | Port 9401 Backup Service returns configuration DB credentials |
| [cve-2024-21626-runc-leaky-vessels.md](references/cve-2024-21626-runc-leaky-vessels.md) | runc file descriptor leak escape (Leaky Vessels) | critical | WORKDIR /proc/self/fd/N to obtain host fd |
| [cve-2024-37085-esxi-auth-bypass.md](references/cve-2024-37085-esxi-auth-bypass.md) | VMware ESXi authentication bypass → hypervisor compromise (CVE-2024-37085) | critical | Create an "ESX Admins" group in AD → automatically gains ESXi admin rights |
| [cve-2024-40711-veeam-rce.md](references/cve-2024-40711-veeam-rce.md) | Veeam Backup unauthenticated RCE (CVE-2024-40711) | critical | Port 9419 console credential deserialization |
| [docker-api-2375.md](references/docker-api-2375.md) | Docker Remote API unauthenticated (direct host takeover) | critical | - |
| [mongodb-unauth.md](references/mongodb-unauth.md) | MongoDB unauthenticated access (direct database dump) | critical | mongod without auth, exposed externally |
| [redis-unauth.md](references/redis-unauth.md) | Redis unauthenticated (file write / module load / master-slave replication) | critical | - |

## How to use this page

- Start from **frontend assets**: image domains in JS, `ossUrl` in `config.js`, `?Expires=` signatures in download links → derive bucket names.
- For object storage, only enumerate and take 1 object as evidence; for DB, only run `select 1` and grab one sample row — don't dump the database.
- After getting the DB, prioritize the four tables "members/orders/withdrawals/agents" — that's where all the value of these targets lies.
