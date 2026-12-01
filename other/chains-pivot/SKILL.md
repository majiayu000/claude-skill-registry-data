---
name: chains-pivot
description: "Tunnel decisions: proxy choice, no-callback cases, layered pivots"
---

# chains-pivot · Tunnel-and-pivot question-chain (L4 source index)

## When to use

- A foothold in hand: decide whether a single direct hop suffices or SOCKS/tun is needed (pivot-tunnel-choice)
- Reverse shells won't come back: decide full vs selective outbound blocking (pivot-no-reverse)
- Only a one-way webshell command channel: build reachability to intranet segments (pivot-oneway-webshell)
- Forwarding chain unstable/blocked by a middlebox: troubleshoot and pivot (pivot-tunnel-blocked)
- Deep-segment discovery and multi-layer pivots (pivot-deep-discovery)

## Iron rules

- If a direct connection works, don't add a proxy layer: every extra hop doubles the failure surface; verify minimal reachability first (refs/pivot-tunnel-choice.md)
- Escalate to SOCKS/tun-level routing only when "targets × ports" is a set; if one port suffices, don't force a full-port proxy (refs/pivot-tunnel-choice.md)
- Handle network reachability (data plane) and the control channel (control plane) separately (refs/pivot-tunnel-choice.md)
- On callback failure, verify layer by layer (DNS/HTTP/ICMP) to classify "protocol-dimension" vs "destination-dimension" blocking, then choose masquerade or relay (refs/pivot-no-reverse.md)
- If "inside-initiated outbound" is fully blocked, reverse the direction: find a service the target already exposes for a forward shell entry (refs/pivot-no-reverse.md)

## refs/ file list

- `refs/pivot-deep-discovery.md` — deep-segment discovery and multi-layer pivots
- `refs/pivot-no-reverse.md` — connection-direction decisions when outbound is restricted (no callback)
- `refs/pivot-oneway-webshell.md` — building internal-segment reachability with only a one-way command channel (note: Q2 lacks A2 at the end; the corpus is truncated)
- `refs/pivot-tunnel-blocked.md` — troubleshooting and pivoting when the forwarding chain is unstable or middlebox-blocked
- `refs/pivot-tunnel-choice.md` — selection criteria for proxy/forwarding designs (latency/stability/protocol fit)

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
