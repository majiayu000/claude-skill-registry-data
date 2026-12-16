---
name: tart-vm-isolation
description: Run any kernel / IOKit / driver / panic-class PoC inside a throwaway tart VM so a panic isolates to the VM instead of rebooting the headless host. Use whenever a lead could crash the kernel or wedge the box — never run panic-class triggers on the bare host. Covers the `${MEM} verify-vm` one-shot wrapper, the base image + what a VM crash does (and does not) prove, the SIP-off caveat, cleanup of orphan clones (now automatic), and manual tart for an interactive VM.
---

# tart VM isolation — panic-class without bricking the box

The hunt host is headless and unattended, and other cycles run concurrently. A kernel/IOKit PoC that panics would reboot it and kill every live cycle. So: NEVER run a panic-class trigger on the bare host. Run it in a throwaway tart VM. This skill is the panic-class unlock — without it, kernel/driver leads are un-runnable here.

## The one-shot wrapper (use this, not raw tart)

```
${MEM} verify-vm -sip-off -poc <file> -build "<build cmd>" -run "<trigger cmd>"
```

What it does (see cmd/appleworm-mem/verifyvm.go): with `-sip-off`, clones the configured SIP-off base (COW, instant) to `<lab clone_prefix>-<pid>` -> boots `--no-graphics` -> pushes the PoC (base64, no quoting issues) -> runs `-build` then `-run` in the guest -> captures any guest crash by SIGNAL-TRUTH (rc=132/134/138/139... or the shell's "Segmentation fault / Bus error / Abort trap" line; ReportCrash writes `.ips` async, so the exit signal is ground truth even when no `.ips` lands in-window) -> collects + triages the freshest guest `.ips` (FAR + §9d/§9f verdict via the ips parser) -> ALWAYS deletes the VM. Prints JSON: `{status, classification, far, verdict, sip, faulting_fn, run_output, ips}`.

Flags: exactly one of `-sip-off`, `-sip-on`, or `-base <vm>` is required; there is no default base. `-sip-off` / `-sip-on` come from `config/lab-resources.yaml`, while `-base` is an explicit one-off override. Other flags: `-poc` (local source pushed to guest `/tmp`), `-build`, `-run` (required), `-boot` (boot wait, 150s), `-timeout` (run cap, default 150s), `-keep` (do not delete, debug only; you reap it yourself), `-profile <id>` (Tart VM profile from `config/lab-resources.yaml` `tart.profiles`; defaults to `headless-min`, no display).

**GUI/Aqua-session victims need `-profile gui-victim`.** The default `headless-min` profile boots `--no-graphics`, so the guest never reaches a logged-in Aqua session — `launchctl print gui/<uid>` has nothing to show. Any `LimitLoadToSessionType=Aqua` target (LaunchServices app-bundle registration, QuickLook/ExtensionKit hosts, `open -g -n` reach) needs `-profile gui-victim` instead, which boots WITH a display so guest auto-login can actually complete. If a lead's last recorded blocker is `-failure-subtype gui-session` ("no verified guest Aqua/console session"), re-issuing the identical headless command on retry reproduces the SAME failure — it is not a retry, it is the same non-attempt again. Example: `${MEM} verify-vm -sip-on -profile gui-victim -poc ./probe.app.zip -build '...' -run 'open -g -n {{POC}}'`.

**Always reference the uploaded PoC as `{{POC}}`, never by its bare/relative name.** `-poc <file>` stages the bytes at the guest's `/tmp/<basename>`, but the guest shell's cwd is the home directory, so `./probe.zsh` resolves to a path that does not exist. verify-vm expands `{{POC}}` to the exact staged path in `-build`, `-run`, and `-control`:

```
${MEM} verify-vm -sip-on -poc ./probe.zsh -build 'chmod +x {{POC}}' -run '/bin/zsh {{POC}}'
```

A command that names the PoC any other way is now rejected at preflight, before the clone/boot, with the staged path in the error. That guard exists because the un-guarded form burned a full clone+boot per attempt and always died mid-run with `chmod: ./probe.zsh: No such file or directory` or `can't open input file: ./probe.zsh`, landing `TARGET_TRIGGER_SENT=0`. If you genuinely need the PoC at a relative path, copy it there first (`cp {{POC}} ./probe.zsh`) — the guard allows a reference the command set itself creates.

When to use it: ANY lead whose trigger could panic or reboot — kernel, IOKit driver/user-client, MIG, a sandboxed syscall path, anything you are unsure about. If a host run could wedge the box, it goes in the VM.

## What a VM crash proves (and what it does NOT)

The base image is SIP-OFF (a stock tart macOS base, ~26.x). So a crash in the VM is a REACHABILITY / TRIGGER artifact: it proves the leaf faults under attacker input without bricking the host. It is NOT a SIP-on submission artifact. Per AGENTS.md §2, a kernel / system-boundary finding still needs SIP-on target-version verification before it ships — state the VM build + SIP-off in the finding and treat the VM crash as the reachability proof, then bracket with a SIP-on target run. (A userspace commpage-user capture does not depend on SIP, but still note the VM state.)

Also: a panic in the VM is a distinct-victim kernel crash, which clears the Gate-0 boundary clause — but decode it like any other (§9f): `str` at PC = write, `ldr` = read = DoS; FAR=0 = NULL-deref DoS (NEG). The verify-vm JSON `verdict` gives you the first cut; confirm it yourself, never trust a one-word verdict.

## Cleanup (now automatic + the manual fallback)

verify-vm deletes its clone on clean exit (a `defer`). The gap: a SIGKILLed cycle (usage cap, wedge-watchdog, disk pause) skips the defer and leaves an orphan `<lab clone_prefix>-<pid>` clone on disk. That is now reaped AUTOMATICALLY: the runner's loop calls `reapOrphanVMs()` (~every 5 min) and `tart delete`s any `<lab clone_prefix>-<pid>` whose owning pid is dead. (It runs in the runner's user context — the root host-reaper cannot see per-user tart VMs, so VM reaping lives in the runner, not host_reaper.py.)

Manual fallback if you ever need it (e.g. you used `-keep`, or you spun an interactive VM by hand):
```
tart list                                  # see all VMs; orphans are <lab clone_prefix>-<pid>
tart delete <name>                         # delete one
# reap every <lab clone_prefix>-* whose owning pid is gone:
prefix="$(${MEM} lab-resources -clone-prefix)"
tart list | awk '{print $1}' | grep -E "^${prefix}-[0-9]+$" | while read v; do \
  pid="${v#$prefix-}"; kill -0 "$pid" 2>/dev/null || tart delete "$v"; done
```
Never leave a stray emulation/clone behind: it eats disk on a disk-bound box and the COW clone grows as the guest writes.

## Manual tart (interactive VM, when one-shot isn't enough)

For a multi-step session (interactive lldb on a custom PoC, staged setup) you can drive tart directly:
```
base="$(${MEM} lab-resources -sip-off-base)"
tart clone "$base" mybox            # COW clone of the SIP-off base
tart run --no-graphics mybox &         # boot headless
tart exec mybox sh -lc 'sw_vers; csrutil status'   # run in guest
tart ip mybox                          # guest IP for ssh/scp if needed
tart delete mybox                      # ALWAYS delete when done
```
Use a name that is NOT `<lab clone_prefix>-<pid>` so the auto-reaper doesn't race you, and delete it yourself. Keep the same host-safety rules inside the guest: bound qlmanage/mdworker calls, no GPU/Preview render storms.

## Write it back

A VM panic is a runtime artifact: `${MEM} observe -lead <slug> -surface <kernel/iokit/...> -strategy <s> -outcome crashed -far 0x... -evidence <ips> -note "VM-isolated (SIP-off base, build <X>); reachability artifact, needs SIP-on bracket"`. Then `${MEM} learn -surface <s> -claim "<which path panicked the kernel under attacker input>" -validated` only with the artifact. Kernel/system-boundary findings stay HOLD until the SIP-on target-version run per §2.
