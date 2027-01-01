---
name: flash
description: This skill should be used when working with a physical Porthole board - "flash the board", "put this build on the device", "the board does not boot", "read the serial log", "set the clock", "restore the saves", "firmware build fails" - and when changing or bringing up code in apps/porthole/firmware.
---

# Flash and check a board

A board in use holds children's saves, and they exist nowhere else. Every rule here protects them.

## Never

- **Never bypass `make flash` or `make flash-release`** with `pio run -t upload` or esptool. Both targets use
  `tools/safe_flash.py` to back up **nvs and nvs2** together in the main checkout's private `local/nvs/`. They
  check the newest release run or downloaded on that board. An older build could lose progress.
- **Never set `ALLOW_OLDER=1`.** If it refuses, update the branch from `origin/main`.
- **Never write a `factory.bin` to a board in use.** It is the whole flash, saves included.
- **Never send `RESET` over serial** without the owner asking. It erases every profile.

## Flash

Start with a checkout up to date with `origin/main`. A `dev` build stays on the board until the next USB flash.
For a compatible preview that should still receive updates, follow the [test build instructions](../../../apps/porthole/README.md#build-and-flash).
Use `test-X.Y.Z` with the newest included release tag. A strictly newer release on the usual channel can replace
the preview and remove unpublished features.

1. `make -C apps/porthole firmware`. If PlatformIO itself misses a Python module, install it into its own environment:
   ```bash
   uv pip install --python ~/.local/share/uv/tools/platformio/bin/python pyyaml rich-click intelhex rich esp-idf-size "click<8.2"
   ```
2. Check `make -C apps/porthole flash-report` for room in a single OTA slot and the internal RAM budget.
3. When flashing is in scope, identify the board with `pio device list` and use `make -C apps/porthole flash PORT=<port>`.
   Either USB-C port works. If reconnecting fails after backup, follow the tool's instructions.
4. `make -C apps/porthole monitor PORT=<port>`. Expect `[porthole] boot`, then a line with the number of profiles.
5. Verify display and touch in play. For external media confirm the expected pack loads and perform the
   [sleep and remount check](../feature/SKILL.md#device-budget).

## A board that does not answer

- With a computer on its own USB port, or within 10 minutes of the last serial byte on the "USB to UART" port,
  the board goes dark but does not sleep.
- On the "USB to UART" port it does sleep once nobody talks to it. The port stays listed. `devctl.py` wakes it; from
  another tool send 64 newlines, wait 50 ms, then send `A` until it prints `[accel]`. The first bytes
  are lost. The glass stays dark, and the first press only lights it.
- For a debugging session run `devctl.py awake [hours]` (8 by default) first: no sleep on either port until it runs
  out or the board restarts. A plain charger never keeps the board awake.
- Do not reset the USB device from the computer. Touch the screen first, then replug the cable.

## Clock

Prefer Wi-Fi time sync in Clock. The RTC stores UTC. An authorized serial correction with `T<epoch>` takes local
wall-clock seconds in the board's chosen zone. Use the [example](../../../apps/porthole/README.md#wireless-update-limits)
only when the computer and board share a zone.

## Restore

- For a requested return to a published release, use `make -C apps/porthole flash-release VER=x.y.z PORT=<port>`.
- Restoring saves is a separate operation. Use a matched pair from `local/nvs/<mac>/` in the main checkout.
  The two stores go to different places, and a mix-up
  overwrites the start of the firmware: an `nvs-*.bin` at `0x9000`, an `nvs2-*.bin` at `0xFF8000`. This is the only
  use of esptool:
  ```bash
  pio pkg exec -p tool-esptoolpy -- esptool.py -p <port> write_flash <address> <copy>
  ```

## Report

Say what was seen and what was assumed. A clean build and log do not show that the picture or the touch works; someone
has to look. Serial `S` prints state, `M` frame times, `A` the motion sensor; `firmware/main.cpp` has the rest.

Before changing `firmware/`, read `apps/porthole/docs/platform/firmware.md` and `docs/hardware.md`. `platform/` is
shared by every app, so a change there needs all of them built.
