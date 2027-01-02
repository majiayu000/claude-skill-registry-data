---
name: idroid-sandbox-re
description: >-
  Clean-room iOS dynamic reverse engineering workflow using external tiann/iDroid (ARM64 iOS userspace container on Android or Linux Docker) paired with MuProbe Agent.
  Use when reverse engineering decrypted iOS IPAs or Mach-O binaries without a physical jailbroken iPhone, unlocking Android 12-15 phantom-process limits for iDroid,
  connecting iDroid's internal Rootless Sileo + muprobe_agent (:8099 -> :18099), sideloading cached IPAs, capturing iDroid HTTPS traffic with MuProxy,
  or analyzing ikernel.log (svc #0x80 Darwin syscall translation traces) to pinpoint ptrace/sysctl/stat anti-debugging and sandbox exits.
---

# iDroid External Sandbox iOS Reverse Engineering SOP

Use external `iDroid` (`https://github.com/tiann/iDroid`, Linux Seccomp + Mach-O compatibility layer running real ARM64 iOS userspace on Android phones or ARM64 Linux Docker) as a clean-room dynamic iOS target when no physical jailbroken iPhone is available or when kernel-free `svc #0x80` syscall tracing (`ikernel.log`) is needed.

> **Compliance & Clean-Room Boundary**: `iDroid` is an independent GPL-3.0 external runtime and requires the user's own iOS rootfs / dyld shared cache. Never bundle GPL code or Apple firmware; interact strictly via `muscrcpy_idroid_sandbox` MCP / ADB / TCP / SSH endpoints.

---

## Step 1: Host Preflight & Phantom-Process Unlock (`muscrcpy_idroid_sandbox`)

1. **Check Host Compatibility**:
   - Call `muscrcpy_idroid_sandbox(operation="status")` to inspect connected Android hosts (`dev.idroid.panel` installed status, RAM >= 8 GB recommended, Linux kernel version, ARMv8.1 LSE atomics, phantom-process lock status) or local ARM64 Docker containers, plus available cached `.ipa` packages in `~/.muscrcpy/cache/packages`.
2. **Unlock Android 12–15 Phantom-Process Killer & Forward Ports**:
   - iDroid spawns ~200 iOS daemons (`launchd`, `SpringBoard`, `backboardd`, etc.); Android 12+ kills child processes above 32 unless unlocked.
   - Call `muscrcpy_idroid_sandbox(operation="prepare_android_host", device_id="<android_id>")`. This automatically:
     - Sets `max_phantom_processes=2147483647` and `settings_enable_monitor_phantom_procs=false`;
     - Forwards `127.0.0.1:18099 -> tcp:8099` (`muprobe_agent`), `127.0.0.1:2222 -> tcp:22` (iDroid Rootless OpenSSH), and `127.0.0.1:27042 -> tcp:27042` (`frida-server`);
     - Auto-configures Sileo source `https://apt.muprobe.com/`, pushes `rootless-muprobe_agent_1.0.0_iphoneos-arm64.deb` when OpenSSH is reachable, and registers `iDroid` into the MuProbe Device Fleet.
   - For local ARM64 Linux Docker or custom forwarded ports, call `muscrcpy_idroid_sandbox(operation="connect", endpoint="127.0.0.1:18099", ssh_port=2222)`.

---

## Step 2: Decrypted IPA Sideloading & Fleet Control

1. **Verify FairPlay Decryption (`cryptid == 0`)**:
   - iDroid executes unencrypted ARM64 Mach-O binaries (`cryptid == 0`). If starting from an `.ipa`, verify `cryptid == 0` via `ios-macho-re` (`macho_ipa_triage.py --json`) before sideloading.
2. **Sideload Cached `.ipa` into iDroid**:
   - Call `muscrcpy_idroid_sandbox(operation="sideload_ipa", device_id="<android_id>", ipa_path="<path_to_decrypted.ipa>")` to push the `.ipa` to `/sdcard/Download/` and launch `dev.idroid.panel` for 1-tap sandbox installation.
3. **Live Screen Observe, Touch & Mirror**:
   - Once `iDroid` appears in `muscrcpy_devices_list` (`127.0.0.1:18099`), use standard `muscrcpy_screen_observe`, `muscrcpy_device_act`, and `muscrcpy_mirror_control` identically to a physical iPhone.

---

## Step 3: MuProxy HTTPS Capture Inside iDroid

1. Ensure MuProxy is running (`muscrcpy_proxy_status`).
2. Bind the Android host proxy (`muscrcpy_android_proxy_setup(device_id="<android_id>", enable_proxy=true)`) or point iDroid's internal Wi-Fi / HTTP proxy to the host LAN IP and MuProxy port, then install and trust `http://muyang.ca` inside iDroid Safari -> Settings -> Certificate Trust Settings.
3. Inspect captured requests with `muscrcpy_traffic_list`, `muscrcpy_traffic_detail`, and `muscrcpy_traffic_diff`.

---

## Step 4: Kernel-Free `ikernel.log` (`svc #0x80`) Syscall Triage

Because iDroid intercepts every Darwin `svc #0x80` syscall and Mach trap in userspace via Seccomp, anti-debugging and environment checks that normally hide inside XNU become transparent in `ikernel.log`:

1. **Fetch Latest Syscall Log**:
   - Call `muscrcpy_idroid_sandbox(operation="ikernel_log", device_id="<android_id>", tail_lines=300)` immediately after reproducing a startup crash or anti-tamper exit.
2. **Pinpoint Anti-Analysis & Unimplemented Traps**:
   - **Anti-Debug**: Look for `ptrace` (`PT_DENY_ATTACH = 31`), `sysctl` (`CTL_KERN` / `KERN_PROC` checking `P_TRACED`), `getppid`, or `task_get_exception_ports`.
   - **Jailbreak / Sandbox Probes**: Look for `stat` / `lstat` / `access` / `open` on `/var/jb`, `/Applications/Sileo.app`, `/Library/MobileSubstrate`, or `fork()`.
   - **Container Edge Cases**: Identify unimplemented IOKit / Mach service lookups causing `SIGABRT` or `EXC_BAD_ACCESS`, and generate a minimal Frida `Interceptor.replace` or Rootless Theos tweak to stub the check and continue protocol/crypto analysis.
