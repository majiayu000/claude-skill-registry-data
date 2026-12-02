---
name: skill-validator
description: Checks a SKILL.md file for the required frontmatter fields and safety sections, so a growing pack stays structurally honest.
area: Meta
data_needs: none
---

# Skill Validator

Checks a SKILL.md file for the required frontmatter fields and safety sections, so a growing pack stays structurally honest.

## How to run

```bash
python3 scripts/skill-validator.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
