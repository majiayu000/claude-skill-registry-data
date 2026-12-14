---
name: add-feature
description: Use when adding a new feature or screen to Arthava end-to-end (model, provider, screen, navigation, tests).
---

# Adding a Feature

Read `docs/agents/ui.md` and `docs/agents/data.md`. Size the work with
`docs/agents/workflow.md` and get the design approved first.

1. **Schema** (if needed): `supabase-schema-change` skill.
2. **Model:** `lib/models/<name>_model.dart`; shape of
   `lib/models/transaction_model.dart`.
3. **Provider:** `lib/providers/<feature>_provider.dart`; start from the
   closest existing one. It owns the queries. Extract logic E2E must call
   into `lib/services/`.
4. **Screen:** `lib/screens/<feature>/<feature>_screen.dart`,
   `ConsumerStatefulWidget`, shared widgets only. Match one similar screen.
5. **Navigation:** open it as neighbors do; list it in
   `lib/screens/all_features/` when it belongs there.
6. **Tests:** model, provider logic, screen via `pumpApp`; E2E for backend.
7. **Verify:** analyze, test, `run-and-screenshot`.
