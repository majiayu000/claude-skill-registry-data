---
name: arthava-feature-spec
description: Use alongside superpowers:brainstorming when the user describes a new Arthava feature or refactor in free-form language. Adds Arthava questions and the spec format (Bahasa Indonesia).
---

# Arthava Feature Spec

Extends brainstorming; never replaces its approval gate. Size the work with
`docs/agents/workflow.md`: no written spec for Small, short design in chat
for Medium.

Ask only what the request and the code leave open, one at a time:

- Which screens change, or is it a new one?
- New table/column/RPC, or existing data? Does it move money?
- Does it use Gemini (`lib/services/gemini_service.dart`)?
- Does it change a convention in `docs/agents/`?
- For a refactor: what must not change?

Write Large specs in **Bahasa Indonesia** (identifiers and paths as-is) to
`docs/superpowers/specs/`, with these sections when they apply, so each can
be handed over on its own:

- **Data:** schema, RLS, RPC, models, providers
- **UI:** screens, widgets, states
- **Testing:** unit, widget, E2E

Raise any conflict with `AGENTS.md` instead of guessing.
