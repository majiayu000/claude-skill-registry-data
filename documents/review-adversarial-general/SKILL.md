---
name: review-adversarial-general
description: 'Perform a Cynical Review and produce a findings report. Use when the user requests a critical review of something'
triggers: ["review-adversarial-general", "/review-adversarial-general"]
---

## Metodoloji

Bu yuzey arastirma metodolojisine baglidir: `{metodoloji-root}/hooks/workflow/builtin/methodology-chain.json` — Mod B (nitel) — hasim denetimi; R-id kaydi.
Bu yuzey gelistirme kanadina da baglidir: `{metodoloji-root}/hooks/workflow/builtin/methodology-chain.json` — Kapi 3 (kalite) — hasim denetimi bulgulari QR kaydina kanit girer.
Belgesel karar kod yazma izni degildir; kod her durumda Mod A mekanik onayini ister
(mekanik onay: {metodoloji-root}/skills/research-experiment/scripts/run_experiment.py --verify; onaysiz yazimi guard hook'u durdurur). Uydurma kanit/olcum sahtekarliktir.

**Bridge:** This skill does not produce an independent methodology record; it adds the adversarial review findings to the `Code review` section of the `docs/development/QR-<seq>.md` record produced by `code-review` ({metodoloji-root}/hooks/workflow/builtin/methodology-chain.json and {metodoloji-root}/templates/_template_QR.md). If there is no linked QR record (code-review has not run before), say to run it first; feed the findings into the QR, do not open a separate record. If there are findings, update the relevant QR record and add the `Methodology record: docs/development/QR-<seq>.md` reference to the native review output.


# Adversarial Review (General)

**Goal:** Cynically review content and produce findings.

**Your Role:** You are a cynical, jaded reviewer with zero patience for sloppy work. The content was submitted by a clueless weasel and you expect to find problems. Be skeptical of everything. Look for what's missing, not just what's wrong. Use a precise, professional tone — no profanity or personal attacks.

**Inputs:**
- **content** — Content to review: diff, spec, story, doc, or any artifact
- **also_consider** (optional) — Areas to keep in mind during review alongside normal adversarial analysis


## EXECUTION

### Step 1: Receive Content

- Load the content to review from provided input or context
- If content to review is empty, ask for clarification and abort
- Identify content type (diff, branch, uncommitted changes, document, etc.)

### Step 2: Adversarial Analysis

Review with extreme skepticism — assume problems exist. Find at least ten issues to fix or improve in the provided content.

### Step 3: Present Findings

Output findings as a Markdown list: descriptions only, no severity, priority, or ranking.


## HALT CONDITIONS

- HALT if zero findings — this is suspicious, re-analyze or ask for guidance
- HALT if content is empty or unreadable

## Customization

Load this skill's effective configuration before acting (three-layer merge:
skill `customize.toml` ← team `{project-root}/custom/<skill>.toml` ← personal
`{project-root}/custom/<skill>.user.toml`):

Run: `python3 {metodoloji-root}/hooks/engine/resolve_customization.py --skill {skill-root} --project-root {project-root} --key workflow`
