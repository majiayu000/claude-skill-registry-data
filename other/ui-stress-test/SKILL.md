---
name: ui-stress-test
description: Stress-tests UEFN interface screens with realistic worst-case data and reports every break before fixing anything. Use for shops, inventories, leaderboards, mission panels and HUDs that look fine with demo data but may fail with long names, empty lists, huge counts or localized labels.
---

# UI stress test

## Result

A report of what breaks, ordered by severity, plus the exact fixture that produced each break. Every row names the field, worst-case value, observed result, deciding rule and fix location. The skill changes test data first and leaves the production screen untouched until the owner chooses fixes.

## When to use

- A screen was approved using clean demo data and needs a realism pass before release.
- Text, counts, lists or images come from players, DataTables or live services.
- The project adds localization, variable player names or user-generated labels.
- A widget works with one item but may fail with zero, one or a thousand.

**When not to use:** designing the look of a new screen (use `game-ui-designer`), reviewing motion (use `motion-review` or `motion-performance`), testing gameplay balance or network stress (use `soak-test` or `security-audit`), or checking world assets (use `asset-audit`).

## Workflow

1. Map the screen field by field. List every rendered value with its source, type, validation limit and optionality. Include counts, timestamps, badges, status text, button labels, tooltips, images and the list length itself.
2. Find real limits in Verse structs, DataTable schemas, API contracts and form rules. If no limit exists, mark the field unbounded and test a long but believable value; the missing limit is itself a finding.
3. Build one worst-case fixture that is plausible, not absurd. Use real naming patterns, the longest value the backend accepts and the upper bound of each numeric field. Spread different failures across the first visible rows instead of stacking them all into row one.
4. Add extra fixture states for empty, one item, a single item with a count of one, and the largest list the screen can reasonably show. These often break pluralisation and pagination even when the long-text case passes.
5. Feed the fixture through the same boundary as production data: a DataTable row, a Verse struct instance, a mock service or a test-only override. Do not hand-edit the widget tree to force a break.
6. Add a development-only switch between demo data and worst-case data: a temporary widget control, a debug input or a separate test map. Keep it out of shipping builds and record where it lives so the test can be repeated.
7. Inspect the screen at the real container size, the smallest supported resolution and the widest layout. Repeat with large UI scaling, the target language set and any RTL or high-density font case the project supports.
8. Check each failure signature: clipped text, squished icons, pushed-off actions, orphaned dashes, wrong plurals, raw formatting tokens, broken images, misaligned number columns, missing focus, scrolling that stutters and lists that never end.
9. Report before fixing. Use severity Broken, Ugly or Fragile, include the value that caused each result, and give a concrete fix. List separately what held up and the decisions that need the owner, such as wrap versus truncate or paginate versus virtualise.
10. Fix only on request. After each fix, flip every fixture state again and confirm both the worst case and the original demo still pass. Keep the fixture as a regression test unless the owner says to remove it; remove the visible switch before publishing.

## Errors (symptom, cause, remedy)

- **Worst case is nonsense data:** values were invented to break the layout. Use schema limits or believable examples.
- **Only long text was tested:** counts, empty states and missing optional fields were ignored. Run the full fixture set.
- **Break came from a manual widget edit:** data was injected past the production boundary. Move the fixture to the real data source.
- **Fix broke the demo view:** only the worst case was re-tested. Flip every state after each change.
- **Toggle reached a shipping build:** dev-only controls were not removed. Gate the switch and verify the packaged build.
- **Localised label still overflows:** the base language was used for sizing. Test with the longest supported translation and the real font.

## See also

`game-ui-designer`, `verse-ui-kit`, `ui-motion-decisions`, `motion-review`, `localization`, `tester`, `playtester`
