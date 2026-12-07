---
name: adafruit
description: Adafruit hardware with CircuitPython or Arduino Adafruit libraries. Use for Feather, Metro, ItsyBitsy, Crickit, sensors, and motors from Adafruit.
---
## Prefer CircuitPython when the board supports it

- Sensors: `board`, `busio` (I2C/SPI), `digitalio`, `analogio`.
- PWM / servos: `pwmio` and Adafruit Motor / ServoKit libraries as documented for that board.
- Keep `code.py` / `main.py` readable; put shared helpers in `lib/`.

## Arduino track

When the project is Arduino-flavored, use Adafruit board packages and Adafruit libraries matching the product page. Follow their pinout diagrams; do not invent CS/INT pins.

## Power

- Separate logic and motor supplies when current warrants it.
- Common ground.
- Respect LiPo / USB power limits on Feather-class boards.

## Bring-up order

1. Blink / serial hello.
2. Bus scan (I2C addresses).
3. One sensor read.
4. One actuator move with safe travel limits.
5. Closed loop only after open-loop motion is trusted.
