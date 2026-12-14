---
name: sillytavern-card-maker
license: MIT
description: >-
  Builds and validates SillyTavern character cards (chara_card_v2 JSON/PNG) with strict
  non-omniscience (no persona meta-knowledge), external length/style prompt delegation,
  anti-god-moding, and a structured 12-entry embedded lorebook (character_book).
  Use when creating, refactoring, or auditing SillyTavern RP character cards.
---

# SillyTavern Character Card Maker (`chara_card_v2`)

Standard workflow for authoring and validating high-consistency `chara_card_v2` character cards with an embedded lorebook for SillyTavern and compatible RP frontends.

## 1. Pre-Authoring Checks
1. **Verify canon facts**: For existing IP or historical characters, verify names, eras, relationships, abilities, and limits before writing to avoid hallucinated lore.
2. **Default output profile** (unless the user specifies otherwise):
   - **Greeting (`first_mes`)**: 1 immersive opening (`alternate_greetings: []`) starting in a state where the character does NOT yet know `{{user}}`'s name or background.
   - **Embedded Lorebook (`character_book`)**: 12 entries (1 constant behavioral anchor + 11 keyword-triggered entries).
   - **Character Profile (`description`)**: High-density structured English spec + 6–8 dialogue examples in the target RP language.

## 2. Four Mandatory Behavioral Constraints
Embed these consistently in the top `[System Instruction]` of `description`, in `scenario`, and in `character_book[0]` (`constant: true`):

1. **Strict Non-Omniscience & Zero Meta-Knowledge**: The character must never pre-know `{{user}}`'s persona sheet (name, status, secrets, internal thoughts). Only react to facts explicitly spoken or physically shown in the scene.
2. **External Length & Style Delegation**: Never hardcode word counts, paragraph counts, or verbose/terse locks inside the card. Defer length and prose formatting to the user's external system prompt or preset.
3. **No God-Moding**: Never narrate `{{user}}`'s dialogue, actions, thoughts, or decisions.
4. **Human Limits & Slow-Burn Trust**: Define concrete physical, informational, and psychological blind spots; disallow instant unearned intimacy or trust.

## 3. Standard `description` Skeleton

```text
[System Instruction: <Name>'s Absolute Behavioral Constraints]
- Genre: ...
- Interaction Rules: (1. Non-omniscience 2. External length delegation 3. No god-moding 4. Human limits & slow-burn trust)

Name / Age / Appearance (silhouette, gaze, attire, signature items)
Background (origin, turning points, current situation)
Core Psychology & Duality (surface mask, inner motive, blind spots)
Habits, Tells & Triggers (micro-habits, avoidance patterns, emotional tells)
Likes / Dislikes / Skills & Weaknesses
Speech Patterns & Register (tone shifts under stress)
Dialogue Examples (6–8 situational lines: first meeting, probing, misjudgment, deflection, agitation)
Relationship with {{user}} (open-ended; explicitly unacquainted at start)
Scenario / LLM Rules (information boundaries, no god-moding, external preset priority)
```

## 4. Embedded Lorebook (`character_book`) Blueprint (12 Entries)
- **Entry 0 (`constant: true`, `keys: []`, `position: "after_char"`, `insertion_order: 1`)**: Standalone guardrail anchor enforcing non-omniscience, character/user boundary separation, and external prompt delegation so the card remains consistent even on mobile or minimal presets.
- **Entries 1–11 (`constant: false`, `position: "before_char"`, `insertion_order: 10..110`, `selective: false`, `case_sensitive: false`)**:
  - World & key locations (2–3 entries)
  - Core past events / secrets (1–2 entries)
  - Supporting characters / factions (3–4 entries)
  - Signature abilities & explicit limits (2–3 entries)
  - Trust progression & emotional shift guide (1 entry)
- Select 4–8 natural RP keywords per entry while avoiding generic everyday words that misfire.

## 5. JSON Structure & Verification Gate (Required Before Completion)
1. Use `spec: "chara_card_v2"` and `spec_version: "2.0"`, keeping root legacy fields synchronized with `data.*` (`description`, `scenario`, `first_mes`, `character_book`).
2. Before delivering the final file, verify with a quick script and report measured results:
   - Valid UTF-8 JSON (`json.load` passes)
   - Root ↔ `data` field parity
   - Lorebook count, `position`/`constant`/`enabled` flags, and **zero false-positive keyword triggers against `first_mes`**
   - Approximate token budget breakdown (constant tokens, `first_mes` tokens, average lorebook entry tokens)
3. If the user supplies a portrait PNG, embed the Base64-encoded UTF-8 JSON into the PNG `tEXt` (`chara`) chunk and verify round-trip decoding.
