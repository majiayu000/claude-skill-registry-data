---
name: bench
description: Walk one hardware action on a physical board, from preflight to operator acknowledgement, the action itself, and the lab record.
disable-model-invocation: true
argument-hint: "/bench <action> [artifact]"
allowed-tools: "Read, Grep, Glob, Bash, Write, AskUserQuestion"
---

## Overview

Runs one acknowledged hardware action and writes its record. It follows [`../../standards/bench-evidence.md`](../../standards/bench-evidence.md), which is read first.

## When to Use

Run it to flash firmware, program an FPGA, take a serial capture, read an identity, or run a power-cycle test. One invocation is one action; a second action is a second invocation.

| Invocation | Action |
|-----------|--------|
| `/bench preflight` | Everything up to the acknowledgement, and nothing that reaches the board |
| `/bench program <artifact>` | Program logic with one artifact |
| `/bench flash <artifact>` | Flash firmware with one artifact |
| `/bench capture <seconds>` | Take one serial or logic capture |
| `/bench verify` | Record what the operator observed for the last programmed artifact |

## Process

1. **Read.** The bench standard, the project's instruction files, and its operations documents. The project's procedure wins on the steps; the standard wins on the record.
2. **Preflight, passive only.** Run the project's own preflight and detection commands. Collect board revision and serial, bodges, source commit and dirty state, tool and version, interface, and each artifact's path, size and SHA-256. Compare the artifact's identity with the source. A missing field is asked for, never assumed.
3. **Check the board's state.** Ask the operator for power, cables, peripherals, and what was last programmed. Never assume the state an earlier session left.
4. **State the one step.** Device, artifact, digest, the exact command, what the operator must do, and what would happen on failure. Then stop and wait.
5. **Wait for the acknowledgement.** The operator acknowledges that step in the conversation. This skill never writes the acknowledgement, never adds an acknowledgement flag before it, and never treats an earlier one as covering this step.
6. **Run that command once.** The guard's confirmation shows the same device and digest; a difference stops the run. Capture the full output to a file in the local workspace.
7. **Judge the result.** The tool's own verify line decides `programmed`. A timeout, a lost acknowledgement or a missing marker is `unknown`, and the board is read back before anything else.
8. **Stop after a failure.** Report it and wait. A retry is a new step 4.
9. **Verify at run time, as its own step.** Power cycle by the operator, identity read back from the running board, then the behavior claimed, with the number of attempts and successes.
10. **Write the record.** One Markdown file per action under the project's local workspace, in `bench/`, with every field of the standard. Name the kind of claim: `simulated`, `programmed`, or `verified`. Publish it only when asked.

## Rules

- A fuse write and a full erase are handed to the operator as one line. They are never run here.
- Never infer a port, add `sudo`, or combine two programming operations.
- Never edit an earlier record. Append a correction with its own time, read from `date -u`.
- One session drives one board.

## Common Rationalizations

| Thought | Answer |
|---|---|
| The operator said ready a minute ago | That covered that step. Ask again |
| It failed on the cable, so a retry is the same step | The first attempt changed the board's state |
| The write verified, so it works | It is programmed. Verified needs a power cycle and an observation |
| The digest is obviously the same file | Compute it in this session |

## Red Flags

- An acknowledgement flag in a command before the operator answered
- A record with no digest, or a digest copied from another record
- The word `works`
- A second command appended to the acknowledged one

## Verification

- [ ] Every record field is present or marked missing
- [ ] The digest in the record matches the artifact on disk
- [ ] The command in the record is the one that ran
- [ ] The claim's kind matches its evidence
- [ ] The record is in the local workspace and not in git

## Related skills

- `/test` for host and simulation suites, which reach no board.
- `/investigate` for finding the cause of what the bench showed.
