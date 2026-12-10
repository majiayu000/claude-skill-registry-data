---
name: validate-prd
description: 'DEPRECATED — consolidated into prd validate intent - this skill will be removed in v7 in favor of `prd`.'
triggers: ["validate-prd", "/validate-prd"]
---

# DEPRECATED — forwards to prd (validate intent)

This skill was consolidated into `prd`. It is retained as a thin compatibility shim so existing invocations by name and override files under the project's `custom/` directory keep working. New work should invoke `prd` directly — it detects create / update / validate intent from the conversation.

## On Activation

1. Resolve customization: `python3 {metodoloji-root}/hooks/engine/resolve_customization.py --skill {skill-root} --project-root {project-root} --key workflow` — use your harness-native shell tool with the command as given (no extra wrapper params). This picks up any `validate-prd.toml` and `validate-prd.user.toml` overrides in the project's `custom/` directory for the legacy fields (`activation_steps_prepend`, `activation_steps_append`, `persistent_facts`, `on_complete`).

2. Run one targeted config read — `python3 {metodoloji-root}/hooks/scripts/resolve_config.py --project-root {project-root} --key core.user_name --key core.communication_language` — and resolve `{user_name}` and `{communication_language}` from it (never a module dump).

3. Emit a deprecation notice to the user in `{communication_language}`:

   > Notice: `validate-prd` is deprecated and will be removed in a future release. It now forwards to `prd` with validate intent. To silence this notice and access the full new customization surface (`prd_template`, `validation_checklist`, `doc_standards`, `external_sources`, `external_handoffs`, `output_dir`, `output_folder_name`), migrate `custom/validate-prd.toml` to `custom/prd.toml` and invoke `prd` directly next time. Customization fields that were in this version still remain in the new version and will be respected if present in `custom/prd.toml`, but the new version also supports additional fields that you can take advantage of by migrating.

4. Invoke `prd` with the following context. Pass these as the activating context so `prd` honors them instead of resolving its own customization from scratch:

   - **Intent:** `validate` — skip `prd`'s usual intent detection step.
   - **Pre-resolved legacy customization** — use these in place of resolving from `prd`'s own `customize.toml` for the four legacy fields. For everything else (`prd_template`, `validation_checklist`, `validation_report_template`, `doc_standards`, `output_dir`, `output_folder_name`, `external_sources`, `external_handoffs`), use `prd`'s own defaults and overrides as normal:
     - `activation_steps_prepend` = the resolved value from step 1
     - `activation_steps_append` = the resolved value from step 1
     - `persistent_facts` = the resolved value from step 1
     - `on_complete` = the resolved value from step 1
   - **Original user input:** forward whatever the user said when invoking this skill verbatim (the target PRD path, etc.).

   `prd` takes the workflow from here. Do not execute any further steps in this shim.
