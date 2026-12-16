---
name: wifi-max-optimizer
description: Diagnose slow home Wi-Fi, lag spikes, intermittent calls, room-to-room drops and poor responsiveness under load from the affected device. Compare wireless, mesh, gateway, internet, DNS and VPN paths before suggesting a reversible change. Use for Wi-Fi 排查、网速慢、无线卡顿 or 家庭网络优化.
---

# Wi-Fi MAX Optimizer

Find the narrowest explanation the measurements support. A user asking for a check authorizes a diagnostic report. A change to a device or router needs its own authorization. For a general network-environment request with an explicit Wi-Fi context, start here. A public IP reputation check or a remote VPS route report belongs with an IP-path tool.

## Measure the connection the user experiences

1. Establish where the agent runs. A cloud shell, container, SSH session to a server or another computer measures that machine. On the affected device, record the active physical connection and the route to each target. Ethernet, a VPN default route, an active Wi-Fi radio and an associated Wi-Fi client are different observations. In a remote-only session, use the [field guide](references/field-guide.md) to obtain a small local reading. Preserve partial results.
2. Use the user's symptom, room, device, time and affected app if supplied. For a general check, take a baseline where the computer is now. Ask for missing context only when it would change the next test. Record unknowns such as the ISP plan, other rooms or the access point serving a mesh client.
3. On a Mac with Python 3, run the bundled collector from its installed location. It uses native tools and prints a structured, sanitized reading. The default requests 40 replies per target. Use the option `--samples 60` to increase the sample or `--samples 8` for a brief check. Read its help for other options. On Windows, Linux, or a Mac with missing measurements, use the relevant native steps in the [field guide](references/field-guide.md). Collect only the outputs needed for this case.

   ```sh
   python3 "<skill-dir>/scripts/measure.py"
   ```

4. Start with link information, then test the physical gateway during a quiet period. Finish any Wi-Fi scans first. Measure separate public destinations and time lookups using the current resolver. Keep the user's DNS, proxy and tunnel in place. ICMP can take a different route from a browser. Label synthetic DNS replies from a proxy, caching and ICMP filtering when observed. If a tunneled public target appears faster than the physical gateway, treat the public echo as ambiguous. Cross-check with a small HTTPS request to a known service using the application’s configured proxy policy. Record the status, elapsed time and responding endpoint where observable. An HTTP response time includes more work than a ping.
5. Measure throughput and loaded responsiveness separately from idle tests. A saturated link can interrupt a call or consume metered data. Use a short load test when it fits the current task and connection, or report the missing metric and reason. On a Mac the collector offers `--load`. Record endpoint or service, duration, upload/download direction, routing and completion state. Treat the result as end-to-end for that path. A negotiated radio link rate is a different measurement.
6. Expand where it helps. For one bad room, compare the same device near the main AP and at the problem spot. For a mesh issue, record the serving AP pseudonym and wired/wireless backhaul if known. For several affected devices, map the known ONT/modem, router, switches and APs from user evidence or a user-opened status page. Leave unobserved links unknown. For application-specific problems compare the affected application's route against the healthy control.

## Decide what to change

Use sample count, loss, median, 95th percentile and maximum when available. Label the measurement window. A large maximum in a short run can justify a longer sample during symptoms. A quiet minute cannot establish all-day stability. The field guide includes tests to distinguish a weak signal, roaming, local contention, upstream queuing, a resolver delay or an application path.

Keep configuration unchanged when the evidence supports it. For a plausible fix, state what observation predicts improvement, the previous value, one proposed change, who could be disconnected, the recovery procedure and a success measure tied to the symptom. Have the owner authenticate in their router UI privately. Use a distinct authorization for a change that affects the network. Preserve IPTV, voice, mesh, smart-home devices and remote access when considering settings. Support for a channel or width depends on the AP, client and regulatory region. Evidence for two NAT layers alone cannot explain a throughput loss.

Retest one variable at a time on the same device, room, AP, endpoint and VPN/proxy path. Repeat inconsistent readings and report the range. If service gets worse, use the agreed recovery procedure and confirm connectivity. If the path or background load changed, label the difference and withhold a causal speedup claim.

## Return the result

Lead with the answer to the symptom or, for a baseline, the strongest observation. Give a compact table with the path, sample count or test duration, measurement and interpretation. Identify what is confirmed, a plausible explanation and the cheapest measurement that would distinguish it from an alternative. State any change actually applied and whether the same-condition retest succeeded. A diagnostic-only run ends with its baseline. Keep field measurements outside the skill. Use network/AP aliases in reports and omit passwords, SSIDs, device addresses, public IPs and VPN server names.
