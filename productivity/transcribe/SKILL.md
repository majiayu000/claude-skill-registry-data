---
name: transcribe
disable-model-invocation: true
description: "Turn many audio files into text in one run on a GPU of a node, with the `transcribe` tool of the transcription kit. Use for a task of kind transcribe whose inputs are recordings."
---
Turn every recording a task hands over into text, in one run on one GPU, and leave the text as the run's file.

## Workflow

1. The recordings reach the run as files: an upstream task's files under `after/<task>/`, large files under `large/`. Name no file in the brief; the tool takes every audio file in the run's folder.
2. Run `transcribe` in the run's folder with the brief on standard input. It needs the GPU the node gave the run and fails without one.
3. Read `transcript.txt`: one `## <path>` section per recording. A recording the tool could not read stops the run with its path on standard error and no transcript; drop or replace that file and run again.

## Rules

- The tool contract, what the tool reads and leaves and how it fails, is [references/tool.md](references/tool.md).
- Before a node offers the tool, its keeper checks the installed program with `node scripts/check.mjs`; the node then runs its own proof on a GPU.
