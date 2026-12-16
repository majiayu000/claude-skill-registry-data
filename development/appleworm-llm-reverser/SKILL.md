---
name: appleworm-llm-reverser
description: >
  Use LLMs plus disassembly/decompilation tools to recover source-like structure from Apple
  binaries. Use when you need to understand a closed-source parser, daemon, or framework leaf
  and manual reversing would be slow.
---

# LLM-as-Reverser Pipeline

Brandon Azad's observation: closed-source software is no longer a real barrier. LLMs + reversing tools can recover source-like structure from binaries. This skill makes that systematic.

## When to use

Use this pipeline when:
- You need to understand a parser leaf in a closed-source Apple framework.
- Manual reversing is the bottleneck and the function is incidental to your main avenue.
- You want to compare a binary behavior to source-like intent.

Do **not** use it when:
- The bug is a deep logic bug in a complex state machine (LLMs struggle here; manual reasoning wins).
- You are tempted to trust the LLM output without runtime validation.

## Pipeline

### Step 1: Extract the binary slice
```bash
# Function disassembly
rtk otool -tV /System/Library/Frameworks/<...>.framework/Versions/A/<...> | grep -A200 "_<FunctionName>:"

# Decompilation (if available)
rtk decomp -func <FunctionName> <binary>

# Cross-references
rtk nm <binary> | grep <FunctionName>
rtk rg "<string_constant>" /System/Library/Frameworks/<...>
```

### Step 2: Build context
Feed the LLM:
- Function disassembly or decompilation
- Surrounding struct/type definitions (from headers, dyld cache symbols, or recovered types)
- Known call graph and how the function is reached from the boundary
- The specific question: "What does this function do with field X?" or "Where is the length check?"

### Step 3: Ask focused questions
- "Summarize this function in 3 sentences."
- "Identify the trusted length/count/index field and any bounds checks."
- "List the caller functions and whether they validate the input."
- "Compare this function to a reference implementation of format Y."

### Step 4: Validate
- Run the suspected path in a debugger or in-process harness.
- Confirm the field behaves as the LLM described.
- If the LLM claimed a check exists, craft an input that should be blocked and verify it is blocked.
- If the LLM claimed a check is missing, craft a trigger and verify it reaches the bug.

## Output format

Record in the lead workspace:
```
[llm-reverse] binary:function
[llm-reverse] question: ...
[llm-reverse] answer: ...
[llm-reverse] validation: confirmed / refuted / unverified
[llm-reverse] evidence: <path to log/ips>
```

## Integration with fuzzing

The LLM reverser should feed directly into `skills/appleworm-fuzzing-anchor-gate/SKILL.md`: once the LLM identifies the trusted field, you have the anchor needed to start a valid fuzz campaign.

## Caveats

- LLMs hallucinate struct layouts and offsets. Treat them as hypotheses until verified with `sizeof`, `offsetof`, or a runtime probe.
- Symbol-stripped binaries give worse output. Use dyld cache symbols and string references to anchor the LLM.
- Do not paste large binaries whole; extract the relevant slice and use `rtk` to compress.
