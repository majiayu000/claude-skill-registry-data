---
name: rolling-node-change
description: Change cluster nodes one at a time without losing the cluster. Covers a Talos OS upgrade, a Kubernetes or kubelet bump, a schematic change, or a reboot of a host that carries nodes.
disable-model-invocation: true
---

# Rolling node change

How to change nodes one at a time without losing the cluster: a Talos OS upgrade, a Kubernetes or kubelet bump, a
schematic change, or a reboot of a host that carries nodes (Proxmox, the MacBook Pro, the Mac Studio). Only Jake
invokes it, with `/rolling-node-change`; it is not scheduled. This file is written to Claude as instructions and is also
the human runbook. Node-type specifics live in [`../../../talos/README.md`](../../../talos/README.md), linked below;
don't copy them here.

## Before anything else: be on main

First: check that `/Users/jakerobb/dev/homelab` is on `main`, with a clean working tree, and up to date with
`origin/main`. Run `git -C /Users/jakerobb/dev/homelab fetch origin main`, then `git -C /Users/jakerobb/dev/homelab
status -sb`: its first line must be exactly `## main...origin/main`, with no `[ahead …]` or `[behind …]`, and nothing
after it. If any of that isn't true, stop: tell Jake what you found, and do nothing else. This skill runs as it is in
the checkout, so it has to be the merged version.

Run `kubectl`/`talosctl` on the jump box (`ssh jakerobb@rpi5-1.lan`). Cluster state changes (drain, patch, upgrade) are
what the user asked for when they invoke this skill, but confirm the target version and node order first, and stop on
any unexpected result instead of pressing on.

## Before touching anything

1. Every node `Ready` (`kubectl get nodes`), no unexpected firing alerts, no Argo app OutOfSync or Degraded.
2. Control-plane work: take an etcd snapshot first (`~/bin/etcd-snapshot-backup.sh`). Never take two control planes
   down at once; quorum is 2 of 3.
3. MacBook Pro worker involved: check host disk first (`ssh jakerobb@192.168.102.9 df -h /`). A full host disk has
   frozen the VM before (see [`../../../docs/utm-talos-worker.md`](../../../docs/utm-talos-worker.md)).
4. Pick the order: **control planes first**, strictly one at a time, then workers. The API server must be at least as
   new as the kubelets and a lost control plane costs only redundancy, where a lost worker costs capacity. While a
   control plane is down there is no etcd fault tolerance left (2 of 3 is quorum), so don't touch anything else that
   could take a second one down.
5. Talos OS upgrade: run `talos/tools/upgrade/check-esp.sh <ip>` against every node you'll upgrade (all must pass) and
   stop if any fails. Upgrade nodes with `talos/tools/upgrade/upgrade-node.sh`, one at a time, and stop at the first
   non-zero exit: it only prints `ALLDONE` once the node reports the target version, a fresh boot, `Ready` and its
   extensions.

## Change types

**Kubernetes version (whole cluster).** `talosctl upgrade-k8s --to <version>` from the jump box. It rewrites the live
nodes, not the machine-config files on disk, so afterwards bump `machine.kubelet.image` (and any other pinned version)
in `~/talos/homelab/controlplane.yaml` (its kubelet and the three control-plane component images), `worker.yaml`,
`worker-3.yaml` and `worker-studio-full.yaml`, keeping dated `.bak-` copies, and run
`talosctl validate --config <file> --mode metal`. In this repo, bump `KUBE_VERSION` in
[`scripts/ci/render-manifests.py`](../../../scripts/ci/render-manifests.py) by PR, so CI keeps rendering charts for the
version the cluster runs.

**Kubernetes version, last step: update `kubectl` on the jump box.** It's a hand-installed binary in `/usr/local/bin`
(no apt package), so nothing else keeps it current; it was three patches behind the cluster on 2026-12-16. Once
`upgrade-k8s` is done, match it to the server version. The jump box is arm64:
```bash
V=$(kubectl version -o json | jq -r .serverVersion.gitVersion)   # or the target, e.g. v1.37.4
cd "$(mktemp -d)" && B=https://dl.k8s.io/release/$V/bin/linux/arm64 \
  && curl -fsSLO $B/kubectl && curl -fsSLO $B/kubectl.sha256 \
  && echo "$(cat kubectl.sha256)  kubectl" | sha256sum -c - \
  && sudo install -m 0755 kubectl /usr/local/bin/kubectl && kubectl version
```
`kubectl version` should show the same Client and Server versions.

**Kubelet on one node.** Cordon, drain (`kubectl drain <node> --ignore-daemonsets --delete-emptydir-data`), then patch
with a strategic-merge file (`machine: {kubelet: {image: ghcr.io/siderolabs/kubelet:<version>}}`) using
`talosctl -n <ip> patch machineconfig --mode=no-reboot -p @file.yaml`. JSON6902 patches are rejected on these
multi-document configs. Wait for the node to report the new `kubeletVersion` and `Ready`, then uncordon.

**Talos OS upgrade, first step: update `talosctl` on the jump box.** `talosctl` ships in the same GitHub release as
Talos, with the same version tag, so match it to the target before upgrading any node. The jump box is arm64:
```bash
V=v1.15.0   # the target Talos version
cd "$(mktemp -d)" && B=https://github.com/siderolabs/talos/releases/download/$V \
  && curl -fsSLO $B/talosctl-linux-arm64 && curl -fsSLO $B/sha256sum.txt \
  && grep ' talosctl-linux-arm64$' sha256sum.txt | sha256sum -c - \
  && sudo install -m 0755 talosctl-linux-arm64 /usr/local/bin/talosctl && talosctl version --client --short
```

**Talos OS upgrade, first check the fork.** Keep every node on the same Talos version. The Pi nodes (control planes and
`talos-worker-3`) need a build from the `yama6a/talos-raspberry-pi5` fork for the target version:
`gh api repos/yama6a/talos-raspberry-pi5/tags --jq '.[0:3][].name'`. If there is no tag for the target yet, don't upgrade any node;
wait for it. Only deliberately split versions if there is a specific reason (a fix needed on the workers now), say so, and never
across a minor version (`1.14.x` to `1.15.x`): that needs the whole cluster moved in one pass, and a separate plan.
The first request for a new version of a schematic makes Image Factory build the installer, taking ~45s, so a manifest `curl` looks
hung once. Pre-warm both schematics with one `curl` each before draining anything.

**Talos OS upgrade, workers.** Drain, then `talosctl -n <ip> upgrade --image factory.talos.dev/installer/<schematic>:<version>`.
Use the node's own schematic (the standard one on worker-1/3 and worker-studio, the `tsc=reliable` one on worker-mbp). `upgrade-node.sh` applies `--wait --timeout 15m`, then uncordons the node. (`talosctl` 1.15 prints `node uncordoned`, but leaves a node you cordoned yourself cordoned, so uncordon by hand if you don't use the script.) Afterwards patch
`.machine.install.image` to the same value (no reboot). Retry the patch if it gets "connection refused": `talosd` can still be restarting just after the wait returns, and the failure is easy to miss, so re-read `get machineconfig` to confirm. A
"server version is older than client version" warning on not-yet-upgraded nodes is expected after the `talosctl` update.

**Talos OS upgrade, order.** Take `talos-worker-3` first, before the control planes: it's the same Pi 5 hardware, so it
shows whether a new fork build boots without costing an etcd member. (Its ESP preflight always fails, so it can't use
`upgrade-node.sh`; see [`../../../talos/README.md`](../../../talos/README.md#additional-worker-talos-worker-3-added-2026-10-06).)

**Talos OS upgrade, Pi control planes.** Never use the fork's plain tag: the combined-image recipe and U-Boot patch in
[`../../../talos/README.md`](../../../talos/README.md#full-sequence-per-node) is required until upstream carries the fix. Do not
patch `.machine.install.image` on these nodes (explained in that README).

**Talos OS upgrade, `talos-worker-studio`.** Pass `-- --reboot-mode powercycle` to `upgrade-node.sh` so the guest skips
kexec (the node also sets `kernel.kexec_load_disabled`, so any reboot skips it; kexec hangs under HVF). The VM runs with
QEMU `-no-reboot`, so the guest's reset makes QEMU exit and launchd starts it fresh, a ~40 s cold boot. Before the
first upgrade after changing `run-vm.sh`, re-run `scripts/studio-worker/install.sh` on the Studio and test with a plain
`talosctl reboot` (drain first). If QEMU hangs anyway, run `sudo -n /usr/local/sbin/talos-vm-kick` on the Studio (see
[`../../../docs/studio-worker-and-ram-upgrade.md`](../../../docs/studio-worker-and-ram-upgrade.md#restarting-a-wedged-vm)).

**Host reboot (Proxmox, MBP, Mac Studio).** Drain the nodes it carries first; afterwards check for silently read-only iSCSI volumes
(see [`../../../docs/troubleshooting.md`](../../../docs/troubleshooting.md)). The Studio runs FileVault: an Apple-menu Restart
needs nothing more, but a shutdown or power loss waits at the unlock screen until someone SSHes in with the account
password, and the node only rejoins after that (see
[`../../../docs/studio-worker-and-ram-upgrade.md`](../../../docs/studio-worker-and-ram-upgrade.md#rebooting-the-studio)).

## Verify each node before starting the next

- `talosctl -n <ip> version` shows the new version, and `uptime` shows a fresh boot if one was expected. A responding
  API is not proof of a reboot.
- `talosctl -n <ip> get extensions` still lists `iscsi-tools` and `util-linux-tools`.
- `kubectl get nodes`: the node is `Ready` at the expected kubelet version. Control planes: `talosctl etcd status`
  shows all members healthy.
- A pod with an iSCSI volume on the node mounts and can write (ClickHouse's image has `sh`; Prometheus's doesn't). Prometheus and SigNoz's ClickHouse can take several
  minutes to reattach after a reboot.
- An external `curl` of an ingress or LoadBalancer IP works. Cilium has failed silently before while reporting
  Healthy.
- Control planes: Prometheus scrapes the node's scheduler and controller-manager again. Run
  `up{job=~"kube-scheduler|kube-controller-manager"}` in Prometheus; each control plane should have a series with value 1.
  Prometheus's pod discovery can keep a rebooted node's new mirror pods at `phase=Failed`. It then drops those targets
  without logging anything, and `KubeSchedulerDown`/`KubeControllerManagerDown` fire 15 minutes later. This happened after all three control
  planes rebooted together on 2026-12-06. The fix is to restart Prometheus:
  `kubectl -n monitoring delete pod prometheus-kube-prometheus-stack-prometheus-0`.
- Expect brief pod churn. A `cilium-operator` standby replica may crash-loop once; delete the pod if it doesn't recover.

## Finish

1. Uncordon every cordoned node.
2. Rebalance: `kubectl create job -n descheduler --from=cronjob/descheduler descheduler-manual-$(date +%s)` and read its
   logs. Each run evicts at most 5 pods, so repeat until the workers are roughly level, then delete the manual Jobs.
3. Confirm only `Watchdog` is firing and every pod is Running or Completed.
4. Update the version facts in `talos/README.md`'s "Current state" section, and anything else that states the old
   version. Describe what is true now, not the history; git has the history.
5. Report: what changed, which nodes, anything that needed a retry, and which manual follow-ups remain.
