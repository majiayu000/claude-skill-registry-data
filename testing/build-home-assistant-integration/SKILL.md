---
name: build-home-assistant-integration
description: Develop, test and release custom Home Assistant integrations distributed through HACS, covering config flows, coordinators, entities, recorder statistics, version pins and releases. Exclude operating, auditing or configuring a live Home Assistant instance.
---

# Build Home Assistant Integrations

Read the repository's `AGENTS.md`, `manifest.json`, `hacs.json` and tests first.
Follow Home Assistant developer docs and release notes for the pinned version.

## Setup & Coordinator

- Store per-entry objects in `entry.runtime_data` rather than `hass.data`.
- Pass `config_entry=entry` to `DataUpdateCoordinator`.
- Derive config entry, device and entity unique IDs from stable source
  identifiers (never display names, changeable hosts or list positions); share
  a helper where multiple entities share the scheme. Changing an ID or config
  entry schema requires a migration in code.

## Config Flows

- Prevent duplicates with `single_config_entry: true` in `manifest.json` for
  single-entry integrations, or `async_set_unique_id` with
  `_abort_if_unique_id_configured` otherwise. Finish reauth and reconfigure
  steps with `async_update_reload_and_abort`, checking
  `_abort_if_unique_id_mismatch` unless identity intentionally changes.
- Share connection validation across user, reauth, reconfigure and options
  steps, and test flow paths that risk data loss or block reauthentication.

## Entities

- Set `_attr_has_entity_name = True` and a `translation_key`; keep names and
  state labels in `translations/en.json` and icons in `icons.json`.
- Mark versions, uptime, counts and supporting values with
  `EntityCategory.DIAGNOSTIC`.
- For `SensorDeviceClass.ENUM`, declare every `options` value with a translated
  state and map unknown values to `None` (unlisted states error).
- Match `state_class` to meaning (`MEASUREMENT`, `TOTAL` / `TOTAL_INCREASING`,
  or none for text, ENUM, timestamps or non-statistical values) and check
  device-class unit compatibility.

## Recorder Statistics

- When importing external statistics, use a domain-prefixed `statistic_id`,
  continue sums from `get_last_statistics` via the recorder executor and never
  overwrite existing history with incomplete or failed data. Add no recovery
  path for a state the user can fix with an existing action.

## Pins & Release

- Set the minimum Home Assistant version in `hacs.json` and keep
  `pytest-homeassistant`, the test Python version and `manifest.json`
  requirements compatible with it.
- Run `mise run check` locally; required CI (including HACS and Hassfest) must
  pass for the release revision.
- Release steps:
  1. Bump `version` in `manifest.json` in a release commit.
  2. Tag `v<version>` and push the tag.
  3. Run `gh release create v<version>` noting user-visible changes, any
     minimum Home Assistant version bump and verification performed.
