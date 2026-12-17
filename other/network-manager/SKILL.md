---
name: network-manager
description: Inspect network state and manage Wi-Fi and Bluetooth through Personal OS (NetworkManager, BlueZ) — interfaces, connections, routes, Wi-Fi scan/connect, Bluetooth devices. Use for connectivity problems or connecting devices.
---

# Network manager

```sh
pc net status --json
pc net interfaces --json
pc net connections --json
pc net routes --json
pc wifi status|scan --json
pc wifi connect <ssid>       # password is prompted / read from stdin, never an argument
pc wifi disconnect | on | off
pc bt status|devices|scan --json
pc bt pair|connect|disconnect <device>
pc bt on | off
```

## Rules

- Diagnose read-only first (status, interfaces, routes) before toggling radios.
- Turning Wi-Fi off or disconnecting may cut the user's (and your own remote) access:
  warn and get confirmation.
- Never put passwords in command arguments or logs.
