---
name: sensor-onboarding
description: Use when onboarding a sensor feed for a robot or other embodied device, or aligning simulation and hardware feedback. Inventory the device, export observation metadata, check timestamps, clock domains, frames, units, calibration identifiers and status, then produce an evidence-backed onboarding record. 适用于新传感器接入与仿真/真机反馈对齐；不执行硬件运动。
license: MIT
---

# Sensor onboarding

Turn a new sensor feed into a reviewable observation record. The companion Embodied Feedback Harness checks **recorded JSONL metadata only**. It cannot replace a ROS 2 runtime check, TF inspection, physical calibration, or safe-motion validation.

## Workflow

1. Inspect the actual source, driver configuration, and device documentation. Record model, connection, message type, rate, sample clock, receive clock, `frame_id`, unit, calibration file or model, and device state. Mark missing facts as unknown; do not invent them.
2. Read [the portable Core Edition contract](references/observation-contract.md). Export a short UTF-8 JSONL metadata recording. Leave raw images, scans, point clouds, and actuation data in their original channels. Preserve distinct clock IDs when clocks differ.
3. If a clone of [the source repository](https://github.com/ianhequn/agent-home-robot-hub) and Python 3.10+ are available, run `python -m feedback_harness validate <recording.jsonl> --expected-frame <frame> --expected-unit <unit>` **from the repository root**. Read the exit code and every issue in the JSON report. If the validator is unavailable, mark this check as not run rather than claiming a pass.
4. For physical hardware, compare known directions, distances, or poses with observations. Check TF, calibration, mounting orientation, and units. A metadata pass is not evidence that the physical input is correct.
5. Produce an onboarding record with data source and version, device conditions, exact command, report, physical cross-check, unresolved issues, and the status of each claim. Call a capability verified only when the evidence supports it.

## Boundaries

- Never infer navigation, grasping, or other abilities from a sensor name or degrees of freedom.
- Do not generate or execute motion commands. Control capability requires separate task and safety validation.
- If the report shows `CLOCK_MISMATCH`, investigate clock conversion or synchronization. Do not rewrite timestamps to hide it.
- The recognized `sensor_type` labels are schema labels, not implemented hardware drivers.
