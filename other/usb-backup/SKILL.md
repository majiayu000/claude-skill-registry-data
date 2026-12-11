---
name: usb-backup
description: Owner-triggered. Once the owner has plugged one USB stick into each machine, add a verified nightly copy of the encrypted backups to every stick, with bounded retention. Formats a stick only after the owner's exact go-ahead.
disable-model-invocation: true
---
# USB copies of the backups

The owner types `/usb-backup` after plugging one USB stick into each machine (node1 to
node4). Decided on 2026-12-05:
- every machine keeps a copy of the nightly encrypted backups on its own stick;
- the copies must not pile up („нека не се трупат“).

Talk to the owner in Bulgarian, one step per message. Say what each step does and where
things end up.

## Before anything

Read:
- `docs/runbooks/backup-restore.md`: where the archives are, how they are encrypted and
  checked;
- `ansible/roles/backup/`;
- `docs/PROJECT-CONTEXT.md` §2 (the hardware) and §7 (the traps).

Then check the live state:
- the newest archive on node1 and in node3's store;
- that last night's job and node3's intake passed;
- the open alerts.

What a stick is, and what it is not:
- It protects against a dead disk or a dead node. It does not protect against fire, theft
  or a surge through the house: the off-site item of roadmap M8 stays open. Say so once.
- It holds only the archives, which are already encrypted. The passphrase never goes
  onto a stick.

## 1. Find the sticks (read only)

On each node, run `lsblk -o NAME,TRAN,RM,SIZE,MODEL,SERIAL,FSTYPE,LABEL,MOUNTPOINTS` and
`ls -l /dev/disk/by-id/usb-*`. A candidate has all of these:
- `TRAN` is `usb`;
- it is not the system disk;
- it has no mounted filesystem;
- it is not already labelled `HLBACKUP`.

Show the owner one line per node: model, size, serial and what is on the stick now. If a
node has no candidate or two of them, stop and ask. Never guess.

## 2. Format only after the exact phrase

Formatting destroys what is on the stick. Show what each stick holds, then wait for the
owner's exact words „форматирай флашките“, or the same phrase with one node named. A
"да" or "ok" is not enough.

For each stick, use its `/dev/disk/by-id/usb-…` path:
1. Create one GPT partition.
2. Run `mkfs.ext4 -L HLBACKUP -m 0` on it.
3. Check that the label resolves to that stick and to nothing else.

## 3. The role

Write a role `usb_backup` and add it to `site.yml`. It is idempotent and safe in check
mode.

**Mount.** Mount by label at `/srv/usb-backup` (root, 0700) with
`nofail,noatime,x-systemd.device-timeout=5s`. A missing stick must never stop a boot:
node3 already ends its boot degraded (plan R5.1). Every run checks `mountpoint -q` first.
Without that check, a copy into an unmounted mount point lands on the system disk and
looks like success.

**Sources.** Pull, never push. No node gets write access to another node's copies, the
same rule as node3's store (plan R3.5):
- node1 copies its own `~/backups/`;
- node3 copies its own store, `/srv/homelab-backups/`;
- node2 and node4 pull from node3's store over the overlay. Each uses a key of its own,
  limited by `from=` to its overlay address and forced to a read-only `rrsync -ro`, as
  `homelab-sync` is.

**Timer.** It runs after the nightly job (00:00 UTC) and node3's intake. Measure how long
those take and leave a margin.

**Copy, then check, then prune.** Copy the newest archive together with its checksum. If
the job writes none, add it to the job. Verify the copy on the stick, and only then prune.

**Retention, so nothing piles up.** Keep the newest N archives. Choose N from the stick's
size: N × the largest archive must stay within 80 % of the filesystem, and N is never more
than `backup_keep`. Stop with an error rather than fill the stick.

**Alerts.** Add these to `homelab-check` (the `alerts` role):
- the stick is not mounted;
- the newest copy is older than 36 hours;
- less than 15 % of the stick is free.

## 4. Prove it

- Run the quality gates in `CLAUDE.md`, and make the role assert its own effect.
- Run the role twice. The second run changes nothing.
- On every node, check that the newest archive on the stick matches the source's
  checksum.
- Decrypt one archive from one stick and list its contents, as in `backup-restore.md`.
  Feed the passphrase from ansible-vault over stdin. It never goes on a command line or
  into the chat.
- Unmount one stick, or have the owner pull it. Check that the alert reaches the phone,
  then that the recovery does too.

## 5. Document

- `docs/runbooks/backup-restore.md`: a row in "Where the backups are", and how to restore
  from a stick.
- `docs/PROJECT-CONTEXT.md` and `docs/architecture/overview.md`: the backup flow.
- `docs/security/posture.md`: a stick holds encrypted archives only; what physical theft
  means.
- `docs/roadmap.md`: local copies done in M8, off-site still open.
- `docs/owner-checklist.md`, in Bulgarian: which stick is in which machine, and that a
  stick is never pulled without telling Claude.

**Done when** every stick holds verified copies, retention is bounded, the alert and its
recovery reached the phone, one archive decrypted from a stick, and the documents say so.
