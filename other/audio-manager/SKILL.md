---
name: audio-manager
description: Control audio on the local machine through Personal OS (PipeWire/WirePlumber) — volume, mute, output and input devices, and media playback. Use for "turn it down", "mute", "switch to headphones" or "pause the music".
---

# Audio manager

```sh
pc audio status --json
pc audio volume get --json
pc audio volume set 30          # 0-100
pc audio volume up 10 / down 10
pc audio mute / unmute
pc audio output list --json
pc audio output set <id>        # pick an id from the list
pc audio input list --json
pc audio input set <id>
pc media status --json          # MPRIS players
pc media play|pause|next|previous|stop
```

## Procedure

- Read `pc audio status` first; volumes are percentages of the default sink.
- When switching devices, list them and match the user's words to a device name; ask if
  ambiguous.
- Avoid volumes above 100 unless the user asks explicitly.

Permissions: `audio.read` (default) and `audio.write` (must be granted for agents:
`pc permissions grant mcp audio.write`).
