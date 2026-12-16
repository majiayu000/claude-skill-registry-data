---
name: webkit-proxy-privacy-leak
description: Use when auditing Safari/WKWebView/WebKit paths that bypass Private Relay or WKWebsiteDataStore proxy settings and leak real IP/DNS metadata.
---

# WebKit proxy / Private Relay privacy-leak hunting

## Invariant

When a browser or WKWebView data store is configured to route web traffic through a proxy or Apple iCloud Private Relay, every page-triggered network effect must obey that privacy boundary unless the user or host app explicitly opts out. The policy must cover normal loads and out-of-band features: speculative DNS, preconnect, credential-validation fetches, QUIC/WebTransport, service workers, reporting, icons, payment/auth flows, and system services invoked on behalf of a page. If attacker-controlled page content can cause DNS or network traffic to leave the device directly while ordinary page loads use the proxy/relay, the browser has a privacy-boundary bypass.

## Derive-don't-hardcode

Do not stop at the three public Mysk cases. Re-derive all WebKit/system fetch paths that do not obviously inherit the page's `WKWebsiteDataStore.proxyConfigurations` or Safari Private Relay policy.

1. Build the feature list from current WebKit source, Safari release notes, and runtime feature flags. Start with:
   - DNS speculation: `dns-prefetch`, preconnect, preload/modulepreload, favicon/touch icons, link-preview metadata.
   - Credentials and identity: WebAuthn Related Origin Requests, passkeys, Payment Request, federated login, app-bound-domain checks.
   - Non-HTTP/1.1 transports: WebTransport, WebRTC ICE/STUN/TURN, WebSocket fallback paths, HTTP/3/QUIC.
   - Background web plumbing: service workers, navigation preload, reporting/NEL, beacon/keepalive, fetch priority/speculation rules.
2. For each feature, trace where the network operation is constructed. The candidate is high-signal if the code uses a system resolver, Network.framework parameters, credential service, or NSURLSession outside the ordinary WebKit page-loading path.
3. Ask the one binary/source question that matters: does this path receive the same proxy/relay/session policy object as `fetch()` / image / document loads from the same page? If not, build a one-feature proof page.
4. Keep sibling searches feature-scoped. A leak in `dns-prefetch` does not prove `preconnect`; a leak in WebTransport does not prove WebRTC. Each mechanism needs its own server/DNS artifact.

## Gated-vs-Ungated Differential

Use a side-by-side network differential, not a return code:

- **Gated baseline:** ordinary page load (`fetch`, `img`, navigation) reaches the destination through the configured proxy or Private Relay. The origin server sees the proxy/relay egress, not the device's direct network address.
- **Ungated candidate:** the suspect feature causes a DNS query or network connection from the device's real network path. The authoritative DNS server or destination server sees a resolver/source address that the baseline never exposed.
- **Same page, same run:** include a shared `run_id` in every hostname/path so logs from proxy, DNS, and destination server tie to one browser session.

The artifact is the differential. A claim like "WebTransport was constructed" is reached-but-not-proven until the server/DNS logs show direct egress while the baseline stayed proxied.

## Controlling Fields

The attacker controls these in a web page:

- `link rel="dns-prefetch"` / `link rel="preconnect"` hostnames with per-run subdomains.
- WebAuthn `rpId` for Related Origin Requests and the request's mediation/state shape.
- `new WebTransport("https://<run-id>.<domain>/...")` or sibling HTTP/3 endpoints.
- URL/host fields in any candidate feature being audited: report endpoint, beacon URL, service-worker preload URL, icon URL, payment/identity metadata endpoint, or STUN/TURN server.

Use unique hostnames per attempt. If the same hostname is reused, caches can turn a real leak into a false negative or a stale positive.

## Trigger Surface / Reach

Two practical lanes:

1. **Safari + iCloud Private Relay:** load the proof page in stock Safari with Private Relay enabled. Baseline Safari browsing should present a relay egress; candidate feature must not reveal the real device IP/DNS path. Record macOS/iOS build, Safari/WebKit version, Private Relay status, network type, and whether VPN is off.
2. **WKWebView proxy app:** build a minimal WKWebView host using `WKWebsiteDataStore.proxyConfigurations`, then load the proof page. Baseline requests must appear at the configured proxy; candidate feature must not bypass it. This lane is especially useful for browser shells that rely on WebKit policy APIs.

Prefer externally reachable controlled infrastructure: authoritative DNS logging plus HTTPS/HTTP3 server logs plus optional proxy logs. Localhost is useful for harness sanity, but it cannot prove real IP exposure.

## Gate-0 Verify

The Gate-0 artifact is captured network evidence:

```text
run_id=<uuid>
target_build=<macOS/iOS build>
safari_or_app_version=<version>
privacy_policy=<Private Relay enabled | WKWebsiteDataStore proxy host:port>
baseline_request=<server/proxy log showing proxied/relay egress>
candidate_feature=<dns-prefetch|webauthn-related-origin|webtransport|sibling>
candidate_dns_log=<authoritative DNS source resolver/IP, timestamp, qname>
candidate_server_log=<source IP/ASN, timestamp, path, user-agent or transport marker>
verdict=<proxied|direct-leak|invalid-command>
```

Accept `direct-leak` only when all hold:

- The baseline in the same run used the proxy/relay.
- The candidate emitted a DNS query or connection tied to the unique `run_id`.
- The candidate source path is outside the expected proxy/relay egress set and matches the device/network resolver or direct client path.
- Caches are ruled out by unique hostnames and repeated clean runs.

Do not use Target Flags for this class. It is a privacy side-effect/metadata leak; `target_flag=not_applicable`.

## Known Walls

- **The exact Mysk trio is public and reported.** DNS prefetching, WebAuthn Related Origin Requests, and WebTransport are evidence anchors and regression tests. Do not package them as novel Apple submissions unless the operator explicitly decides the current build, Apple acknowledgement state, and duplicate risk allow it. Hunt sibling mechanisms.
- **Private Relay is not a VPN.** Apple documents it as Safari/web-browsing privacy, not all-device tunneling. A leak from arbitrary non-Safari app traffic is not a Private Relay bypass by itself.
- **VPNs are out of this class.** System-level VPNs tunnel all traffic; if the VPN is enabled, a direct-device-vs-relay differential may be masked and is not the intended oracle.
- **Real IP with privacy disabled is invalid.** The denied/baseline condition is mandatory: first prove the same page's normal web request used the proxy/relay.
- **DNS cache/stale resolver artifacts are common.** Use fresh per-run subdomains under a controlled authoritative DNS server and record timestamps. A cached lookup or shared resolver artifact is HOLD until repeated with cache-busting names.
- **Server-side geo alone is weak.** The artifact needs source IP/resolver/proxy logs, not a web page geolocation guess.

## appleworm-mem Loop

Record the feature-specific action:

```sh
./bin/appleworm-mem feedback action \
  -lead webkit-proxy-privacy-<feature>-<build> \
  -action-type verify \
  -boundary "attacker web page -> Safari/WKWebView privacy policy -> network/DNS" \
  -target "WebKit:<feature network path>" \
  -input "proof page with run_id hostnames for baseline and candidate feature" \
  -cheap-filter "Private Relay/proxy baseline visible in server/proxy logs" \
  -oracle "authoritative DNS + proxy + destination server logs" \
  -expected-artifact "direct DNS/IP egress log or proxied baseline" \
  -provenance "source_rev=<webkit/source-or-build>;target_build=<build>;input_sha256=<sha256>" \
  -stop-rule "direct-leak artifact, sibling pivot, or cache/proxy hard wall"
```

Record a leak:

```sh
./bin/appleworm-mem observe -lead webkit-proxy-privacy-<feature>-<build> \
  -surface WebKit-proxy-privacy \
  -strategy privacy-policy-differential \
  -outcome leaked \
  -class privacy-bypass \
  -method runtime-trace \
  -location "WebKit:<feature network path>" \
  -evidence <network-log-bundle.txt> \
  -note "baseline request used proxy/relay; <feature> emitted direct DNS/IP egress for run_id=<uuid>; target_flag=not_applicable"
```

Record a bounded sibling:

```sh
./bin/appleworm-mem observe -lead webkit-proxy-privacy-<feature>-<build> \
  -surface WebKit-proxy-privacy \
  -strategy privacy-policy-differential \
  -outcome parsed \
  -class privacy-bypass \
  -method runtime-trace \
  -location "WebKit:<feature network path>" \
  -note "<feature> inherited proxy policy; server logs show only proxy/relay egress for run_id=<uuid>"
```

## Evidence Anchors

- Mysk, "IP and DNS Leaks in WebKit Affecting Proxy Browsers and Apple iCloud Private Relay" (2026-08-04): reports DNS prefetching, WebAuthn Related Origin Requests, and WebTransport bypassing WebKit proxy configuration and iCloud Private Relay, with direct DNS/IP exposure.
- Malwarebytes, "Apple WebKit vulnerabilities reveal your IP address, despite Private Relay" (2026-08-06): summarizes the same three mechanisms and notes the impact on Safari Private Relay and WebKit-based proxy browsers.
- Apple Support, "About iCloud Private Relay": documents the privacy expectation that Safari web requests are sent through relays so the destination website does not learn the user's real IP address.
