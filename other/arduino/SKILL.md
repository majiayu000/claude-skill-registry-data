---
name: arduino
description: Arduino sketches and Wiring API. Use for Uno, Mega, Nano, and compatible boards.
---
## Workflow

1. Confirm board, voltage (3.3 V vs 5 V), and programmer.
2. Prefer official or well-known libraries already in the project; do not pile random GitHub forks.
3. Use `setup()` for pinMode and bus begin; keep `loop()` short or use timers for fixed-rate control.
4. Prefer non-blocking patterns (millis state machines) over long `delay()` in control code.
5. Share ground with peripherals; level-shift when voltages differ.

## Pins and buses

- Digital / PWM / analog as labeled on the board silkscreen.
- I2C: SDA/SCL with pull-ups on the bus (often onboard).
- SPI: MOSI/MISO/SCK + chip select per device.
- Serial: watch USB-serial vs hardware UART conflicts on some boards.

## Motors

Drive motors through a driver (H-bridge, stepper driver, ESC). Never sink motor current through GPIO pins.
