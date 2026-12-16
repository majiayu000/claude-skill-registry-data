---
name: image-rent-gpu
disable-model-invocation: true
description: "Run an image step on a rented GPU so the rental is released at the end of the run, also when the step fails, is stopped or runs past its approved minutes."
---
# Rent a GPU

Run one command on a rented GPU through `scripts/lease.mjs`. Never rent or release a GPU any other way: the script is what asks the spend gate first, writes the rental record, and releases the rental however the command ends.

## Workflow

1. **Run under a lease.** `node scripts/lease.mjs --config <kit config> --record <run folder>/rental.json -- <command...>`. The kit's config names the rental service's `rent`, `release` and `status` commands (`{lease}` stands for the lease id), the spend gate command, the paid tool's name, the GPU and `max_minutes`. The `rent` command prints `{"lease": "<id>"}`, or `{"refused": true}` when the service rented nothing; any other answer, or a `rent` command that fails or dies, counts as a rental that may exist. The command gets the lease id in `LEASE_ID`, and every process it starts is ended before the rental is released.
2. **Read the exit code.** `0` done; the command's own code when it failed; `2` the spend gate did not start the call, so nothing was rented (end the run as blocked and name the gate's answer); `3` a rental is not confirmed released, or a process the command started still ran after SIGKILL (the rental is released and settled anyway, and the record says `left_running`: name it in the memo), or another run holds the lock of `rental.json` (nothing was touched: wait for that run, never remove its lock); `124` past `max_minutes`; `143` stopped.
3. **After exit 3, or when a run was killed,** run `node scripts/lease.mjs --config <kit config> --record <run folder>/rental.json --release-only` before anything else. A normal run does the same first. Do not finish the run while `rental.json` holds a rental that is not `released`. When exit 3 names a requested rental with no lease id, the service may still bill it: end the run as blocked and name the rental, since no run rents again until it is resolved.

## Rules

- Rent only when the task allows the `rent_gpu` step. Otherwise end the run as blocked and name the step.
- The spend gate is asked before every rental with the approved minutes, and told the real cost after the release, also for a rental a later run recovers. A settlement the gate did not confirm is sent again by the next run. A cost the service does not report is recorded as `null`, never as zero.
- `rental.json` is evidence the core reads. Do not edit it by hand.
