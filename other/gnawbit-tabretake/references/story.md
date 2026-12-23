# Story authoring

Use `plan` output to select from up to 300 visible controls. `label` resolves
ARIA references and HTML labels; native select `options` provide labels, values
and disabled states. The plan's `name` remains the HTML attribute, not a
computed accessible name. This DOM inventory is not a complete accessibility
tree. Use the supplied `selector` when the intended locator is uncertain.

New captures avoid regenerated UUIDs in control locators. If an older story
still uses one, re-capture or choose a stable label, name or item selector.

For repeated list controls, scope the action to a single item, for example
`{ "action": "click", "within": "[data-id='alpha']", "role": "button", "name": "Open" }`.
Replay requires exactly one visible item and control. A capture with no stable
item identity saves `within: null`; unsupported native pickers (`color`, `date`,
`time`, `datetime-local`, `month`, `week`), file inputs, and unresolved iframe
interactions (when an iframe selector cannot be resolved reliably, times out, or
detaches during capture) save `focus` placeholders (`within: null`,
`matchText: "Manual step required: ..."`). For an unresolved iframe placeholder
(`Manual step required: iframe ...`), capture intentionally avoids falling back
to a top-document selector so replay cannot act on the wrong element; never
remove `within: null` to replay it without a verified `frame`—either set a
stable `frame` selector (or nested selector array) and restore the intended
step, or use a screen recording with `tabretake mark` when the iframe is
cross-origin or unresolvable. `preview`, `record`, `run` and `capture --run`
reject any `within: null`, `Manual step required:` placeholder,
`strictTarget: true` step with positional `nth` selectors, or legacy unscoped
list/table positional selector (`li`/`tr :nth-of-type`) before execution with
`CAPTURE_INCOMPLETE` and no rerun command. Edit those steps manually before
replaying; `init --auto` also skips unsupported native picker inputs instead of
generating `type` steps. For older captures that identify a list row only by its
position, replace the selector with a stable `within` item selector or recapture
that step.

```json
{
  "url": "https://your-app.com",
  "viewport": { "width": 1440, "height": 810 },
  "initialWait": 700,
  "tail": 1200,
  "steps": [
    { "action": "click", "role": "button", "name": "New project", "zoom": false },
    { "action": "waitFor", "selector": "input[name=project-name]" },
    { "action": "type", "selector": "input[name=project-name]", "value": "Launch", "caption": "Give it a name" },
    { "action": "click", "text": "Create project", "caption": "Your workspace is ready", "zoom": false },
    { "action": "waitFor", "text": "Launch" }
  ]
}
```

`initialWait`, `tail`, step `ms`, `pause` and `timeout` use **milliseconds**.
`posterAt` and `zoomDuration` use **seconds**. Validate with the packaged
[schema](../schemas/story.schema.json); unknown fields are errors.

| Action | Fields |
|---|---|
| `wait` | `ms` |
| `goto` | `url`, `pause` |
| `click`, `dblclick` | locator, optional `position` with `x` and `y` in CSS pixels from the padding-box corner, `pause`, `caption`, `zoom` |
| `hover` | locator, `pause`, `caption`, `zoom` |
| `focus` | locator, `pause`, `caption`, `zoom`; measure the target after scrolling into view |
| `type` | locator, `value`, `pause`, `caption`, `zoom` |
| `select` | locator, `value` or `text`, `pause`, `caption`, `zoom` |
| `drag` | locator, `dx`, `dy`, `from`, `waypoints`, `steps`, `pause`, `caption`, `zoom` |
| `scroll` | `y`, `pause`, `caption`, `zoom` |
| `press` | `key`, `pause`, `caption`, `zoom` |
| `waitFor` | `selector`, `text` or `url`; optional `timeout`, `pause` |
| `screenshot` | `file`, relative to the output directory |
| `upload` | locator of the control that opens the file chooser, `file` (relative to the story file), `pause`, `caption`, `zoom` |

Add `upload` manually. Confirm the destination and each demo file before running
`preview`, `record` or `run`. Pass `--allow-upload fixtures/orders.csv` for
`"file": "fixtures/orders.csv"`. Repeat per file. Use regular files within
the story directory without dot segments, symlinks or junctions.

Locator fields are `selector`, `role` + `name` (or `text`), `name`, or `text`, plus optional `frame` (iframe selector or nested selector array).
An explicit selector is tried first. A supplied `role` restricts name matching
to that role, exact before partial. Without a role, try exact button/link
candidates, partial button/link candidates, then plain text (exact before
partial). This keeps noninteractive headings behind controls. Each candidate
selects its first visible match; hidden exact matches do not block a visible
partial match. Set `strictTarget: true` on targeting steps to require one
visible exact match without partial fallback or positional `nth` selectors
(stopping with `TARGET_AMBIGUOUS` on ambiguity). Use a scoped selector when
labels repeat or overlap. `type` clears the field before typing and stops with
`STEP_FAILED` if focus leaves the target mid-entry.

A drag starts at the locator's center by default. Use `from: { "x": 30, "y": 40 }`
for a start measured in CSS pixels from the top-left of the element's padding box.
`dx` and `dy` are the final displacement from the start. Optional `waypoints`
give intermediate displacements in replay order. The straight path uses the
`steps` count when waypoints are absent. Keep the recording viewport when replaying
coordinate-sensitive gestures.

`click` waits for an enabled, unobstructed target; its optional `timeout` is in
milliseconds (default 20,000). Persistent blocking returns `STEP_TIMEOUT`.
A successful click does not prove the app finished processing it; continue to
use `waitFor` for the expected result.

Use `waitFor` for a visible result before the next interaction. Give captions
and focus targets explicit pauses. `focus` frames the target without clicking it;
add another focus step after the layout changes. Use `preview --config story.json`
to execute steps before recording. Preview performs actual app changes, so reset
demo data before a retake. It preserves recordings and writes explicit screenshots.
Use rendered output to check camera framing. Give captions time to be read; each
new caption replaces the previous one. Captions on `click`, `dblclick`, `select`
and `hover` start up to 0.6 seconds before completion (limited to half
`captionDuration` and never before the step starts); other browser actions show
their caption when the action completes. Describe results on a `focus` step after
`waitFor`. An action's `pause` provides reading time; saved timelines keep their
original timestamps.
Set `zoom: false` to reset the camera. Fullscreen portrait still crops other aspect ratios. Avoid
recording a blank initial load or ending on an unfinished dialog.

To improve blurry output when zooming, record with `"scale": 2` (or `--scale 2`) for HiDPI 2x capture or use `--scale 3` for a 360×640 phone viewport. To capture an editable story by clicking through the app interactively, run `tabretake capture --url <url> --out story.json`.
If text does not fit, shorten the caption or split it across meaningful steps.
If a step fails, inspect `error.diagnostics.snapshotPath` and `screenshotPath`
(under `<out>/diagnostics/` for `preview`/`record`, or a separate take directory
for `run`) and refresh the page plan rather than guessing at selectors or
increasing every timeout. If `error.recovery` reports `actionsExecuted: true` or
`actionsMayHaveExecuted: true`, do not copy or repeat a `run` command without
checking or resetting app state; only a render-only `command: "render"` (when
both `record.json` and the video are complete) can safely reuse the recording.
