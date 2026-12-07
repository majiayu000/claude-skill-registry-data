---
name: automotive-protocols
description: Orientation on protocols above and beside CAN used in vehicles - ISO-TP (15765-2), UDS (14229), J1939, CANopen, XCP/CCP, AUTOSAR ARXML, LIN, FlexRay, automotive Ethernet/SOME-IP. Use when scoping roadmap items, planning decode beyond DBC signals, or answering domain questions.
---

# Automotive protocols map

| Topic | Essentials | Relevance to CANdb Studio |
|-------|-----------|---------------------------|
| **ISO-TP** (ISO 15765-2) | Segments payloads > single frame. PCI high nibble: `0` single (SF), `1` first (FF), `2` consecutive (CF, SN 0-15 wrap), `3` flow control (FC: status CTS=0, WAIT=1, OVFLW=2; BS; STmin). CAN FD uses escape lengths. | Reassembly layer needed before diagnostics decode; common in logs. |
| **UDS** (ISO 14229) | Request SID; positive response SID+0x40; negative `0x7F SID NRC`. Common: 0x10 session, 0x11 reset, 0x14/0x19 DTC, 0x22/0x2E data by identifier, 0x27 security access, 0x28 comm control, 0x31 routine, 0x34/0x36/0x37 transfer, 0x3E tester present. NRC 0x78 = response pending. | Future "diagnostics trace" view; **never transmit** UDS writes/flash without explicit, reviewed safety design. |
| **SAE J1939** | 29-bit ID = priority(3) + EDP/DP + PF(8) + PS(8) + SA(8); PGN derived (PDU1 vs PDU2); transport protocol BAM/RTS-CTS; SPN/PGN DBC conventions (`VFrameFormat`). | Heavy-duty/off-highway users; DBC dialect handling. |
| **CANopen** | COB-ID function codes (NMT, SYNC, EMCY, PDO, SDO, heartbeat), EDS files. | Industrial niche; lower priority. |
| **XCP / CCP** | Calibration/measurement over CAN/Ethernet; A2L description files. | Calibration persona; A2L is a possible future import. |
| **AUTOSAR ARXML** | System description with CAN clusters, PDUs, signals; E2E protection profiles, secured PDUs. | Import/export between ARXML and DBC is a frequent real need; round-trip loss must be reported. |
| **LIN / FlexRay** | LDF files; FIBEX. | Out of current scope; keep domain model extensible. |
| **Automotive Ethernet** | SOME/IP, DoIP, TSN; PCAP logs. | Out of scope now; log-format layer should not assume CAN-only. |
| **E2E / counters / CRC** | Alive counter + CRC profile per message in many OEM DBCs (attributes). | Decode should *flag* counter/CRC mismatches, not hide them. |
| **Logging/analysis formats** | BLF, ASC, MF4 (ASAM MDF4), TRC, candump, PCAP(NG) | See `blf-and-log-formats`. |

When a question depends on OEM-specific behaviour, say so and ask for a trace or a CANdb++/ARXML export instead of guessing.
