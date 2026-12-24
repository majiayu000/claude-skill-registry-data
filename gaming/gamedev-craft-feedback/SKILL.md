---
name: gamedev-craft-feedback
description: "Build game hit-stop, screen shake, hit feedback, low-resource warnings, attention cues and reduced-effects behavior. Use for late alarms, flicker, sensory overload or unclear consequences."
---

# Make feedback match state

**New system.** Identify the authoritative event, the earliest useful response and what must remain readable after the effect ends. Assign persistent state to a readable marker and transient feedback to a change. Reserve distinct shapes, text or patterns for meanings that players must distinguish without color or sound.

**Existing system.** Replay a real damage or resource trace. Record state before and after each event, presentation time and the next possible player action. If an alarm first appears on the fatal hit, estimate incoming loss over a realistic reaction window. Segment by encounter, defenses and difficulty. A one-shot hazard may need an advance warning instead.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Hit-stop.** In single-player, pause the rules steps by hit weight while particles and the interface keep moving. Start near 0.04 to 0.05 seconds for a light hit, 0.075 to 0.09 for a heavy one and 0.12 for a kill. Take the longest of overlapping stops rather than adding them. While stopped, stop filling the step accumulator and zero it afterwards so nothing catches up in a burst. In networked play keep the rules running and freeze only the attacker's own view.
- **Shake and numbers.** Drive shake from trauma squared on smooth noise that decays over time. Draw damage numbers and the HUD without it. Skip shake while a menu is open and for events off screen.
- **One bright core per hit.** Give one target of a swing the full impact and the others a small spark. Draw allies' effects at reduced strength when the screen is busy, and drop ambient particles before gameplay effects.
- **Choose the warning threshold from damage data.** If 90% of hits remove up to 31% of health, an alarm at 25% often arrives with the fatal blow. Entry at 35% with exit at 39% worked in that case. Drive the screen edge, bar and sound from one beat, quickening from one beat every 1.2 seconds to one every 0.75 as danger rises. Cap flashes at 2 to 3 per second and give visual and audio sliders that reach zero.
- **Hidden sources.** Place an edge marker on the line toward an unseen threat and flare it during the wind-up, in the danger color and never the tutorial color.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: the hysteresis sequence under Stabilize the signal, redone with your chosen thresholds, the flash rate over a sliding window and no catch-up after hit-stop. Then run the checks in the last section and return the change with its evidence.

## Stabilize the signal

- For a resource that falls toward danger, enter at or below a chosen threshold and exit at or above a higher recovery threshold. Inside the band retain the previous state. Define behavior on initial load, maximum changes, death and respawn.
- Example only. With entry at 20 and exit at 25, values 26, 20, 22, 19, 25 yield off, on, on, on, off. Play the alarm once on entry. Choose the band from observed fluctuations and opportunities to act.
- Align impact sound, pose, marker and optional haptic response with confirmed events. Coalesce simultaneous hits without hiding the total cost. Prevent duplicate presentation on replay or reconciliation.
- Share timing for related attention marks where useful. Limit their combined area and intensity. Provide a steady, motion-free path that conveys equivalent information. Avoid flashing as the sole channel.

## Test composition

Capture the busiest overlap with all layers visible. Check repeated threshold crossings, muted audio, low contrast backgrounds, paused state, reduced motion and a color-independent read. For flash review, assess the composed output over sliding time windows under applicable platform guidance. For web games consult [WCAG 2.2 on flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html). A per-effect count alone cannot establish compliance.

Return the state trace, missed and repeated warnings, and any checks requiring hardware or specialist review.
