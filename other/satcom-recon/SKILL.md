---
name: satcom-recon
description: "SATCOM: VSAT/modem management planes, passive SDR reception"
---

# Satellite communications (SATCOM) recon and testing

A SATCOM assessment has two complementary paths: **(1) IP-reachable management planes of ground equipment** (closest to conventional pentesting, high yield) and **(2) passive RF capture and demodulation of downlinks** (needs SDR hardware; exposure/intelligence oriented). This skill organizes both under a **granted authorization**.

---

## Boundaries and prohibitions (the agent must read these; violating them is out of scope)

| Area | Allowed | Forbidden |
|---|---|---|
| **RF** | **Passive reception / IQ recording / downlink demodulation** (in permitted bands, inside the authorization) | **Transmitting any signal toward the satellite/uplink**; jamming, replaying uplinks |
| **GNSS** | Analyzing, detecting the impact of spoofing/jamming | Actually transmitting GPS/GNSS spoofing signals (illegal in most jurisdictions; can endanger aviation/maritime safety) |
| **Content** | Analyzing signaling, exposure, plaintext configuration | Decrypting/leaking third-party private communications; violating local wiretap/privacy law |
| **Management plane** | Conventional pentesting of authorized VSAT/modem management ports | Any testing of unauthorized operator/third-party terminals |

> ⚠️ **Legal red line**: transmitting on satellite bands generally requires a license; unauthorized transmission (including GNSS spoofing, uplink jamming/replay) is illegal in most countries and can endanger real aviation/maritime/emergency systems. This skill **only receives, only analyzes, only tests management planes** by default. Any TX/spoof/replay requires explicit written authorization in a shielded/controlled environment.

---

## Path A: ground-equipment management plane (priority; conventional pentesting)

VSAT/satellite modems and ground-station equipment (iDirect, Hughes HN/HT, Gilat, Comtech, Newtec, BGAN/Inmarsat terminals, ...) usually expose an **IP-reachable management plane** — the most realistic attack surface, handled like any internal web pentest:

```bash
# Identify the device and management services (web/SNMP/telnet/SSH/proprietary ports)
nmap -sV -p 22,23,80,161,443,8080 <MODEM_IP>
# SNMP often uses public/private; model, firmware and config can be read out
snmpwalk -v2c -c public <MODEM_IP> system 2>/dev/null | head
```

Focus:
- **Default/weak passwords** (admin/admin, admin/iDirect, installer, ...), unauthenticated status pages, known CVEs for the firmware version.
- Run the **api-recon** skill against the management web UI, then assess with standard web methodology (auth bypass, command injection, config download).
- Config backups often contain satellite parameters, routes, SNMP communities, next-hop internals — high-value information disclosure.
- Many terminals expose the management port to the internet (locatable in mapping data by favicon/banner fingerprints) — that alone is often a finding.

> The VSAT/BGAN **link budget and RF parameters** (frequency, symbol rate, modulation) can be read from the management plane — use them to guide passive reception in path B instead of trial-and-error scanning.

---

## Path B: SDR passive capture and demodulation (needs hardware)

Hardware: RTL-SDR (L-band can receive Iridium/Inmarsat/AIS/ADS-B with a suitable LNA/antenna), HackRF/USRP (wider), appropriate antenna and LNA. Software is mostly apt/pip installable on Kali/Linux.

### B1 — Spectrum and recording

```bash
rtl_sdr -f 1626000000 -s 2048000 -g 40 iridium.iq      # record IQ (example: L-band near the Iridium uplink)
# or use gqrx / SDR++ for visual tuning, inspectrum to view IQ constellation and burst structure
```

### B2 — Demodulate per protocol (downlink/broadcast, passive)

| System | Band / carrier | Common tools | What you can see |
|---|---|---|---|
| **Iridium** | 1616–1626 MHz | `gr-iridium` + `iridium-toolkit` | frames/signaling, some plaintext pager messages (exposure analysis) |
| **Inmarsat STD-C / AERO** | L-band ~1.5 GHz | `scytale-C`, `JAERO` | EGC safety net / fleet broadcast, airborne ACARS-over-satellite |
| **VSAT (DVB-S/S2 downlink)** | Ku/C band (needs a dish + DVB card) | `TSDook`, GSExtract-like | encapsulated IP streams may be plaintext — the classic "satellite link leak" surface |
| **AIS (maritime)** | 161.975/162.025 MHz (incl. satellite) | `AIS-catcher`, `rtl-ais` | vessel position/identity (exposure/tracking analysis) |
| **ADS-B (aviation)** | 1090 MHz | `dump1090` | aircraft position/identity |
| **ACARS** | VHF 131 MHz / satellite | `acarsdec`, `JAERO` | airborne text messages |
| **Weather satellites** | 137 MHz (APT) / L (HRPT) | `SatDump` | imagery (a harmless target to validate the receive chain) |

Method: first receive a NOAA/METEOR weather satellite with SatDump and get an image to confirm the antenna/gain/sampling chain works, then demodulate the target system. Demodulated signaling/plaintext feeds the **exposure and data-leak assessment**; no private-content decryption involved.

### B3 — GNSS (analysis/detection only)

- Analyze the **impact surface of GPS/GNSS spoofing and jamming** (does the device have anti-spoofing, does it blindly trust NMEA).
- **Do not transmit** spoofing signals. If the authorization genuinely requires anti-spoof validation, use a licensed signal simulator inside a screened room, executed by RF/hardware professionals — this skill does not guide actual transmission.

---

## Deliverables

- Management-plane findings (default passwords, unauthenticated pages, CVEs, config leaks) each as a `report_finding`, plus `insert_assets` for the modem/ground-station IPs, services and management endpoints.
- RF-side output: the list of received systems, demodulatable signaling types, presence of plaintext IP/sensitive broadcasts (exposure conclusions), noting receive conditions and limits; keep raw IQ and decoded content as evidence without leaking third-party private communications.
- Clearly separate "IP-reachable management-plane vulnerabilities" (regularly fixable) from "RF exposure" (usually design/encryption gaps; fixing touches the link layer).
