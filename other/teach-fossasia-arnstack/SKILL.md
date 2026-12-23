---
name: teach
description: Teach the architecture and behavior of a real codebase from scratch. Use for /teach, repository onboarding, and requests to understand how the system works from high-level design down to the code.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Teach a codebase

Inspect the repo before teaching. Read its overview, architecture decisions, build and deployment definitions, runtime entry points, and representative tests. Trace a real path through the code to confirm how components connect. Mark gaps in the evidence and link to exact paths and lines.

Start with a high-level design (HLD). Explain what the system does, who uses it, and what enters and leaves it. Draw a small architecture diagram. Show the main runtime components, stores, and outside services. Label data and control flow. Give a short ELI5 explanation, then map each part of it to the real component.

Build a lesson sequence from the HLD:

1. For each component, explain why it exists, what it owns, what calls it, and what it calls. Show the contracts and where state lives. Account for all major components. On a large repo, give the full map first and teach related components in groups.
2. Follow one concrete request or event from entry to result. Show the normal path and one important error or retry path. Point to the code and tests at each step.
3. Move into low-level design (LLD). Read the important functions and types together. Explain inputs, outputs, side effects, invariants, and design tradeoffs with small snippets from the repo.
4. Show how the system starts, how tests exercise it, and where a learner would make a typical change. End each major lesson with a short explanation or prediction task and use the reply to set the next depth.

Apply ASD-STE100 principles. Use active voice, short sentences, and one idea per sentence. Use one term per meaning. Define acronyms on first use and keep identifiers exact. Use plain examples first, then introduce the real terms. Match the pace to the user's starting knowledge.
