---
name: verbal-tic
description: Korean AI-writing verbal-tic checklist and fact-preservation workflow powered by the standalone Lainholic/verbal-tic tool (CLI + zero-install web app). Use when auditing Korean drafts for stock AI clichés, translationese, marketing fluff, or verifying that numbers/links/quotes survive editing without distortion.
---

# verbal-tic (Korean Writing Checklist Skill)

A lightweight agent skill wrapper for [**Lainholic/verbal-tic**](https://github.com/Lainholic/verbal-tic) — an unofficial Korean-adapted derivative of [Zero Slop](https://github.com/manavmishra/ZeroSlop) (MIT, Copyright (c) 2026 Garage Capital Ventures; not affiliated or endorsed).

> **Not an AI detector.** This tool does not classify authorship. A low score does not prove human writing, and a high score does not prove AI generation. Use it strictly as a deterministic editing checklist before and after revision.

## Companion Tool & Zero-Install Web App
- **Repository (CLI + 150 Korean pattern groups)**: https://github.com/Lainholic/verbal-tic
- **Browser Web App (100% client-side, no server upload)**: https://lainholic.github.io/verbal-tic/

## Workflow (Agent Procedure)

### Step 1: Audit the Draft (Before Editing)
- If the user has `verbal-tic` cloned locally, run:
  ```bash
  python scripts/slopscore.py --explain draft.txt
  ```
- Otherwise, guide the user to paste the draft into the [verbal-tic web app](https://lainholic.github.io/verbal-tic/) or manually audit against the 8 core Korean verbal-tic categories:
  1. **Empty setup / scaffolding** (`~에 대해 자세히 알아보겠습니다`, `지금까지 ~에 대해 알아보았습니다`)
  2. **Translationese / abstract verbs** (`핵심적인 역할을 수행`, `~에 그치지 않고`, `선택이 아닌 필수`)
  3. **Formulaic contrasts** (`단순히 A가 아니라 B입니다`, `문제는 ~가 아닙니다`)
  4. **Manufactured drama / puffery** (`조용히 ~을 바꾸고`, `성장의 여정`, `완벽한 선택`)
  5. **Promotional / blog clichés** (`차별화된 경험`, `누구나 쉽게`, `도움이 되셨다면`)
  6. **Staged rhetorical pauses** (`그렇다면 왜 그럴까요?`, `답은 의외로 간단합니다`)
  7. **LinkedIn / newsletter preachiness** (`성공하는 사람들의 공통점`, `상위 1%가 하는`)
  8. **Chatbot residue** (`요청하신 주제로 정리해 보았습니다`, `추가로 궁금한 사항이 있으시면`)

### Step 2: Revise Without Inventing Facts
- Remove or rewrite **only** the flagged clichés into plain, concrete Korean.
- Preserve every original number, unit (`원`, `시간`, `ml`, `1만 원` / `10,000원`), English proper noun, quote, and URL verbatim.
- Follow the repository guardrails: present the proposed diff/revision before overwriting user files.

### Step 3: Verify Fact Preservation (`--fidelity`)
- Run the fidelity check between the original and revised drafts:
  ```bash
  python scripts/slopscore.py --fidelity before.txt after.txt
  ```
- Interpret exit codes honestly:
  - `0`: Extracted figures, English proper nouns, quotes, and links preserved with nothing added.
  - `1`: Source fact dropped or new unverified fact added — fix before delivery.
  - `2`: No checkable facts present in either text (`판정 불가`) — verify meaning manually.

## Honest Limitations & Verification Checklist
- **Known limits**: Korean proper nouns (names/brands/places) are not extracted by `--fidelity`; composite Korean numerals (e.g. `1만 2천 원`) are not normalized; polished AI drafts that avoid stock clichés will still score low.
- **Required output summary**: Always report (1) which phrases were changed, (2) before/after score or fidelity verdict, and (3) what was NOT checked automatically (logic, factual accuracy, nuance).
