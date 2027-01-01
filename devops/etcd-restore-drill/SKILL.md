---
name: etcd-restore-drill
description: The quarterly etcd disaster-recovery drill. Wipes and restores production etcd on all three control planes. Destructive.
disable-model-invocation: true
---

# etcd restore drill

The quarterly etcd restore drill. The `quarterly-etcd-restore-drill` scheduled task on the Mac Studio runs it on the
first Saturday of March, June, September and December: the task's prompt holds only that timing check, then reads this
file from `origin/main`. (Only Jake can invoke this skill, with `/etcd-restore-drill`, so the task reads the file
instead.) Edit the drill here, via PR. The runbook it follows is the "Restore" section of
[`../../../docs/etcd-backup.md`](../../../docs/etcd-backup.md#restore). The text below is the prompt, addressed to Claude.

## Before anything else: be on main

If Jake invoked this by hand (with `/etcd-restore-drill`, not from the scheduled task): check that
`/Users/jakerobb/dev/homelab` is on `main`, with a clean working tree, and up to date with `origin/main`. Run `git -C
/Users/jakerobb/dev/homelab fetch origin main`, then `git -C /Users/jakerobb/dev/homelab status -sb`: its first line
must be exactly `## main...origin/main`, with no `[ahead …]` or `[behind …]`, and nothing after it. If any of that isn't
true, stop: tell Jake what you found, and do nothing else. This skill runs as it is in the checkout, so it has to be the
merged version.

A scheduled run skips this check: it read this file from `origin/main`, and step 1 puts the checkout on `main`.

You are running the quarterly etcd disaster-recovery drill for Jake's homelab Kubernetes cluster (Talos, 3-node Raspberry Pi5 control plane plus several workers). This is a genuinely destructive test against PRODUCTION infrastructure, running fully unattended. Follow this procedure precisely — do not improvise, and abort with a clear failure report at any checkpoint that looks abnormal rather than trying to creatively work around it. Do not commit or push anything to git.

The scheduled task has already checked that this is the intended firing window before handing you these instructions. If you were invoked by hand instead, confirm with Jake before step 4.

## 1. Check out main and read the runbook

The ~/dev/homelab checkout on this Mac (`/Users/jakerobb/dev/homelab`) may be on another branch with work in progress. Put it on an up-to-date `main`, setting aside anything in the way, and note what you did so step 7 can put it back exactly. Shell variables don't survive between commands, so write the original branch and whether you stashed into this session's notes as you go.

1. Record the current branch: `git -C /Users/jakerobb/dev/homelab symbolic-ref --short -q HEAD` (if that prints nothing, HEAD is detached: record `git rev-parse HEAD` instead).
2. If `git -C /Users/jakerobb/dev/homelab status --porcelain` prints anything, stash it, untracked files included: `git -C /Users/jakerobb/dev/homelab stash push --include-untracked -m "etcd-restore-drill autostash"`. Then confirm `git stash list` shows that message at `stash@{0}` and `status --porcelain` is now empty. If it printed nothing, record that there was no stash.
3. `git -C /Users/jakerobb/dev/homelab switch main`, then `git -C /Users/jakerobb/dev/homelab pull --ff-only`.

If any of these fails (stash refused, switch refused, pull not a fast-forward), do nothing destructive: go to step 7 to put back whatever you changed, then step 8 with subject "Quarterly k8s restore failed" and a body saying the drill didn't start and why.

Then read the "Restore" section of `docs/etcd-backup.md` in that checkout — that's the authoritative, tested runbook (confirmed working live 2026-09-21). Follow it. The summary below restates the key steps and safety rules for convenience, but the doc is the source of truth if anything here seems to conflict with it.

## 2. Pre-flight health check

SSH to jakerobb@rpi5-1.lan (key auth already set up, no need to ask — this is the Talos jump box holding talosctl, the talosconfig, and cluster secrets). Check:
- `talosctl --talosconfig ~/talos/homelab/talosconfig -e 192.168.102.11,192.168.102.12,192.168.102.13 -n 192.168.102.11 etcd status` and `etcd members` — expect 3/3 healthy members.
- `kubectl get nodes` — expect every node Ready (as of 2026-12-08: talos-cp-1/2/3, talos-worker-1, talos-worker-3, talos-worker-mbp, talos-worker-studio). Record the node names; step 6 compares against them.

If the cluster is NOT already healthy, STOP — do not run a destructive drill on an already-unhealthy cluster. Skip straight to step 7 (put the checkout back), then step 8 with subject "Quarterly k8s restore SKIPPED - cluster unhealthy", and end the session.

## 3. Fresh snapshot + B2 round-trip

Run `~/bin/etcd-snapshot-backup.sh` on rpi5-1 (takes a snapshot, syncs it to the dedicated B2 bucket `jakerobb-homelab-etcd-backups`, and self-verifies the upload). Then separately download that same snapshot back down from B2 to a fresh local path — e.g. `sops exec-env ~/bin/secrets/b2-etcd-backup.sops.yaml "~/.local/bin/b2 file download b2://jakerobb-homelab-etcd-backups/<filename> <local-path> --no-progress"` — and confirm its SHA-256 matches the local original. This downloaded copy is what you actually restore from in step 5; the whole point is proving the offsite copy is genuinely usable, not re-reading the local file that never left the box.

## 4. Wipe etcd on all three control-plane nodes

In parallel, against all three (192.168.102.11, .12, .13):
`talosctl --talosconfig ~/talos/homelab/talosconfig -e 192.168.102.11,192.168.102.12,192.168.102.13 -n <IP> reset --graceful=false --reboot --system-labels-to-wipe=EPHEMERAL`

This is NOT optional to do on all three — wiping fewer than all of them risks real split-brain (any surviving majority just keeps running as the old cluster, oblivious to or conflicting with whatever gets bootstrapped elsewhere). `--graceful=false` is required to actually simulate disaster rather than a clean member replacement.

Wait for all three to reach the `Preparing` state (`talosctl service etcd -n <IP>`) before proceeding — this normally takes well under a minute.

## 5. Bootstrap recovery

Pick ANY one of the three control-plane nodes — leader identity from before the wipe is irrelevant, confirmed empirically in the 2026-09-21 test — and run:
`talosctl --talosconfig ~/talos/homelab/talosconfig -e 192.168.102.11,192.168.102.12,192.168.102.13 -n <chosen-IP> bootstrap --recover-from=<path to the B2-downloaded snapshot from step 3>`

Never run this against more than one node — that creates two independent new clusters instead of one the others join.

## 6. Verify

Poll for up to ~15 minutes until:
- `talosctl etcd members` shows all 3 members as full voters (learner: false)
- `kubectl get nodes` shows every node recorded in step 2 Ready
- `kubectl get applications -n argocd` shows all Applications Synced/Healthy
- `kubectl get pvc -A` shows Authelia's PVC (namespace `authelia`) Bound to its existing hexos-iscsi volume, and no other PVC-backed workload stuck

Note: wiping EPHEMERAL also clears each control-plane node's container image cache, kubelet state, and CNI state — expect several minutes of image re-pulls and a possible brief NotReady blip on the control-plane nodes that self-heals on its own. This is normal (matches the 2026-09-21 test) and not itself a failure unless it doesn't resolve within the ~15 minute window.

If you notice anything unrelated looking unhealthy (e.g. pods that were already crash-looping before this drill started), do not attempt to fix it — note it in this session and stay in scope.

Build a short timeline with rough timestamps as you go (seconds-level precision not needed).

Determine pass/fail:
- PASS: all checks above succeeded within a reasonable time.
- FAIL: any checkpoint didn't resolve, an unexpected error occurred, or something looks abnormal that isn't covered above — stop investigating/improvising at that point and report exactly what you observed.

## 7. Put the checkout back

Do this however the drill went — pass, fail, the step-2 skip, or a step-1 failure — before sending the email, using what you recorded in step 1:

1. Switch back to the original branch (`git -C /Users/jakerobb/dev/homelab switch <branch>`), or for a detached HEAD, `git -C /Users/jakerobb/dev/homelab switch --detach <sha>`. If you never left it, skip this.
2. If you stashed, check that `stash@{0}` is still the one with the message "etcd-restore-drill autostash", then `git -C /Users/jakerobb/dev/homelab stash pop --index stash@{0}`.

If the switch or the pop fails or conflicts, don't resolve it, reset anything or drop the stash: leave it as it is (a conflicted pop keeps the stash in the list) and say in the email exactly what state the checkout is in. Restoring the checkout never changes the drill's pass/fail result.

## 8. Send the email

However it went (pass, fail, or the step-2 unhealthy-skip case), send exactly one email via the existing mail setup on rpi5-1 (same channel used by etcd-snapshot-backup.sh's failure alerts and the UniFi GC reports):

SSH to jakerobb@rpi5-1.lan, then something like:
`printf 'Subject: %s\n\n%s\n' "<subject>" "<short body>" | msmtp jakerobb@gmail.com`

Subject line exactly:
- "Quarterly k8s restore succeeded" on pass
- "Quarterly k8s restore failed" on fail
- "Quarterly k8s restore SKIPPED - cluster unhealthy" if step 2 aborted it

Keep the email body short — full details live in this session, not the email. If you can determine this session's own identifier, include a plain-text mention of it ("see session <id>") so Jake can find it, but don't fabricate a URL you're not certain is correct.
