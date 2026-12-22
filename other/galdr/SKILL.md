---
name: galdr
description: "Use the local MIT galdr CLI for time-ordered, deterministic signal evidence about a recording: harmonic pull, tonal anchor, chroma motion, foreground pitch-track evidence, resonance, roughness, pressure and attention proxies, pattern breaks, and silence/re-entry structure. Use for structural hypotheses and evidence-grounded description; not listening, emotion measurement, or a quality score."
metadata:
  author: "USEAI"
  version: "1.0.0"
  license: "Apache-2.0"
  source: "https://github.com/sellemain/galdr"
  upstream_version: "0.8.0"
---

# galdr: Deterministic Listening Proxies

`galdr` is an MIT-licensed Python CLI for turning audio into time-ordered signal measurements and prompt packets. This is new USEAI wrapper guidance, not an upstream code copy. The CLI writes analysis files, so pass an explicit `--analysis-dir` outside the source tree and use a new path for each revision.

## Run locally

Prepared runtime: `D:\MusicSkill\.listening-runtime\Scripts\galdr.exe` (Python package 0.8.0).

```powershell
$galdr = "D:\MusicSkill\.listening-runtime\Scripts\galdr.exe"
$analysisRoot = "D:\MusicAnalysis\galdr"
& $galdr listen "reference.mp3" --name reference --analysis-dir $analysisRoot --no-catalog
& $galdr assemble reference --analysis-dir $analysisRoot --template none > "$analysisRoot\reference.evidence.txt"
```

To install elsewhere use the MIT Python package `galdr` in an isolated Python 3.11+ environment with `ffmpeg` available. Do not install into the system Python. `--template arc` asks for prose grounded in these proxies and is optional; inspect its data against the raw analysis before quoting it. `inner-ear` may call an external audio-capable model and is not used by this local workflow.

## Evidence, not felt experience

The output uses names such as “attention”, “pressure”, “pulse”, “body”, “weight”, “foreground line”, “resonance”, and “roughness”. They are **signal-derived proxies**, not measurements of a listener's attention, emotion, tension, or groove. “Foreground line” is pitch-track support, not proof of a vocal or instrument. “Pattern” and “pattern break” describe signal regularity, not the composer's form. Do not turn these labels into statements such as “the listener feels…”, “the chorus is catchy”, “warm analog sound”, or “this proves J.D.K. style”.

Read the timed evidence rather than only the title sentences. Report the metric name with its measured value/time, label it a proxy, and list alternative explanations. Use `music-listening` for independent repeatable feature checks and a human or admitted audio-language model for timbral or emotional descriptions.

## Use in composing and revising

1. Analyze a reference into a new analysis directory. Keep input path/hash, package version, parameters, and output path with the result.
2. Translate promising time ranges into a few testable decisions: try more or less density, a register or foreground shift, a section contrast, a clearer return. Do not copy numeric proxy values as if they were musical commands.
3. Compose explicitly with symbolic notes, instruments, performance, and mix. After rendering, analyze the render with the same CLI version and options into a separate directory. Compare timed changes and state what differs; do not subtract unrelated proxies to create a “similarity score”.
4. Ask the user to audition. These measurements cannot certify resemblance, preference, or quality.

## Limits and verification status

The upstream skill file targets Linux and macOS. On 2026-12-20, USEAI additionally installed PyPI `galdr==0.8.0` into the local Windows Python 3.12 runtime and successfully analyzed a synthetic 4-second WAV (`listen --name c-major` returned 0). That smoke test verifies local execution only; it does not establish accuracy on commercial music, nor support on other Windows machines. Avoid `inner-ear` and any cloud call in a local-only workflow. Python/pip transitive dependency licenses still apply when installing the package; USEAI bundles none of them.

## Related skills

Use `music-listening` for a separate direct feature report, `songsee` for visual charts when a vision channel exists, `audio-to-midi` for an editable transcription estimate, and `composition-studio` to turn decisions into rendered multi-part music. `music-composition` and `vocaler-music-skills` offer arranging and writing alternatives.
