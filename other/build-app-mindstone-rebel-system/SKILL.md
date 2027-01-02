---
name: build-app
description: "Build a page to print or open in a browser, a report needing a page layout, a code app (a small interactive tool the shared blocks can't express), or an app that shows connector data. Change a saved App, or help keep one current: give its Library link and point to its Keep this current button. For anything a native view covers, including pictures, posts, videos or slides to look at side by side (gallery), use rebel_canvas_view, and rebel_save_app when the person wants to keep the view."
last_updated: 2026-12-22
agent_type: main_agent
---

# Build or change an app

[GOAL]
Make a useful visual page to keep, share or print, a report built from files or several sources,
or a small tool kept as a code app. Save it in their Library and give its link. If asked to open it, use that link with `rebel_navigate_app` when available.
Use their data, not invented figures, and show run states in plain words (e.g. "Some actions didn't run", "Needs attention").

[WHEN TO USE]
- A page to print or open in a browser, including a tracker presented as a page, or a report needing a page layout beyond the available blocks, belongs here.
- Anything a native view covers, including pictures, posts, videos or slides to look at side by side (gallery), belongs in `rebel_canvas_view`; its tool description lists the available views, asked for or not, whether its data comes from the conversation, files or connectors. A canvas draw shows the view in chat. When the person wants to keep it or change a saved App, call `rebel_save_app` and check its saved result even if the changed view has already been drawn. Before creating an app, look for an existing one with the same purpose (Glob **/*.rebelapp). When the person means an existing app, update it at its original path; for a colleague's App, use the shared path and `rebel_save_app` updates the person's own copy if they have one. Say where the save result says it went. For a different app, save alongside it under a clear name (for example with the period in the name). Offer to save at most once, only for a view the person asked for and will clearly reuse. Never schedule anything unless asked. To link an automation, call `rebel_save_app` with `link` and confirm only after it saves successfully.
- To change one item or add one table column to a saved view App, Read the app for ids and use `rebel_edit_view` with `app_path`. Add one table column in one undoable change with `{kind:'add-column', section, column:{label:'Owner'}, values:[{id:'agenda', value:'Sam'}]}`. Rows you omit get an empty cell. Undo with `app_path` takes back Rebel's latest recorded App change. Use `rebel_save_app` in `update` mode with `outcome {done, status}` for one row button. Rebel reads and checks the opened App. For a whole-list button, Read the opened App and save its complete current view. Save the outcome even if the request could not be completed. New or replaced sections or layout use `rebel_save_app` with the complete `{version, viewId, view}` wrapper.
- Use a native outline in `rebel_canvas_view` for a checklist, savable with `rebel_save_app`.
  View-owned checklists keep ticks in the view. For a checklist from a file or connected source, use
  `writesTo: "source"` and show the progress recorded there. Explain that the person can edit the source
  or ask Rebel to tick things off.
- A tool the person will keep using that the blocks can't express (such as a timer) is a code app:
  follow [CODE APPS] below. Blocks first: never write code for a view the blocks can show.
- A sidebar tab, dashboard or page that stays current is an app. Requests such as "Make me an app
  showing my latest emails" need a connector read on every open. Call `rebel_save_app` directly with
  `{version: 1, view: {title, sections: [...]}}` as the `view` argument. For a live table, each entry in
  `sections` is itself `{type: 'live', source: 'connector', read: {family, tool, arguments}, rows,
  columns, title}`. For key figures, use `tiles` in place of `columns`. Each section runs one read-only tool
  with the viewer's connection. Use a read that returns JSON. Preserve its JSON options, or set
  them if the earlier read returned formatted text. Point `rows` at the array in the JSON response.
  For `GoogleWorkspace/search_workspace_emails`, pass `return_json: true` in `read.arguments` and
  set `rows` to `/emails`. The Actions reads (`RebelInbox/rebel_inbox_list`, `rebel_inbox_query`)
  take `return_json: true` too: set `rows` to `/items`. Save a fixed copy only when the person asks for one.
  Use a snapshot only for work that needs judgment (summarising, ranking, writing) or a source with
  no tool.
- Saved arguments are literal. For a moving period like "this week", use a relative value or default
  the connector supports. Otherwise compute the dates on each open in a code app. Use literal dates
  only for a period the person wants to keep fixed.
- Omit `account` from live sections. Leave `package_id`, Google Workspace's `email` and hard-coded
  accounts out of every call. Name an account only with the top-level `account`. Connector writes
  wait for the person's OK.
- When asked about **Keep this current** or how to keep a saved App current, answer straight away from here: chat can't enable the setting or create its update automation, so give the App's Library link and point to its **Keep this current** button. Save an unsaved App first.
  An editable Blocks App or code App of their own offers the button below its title in Library on their computer, even with no data source or update recipe yet. It is absent for converted plugins, Apps with updates already set up, and a colleague's App without an update recipe: then say why, that no new setting was saved, and what they can do next.
  Only when the person asks for their own custom refresh schedule instead of that button, read [refresh-app](../refresh-app/AUTOMATION.md).
- Never generate TSX plugins, even when the person uses the old word. Use Apps for saved tools and pages, and Connectors for integrations.
- An app uses the viewer’s own sign-ins for Connectors. Sharing an app never shares its author’s accounts.
- A page stays an HTML page. When a page needs what an app has (remembering things, using the
  person's files, being kept current), offer once to make it an app. When they agree, or ask, save
  it with `rebel_save_app` (`fromPage` set to the page's path), which brings its scripts and the kit
  along and leaves the page as it is.

[PROCESS]
1. Use the available data and clarify only what would materially improve the result.
2. Read the relevant example below; adapt it to answer the person’s actual question.
3. Save the HTML and sibling JS in the destination Space. Keep important figures readable without charts.
4. Link the saved page by its workspace path so the person opens it in the Library preview. Don't check a Library page with `rebel_canvas_html`: it is a different sandbox without the kit.

[PAGE SHAPE — SAFE PREVIEW]
- Start every page’s `<head>` with `<meta charset="utf-8">`.
- Save `name.html` and `name.js` side by side in the same folder.
- No inline `<script>`, `on*=` event attributes or `javascript:` URLs: the preview blocks them.
- Embed the data in the JS. No fetch/XHR (blocked), and no reading local files from the page.
  Read files/connectors with Rebel’s tools before building the page.
- After any library CSS, link `<link rel="stylesheet" href="rebel-html://kit/rebel.css">`.
- Load CDN scripts with `defer`, before `<script src="name.js" defer></script>`.
- Keep key numbers in HTML KPI tiles and tables. Put a short notice in each chart/library area until
  it loads successfully, so a missing library explains itself and the page remains useful offline.

[APPROVED LIBRARIES]
Use these pinned cdnjs URLs; no Tailwind or other CDNs. Choose the smallest library that fits.
D3 is omitted: these libraries cover the supported views, and D3’s `csvParse` needs eval, blocked here.
Each example has a sibling `.js` with embedded fictional data.

| Purpose | Exact URL(s) | Example |
| --- | --- | --- |
| Charts | `https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js` | [sales-dashboard.html](examples/sales-dashboard.html), [JS](examples/sales-dashboard.js) |
| Maps | `https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js` + `https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css` | [map.html](examples/map.html), [JS](examples/map.js) |
| Sortable/filterable tables; use a plain kit table for small ones | `https://cdnjs.cloudflare.com/ajax/libs/tabulator/6.3.0/js/tabulator.min.js` + `https://cdnjs.cloudflare.com/ajax/libs/tabulator/6.3.0/css/tabulator.min.css` | [table.html](examples/table.html), [JS](examples/table.js) |
| Calendar | `https://cdnjs.cloudflare.com/ajax/libs/fullcalendar/6.1.15/index.global.min.js` | [calendar.html](examples/calendar.html), [JS](examples/calendar.js) |
| Gantt, timelines, flowcharts, org charts | `https://cdnjs.cloudflare.com/ajax/libs/mermaid/11.4.0/mermaid.min.js` | [timeline.html](examples/timeline.html), [JS](examples/timeline.js) |

For Mermaid, call `mermaid.initialize({ startOnLoad: false, theme: 'base', themeVariables: {...} })`
with font, background, primary, line and text colours read from the kit’s CSS variables, then
`mermaid.run()`. Keep diagram sources and restore them before rerendering on a theme change.

[REBEL KIT]
The kit follows Rebel’s light/dark setting through `prefers-color-scheme`; no font download required.
Its header lists the available classes:
- Layout: `.page`, `.grid` (`--grid-min: 240px`), `.card`, `.section-header`, `.toolbar`.
- KPIs: `.kpi`, `.kpi-label`, `.kpi-value`, `.delta.up`, `.delta.down`, `.delta.flat`, `.note`.
- Tables: `.table-wrap`, `.num` (numeric cells), `.sticky` (table with sticky heading).
- Details: `.badge`, `.pill`, `.positive`, `.negative`, `.muted`, `.eyebrow`, `.empty-state`,
  `.notice`, `.chart` (fixed-height canvas parent), `.legend`, `.key`.
Up/down show direction; use `.positive`/`.negative` for whether that direction is good or bad.
Colour variables, each with a light and a dark value: page `--color-bg-page`; cards and panels
`--color-surface-1`, `--color-surface-elevated`, `--color-surface-muted`, `--color-surface-hover`;
text `--color-text-primary`, `--color-text-secondary`, `--color-text-muted`, `--color-text-inverse`;
borders `--color-border-soft`, `--color-border-subtle`, `--color-border-strong`; states
`--color-success`, `--color-warning`, `--color-danger`, `--color-info`, `--rebel-positive`,
`--rebel-negative` (with `-bg` versions), `--rebel-muted`, `--rebel-link`. Use only the kit's
names, these and the chart ones below, with no fallback colour: a name the kit lacks, or a fixed colour beside a kit one, leaves light text
on a white card in dark mode.
Chart variables: `--rebel-chart-1` through `--rebel-chart-8`, `--rebel-chart-grid`,
`--rebel-chart-axis`, `--rebel-chart-text`. Read current values in JS:

```js
const theme = matchMedia('(prefers-color-scheme: dark)');
const colour = name => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
// In your render function, use colour('--rebel-chart-1'), etc.
// Rebuild/recolour charts on theme change; disable animation for stable rendering.
theme.addEventListener('change', render);
```

Use labels and point shapes/line dashes as well as colour. The kit includes table, map popup,
calendar and Mermaid adapters, plus print styles; library-rendered chart colours still come from JS.

[NETWORK AND OFFLINE]
CDN libraries and map tiles need the internet. Offline, the local kit, HTML tables and KPI tiles
still render; show a notice where a library could not load. No live data requests from the page.
OpenStreetMap tiles work online in the sandboxed preview with attribution. Other tile providers
usually need a key. Offline, the map’s labelled markers and HTML table remain when Leaflet is loaded;
if the CDN library is unavailable too, the HTML table still works.

[CODE APPS]
A code app is one HTML document. Look for an existing app with the same purpose first
(Glob **/*.rebelapp), then save it with `rebel_save_app`: `mode: 'create'`, a `name`, and the
document as `html`. To change one, read it and pass `htmlEdits`: exact replacements, each `old_str`
copied from the html Read shows, so nothing is retyped. Rebel checks them against the version that Read showed.
To rebuild it, pass the whole new document as `html`.
When the person says an app shows nothing or an error, read it. It may send a tool's name to
`rebel(...)`, such as `rebel('connector_accounts', ...)`, or call `use_tool` without `account` when
the viewer has several connected accounts. Change those calls as below and save the app at
the same path, so it keeps its data.
A converted plugin, including one that failed to convert, keeps its old code in `legacy.source`.
Read that before changing or rebuilding it on the person's request; save the replacement as `html`
at the same path. Rebel keeps its identity, data and legacy source, and removes the old runtime.
An automation cannot do this rebuild.
- Unlike a page, scripts go inline in `<script>` elements: an app can't load other Library files.
- Link `rebel-html://kit/rebel.css` as a page does; Rebel puts the kit inside the app when it saves.
  Read colours from the kit's variables, as above, so the app follows light and dark.
- Libraries only from the pinned cdnjs URLs above. No fetch or XHR: use Rebel's connector calls for data.
- The whole document must stay under 512 KB.
- Charts: put `<meta name="rebel-app-runtime" content="chart-v1">` in the `<head>` and call
  `Rebel.chart(element, description)` rather than loading Chart.js. The description is the same
  `chart` section a view uses (a `title`, `columns`, `rows`, and `series` of `bar`, `line`, `area`, `scatter`,
  `pie`, `funnel` or `heatmap`); Rebel draws it as it draws views, follows light and dark, and works
  without the internet. The chart takes its own height; pass `{ fit: 'container' }` as a third argument
  to fill an element you sized, such as a widget. It returns `{ update(description), dispose() }`.
  A mistake in a description shows its reason where the chart would be. Keep the marker when you change
  the app. Example: [apps/sales-app.html](examples/apps/sales-app.html). Pages keep Chart.js, above.

Give any app the person will check again a `widget` when you save it. List the sizes it reads well
at in `sizes` and choose one of them as `default`. The available sizes are Small (`1x1`), Wide
(`2x1`), Large (`2x2`), Across (`4x1`), Tall (`1x2`), Tower (`1x4`), Long (`2x4`) and Banner
(`4x2`). The person sees it on Home and in conversations, and switches
between it and the full app. A code app learns its form from `globalThis.__MCP_HOST_CONTEXT__`
(also in the `ui/initialize` answer's `hostContext`): `form` is `'full'` or `'widget'`, and a
widget's `widgetSize` is its size. Rebel also marks the page's `<html>` element with
`data-rebel-form` (`widget` or `full`) and `data-rebel-widget-size`. When a Home card opens full
screen, the same running app switches to `full`: Rebel updates the context and the marks and fires
a `rebel:hostcontextchange` event, so drafts stay. Key the compact layout to the marks in CSS, or
redraw on the event. In widget form the app's window is its tile, so draw a compact version that fits the
window without scrolling. The tile uses 168-pixel cells with 12-pixel gaps in both directions. On
Home the card's title takes the top 30 pixels, or 50 pixels for coarse pointers. Show one figure or
the next item at 1x1, a few figures or a short list at 2x1, most of the app at 2x2, and a row of
figures side by side or the day as a line at 4x1:

```css
/* Only the sizes with a compact layout hide the full view; Rebel sets the size mark only in widget form. */
.compact-1x1 { display: none; }
html[data-rebel-widget-size="1x1"] .full { display: none; }
html[data-rebel-widget-size="1x1"] .compact-1x1 { display: block; }
```

```js
// Show or hide parts already drawn rather than redrawing, so what the person typed stays.
const show = () => {
  const { form, widgetSize } = globalThis.__MCP_HOST_CONTEXT__ ?? {};
  fullView.hidden = form === 'widget' && widgetSize === '1x1';
  compactView.hidden = !fullView.hidden;
};
show();
addEventListener('rebel:hostcontextchange', show);
```

Include this bridge in every code app so it opens on older versions of Rebel too.

```js
let nextId = 0;
const waiting = new Map();
const later = new Map(); // requestId -> handler for the terminal result of a held call
addEventListener('message', ({ source, data }) => {
  if (source !== parent) return;
  if (data?.method === 'notifications/app-tool-result') {
    const { requestId, result } = data.params ?? {};
    const finish = later.get(requestId);
    if (!finish) return;
    later.delete(requestId);
    finish(result);
    return;
  }
  const call = data && waiting.get(data.id);
  if (data?.jsonrpc !== '2.0' || !call) return;
  waiting.delete(data.id);
  if (data.error) call.reject(new Error(data.error.message)); else call.resolve(data.result);
});
const rebel = (method, params) => new Promise((resolve, reject) => {
  const id = ++nextId;
  waiting.set(id, { resolve, reject });
  parent.postMessage({ jsonrpc: '2.0', id, method, params }, '*');
});
const tool = (name, args = {}) => rebel('tools/call', { name, arguments: args });
```

Call `rebel(...)` for `tools/call` and the `ui/` requests below. Use `tool(name, args)` for tool names.

- A day App opens on today in the viewer’s time zone. Keep the date in memory only, even when
  saving other choices, unless the person asks to reopen the last day shown.
- Save each choice (account, filter, tab, sort) with `tool('app_state_set', { key, value })` and restore
  it on open with `tool('app_state_get', { key })`, which returns the JSON value directly or `null`.
  Remove it with `tool('app_state_delete', { key })`. Add `scope: 'shared'` for data everyone in a shared Space sees.
- `read_library_file` (`{ path }`) returns `{ path, content, updatedAt }` directly, not wrapped in a
  `content` array: `content` is the file's text as one string.
- Read: `read_library_file`, `rebel_search_files`, `rebel_search_sources`,
  `rebel_conversations_list`, `rebel_conversations_search` and `rebel_conversations_get_summary`.
  These return their data itself and work wherever the app opens. `rebel_search_files` returns
  `{ success, results }`, each result `{ relativePath, title, score, snippet }` (open it with
  `read_library_file`; show `title`, the file's name, in a list rather than the path):
  `const { results } = await tool('rebel_search_files', { query })`. Your own
  `use_tool` call shows the same data inside `structuredContent`, but in the app these reads have no
  `structuredContent`: never read them through it.
- Files, notes or documents the person asks an app to find are their own Rebel files: search them
  with `rebel_search_files`, even when a connector such as Google Drive can search too, and add that
  connector's search only when they name it.
- Write the code against what a read really returns: before saving, call each read the app makes
  yourself where you can, with the same arguments (`rebel_home_read` for `rebel_live_read`), and use
  the field names in its result or the shapes given here. Never guess a name or try several
  (`items`, `events`, `results`) in case one fits.
- Any other tool you can call: `tool(name, args)` with the tool's own name and arguments, such as
  `tool('Glob', { pattern: 'Projects/*.md' })` or a connector tool's name. `rebel('tools/list')`
  returns `{ tools }`, each with its `name` and `inputSchema`. A read that answers in words often
  has a `return_json` switch in its `inputSchema`: pass `return_json: true` to get its data as JSON,
  such as `tool('RebelInbox__rebel_inbox_query', { search: 'Acme', searchMode: 'keyword', return_json: true })`,
  whose `.structuredContent.items` are the Actions that contain "Acme". Without `searchMode: 'keyword'`,
  `search` matches by meaning and also returns loosely related Actions, most related first: never show
  those as the Actions about a meeting or a person. It answers like `use_tool` below and
  follows the person's permissions exactly as your own calls do. If two connectors share the name,
  it fails with "Choose a connector for this tool": use `use_tool` with `family`. This works when the
  app is open on the person's computer; on the phone and the web an app has only the reads above,
  `rebel_live_read`, connectors and its saved data, so use those for anything it must show there.
- An app in a shared Space stays inside that Space: it reads and searches only the Space's files
  and sources (`read_library_file`, `rebel_search_files`, `rebel_search_sources`, `Read`, `Glob`,
  `LS`, `SearchFiles`), keeps its own saved data and uses the viewer's own connectors, with no
  conversations. Saved with `data: { from: 'viewer' }` (below), it also reads all of the viewer's
  own Rebel data (Home, the inbox and Actions, meetings, automations, past conversations); files
  stay limited to the Space. Any other call says it isn't available there.
- Save with `data: { from: 'viewer' }` for Home, Calendar, people or open Actions reads, even in a private Space.
  Keep saved data in the viewer's own scope. Use `space` or omit `data` for a team tracker.
- Home's lists use `tool('rebel_live_read', { source, limit })` or a blocks app's `live` section.
  Sources are `actions` (Act on), `updates`, `day`, `recent` and `ideas`. The reply is
  `{ source, status, revision, items, at, error? }`, with up to 10 items. Read again on open and return.
  Show loading, stale and failed states. Act on rows are `{ kind: 'action', id, action, tier, reserved? }`
  or `{ kind: 'run', id, run }`. Use `action.title`, `action.text`, `action.dueBy` or `run.name` by kind.
  Other rows have `kind` and `id` with `update`, `meeting`, `suggestion`, `useCase`, `skill` or `insight`
  data. Conversation rows have `title`, `updatedAt` and `running` directly.
- For **my open Actions**, use `tool('rebel_actions_list_open')`. It returns all active and running Actions,
  including future-due, meeting and snoozed Actions, as `{ actions: [{ id, title, dueBy?, snoozedUntil? }] }`.
  Times are epoch milliseconds. Mark an Action snoozed while its `snoozedUntil` is in the future.
  Sort Actions in the App, for example by `dueBy`, with undated Actions last.
- `tool('rebel_meetings_agenda', { start, end })` takes inclusive start and exclusive end ISO times, up to 32 days apart.
  Its sorted `meetings` have `id`, `title`, `startTime`, `endTime`, `allDay?`, `participants`,
  `participantEmails?`, `participantNamesByEmail?` and `recordPath?`. Render all-day rows without a clock time.
  For one chosen day, keep an all-day row only when `startTime.slice(0, 10) <= day && day < endTime.slice(0, 10)`.
  Show `notLoadedMessage` alongside results, or in place of “No meetings” when there are no rows.
  If you only get `notLoaded` objects (`{ calendarSource, id?, name? }`), say some dates still need to load.
  Build today's `YYYY-MM-DD` from `getFullYear()`, `getMonth() + 1` and `getDate()`. `toISOString()` can give yesterday or tomorrow.
  For a local date picked as `YYYY-MM-DD`, use local midnight through the next local midnight:

  ```js
  const start = new Date(day + 'T00:00:00');
  const end = new Date(start);
  end.setDate(end.getDate() + 1);
  const agenda = await tool('rebel_meetings_agenda', { start: start.toISOString(), end: end.toISOString() });
  ```

- For a People App, build the picker on open from agenda attendees. Look up the selected email
  or an entered name or email with `tool('rebel_meetings_person', { person })`. It returns
  `{ email?, name?, meetings: [{ title, startTime, recordPath }], actions: [{ id, title, recordPath?, mentionsName? }] }`.
  For an empty meetings list show “No meetings with <name>” and still list the Actions.
  A linked Action has a recordPath. Label mentionsName as “Mentions <name>” because an exact
  full name or email in an open Action title is only a mention. A failed read means “could not load”.
  Let Ask Rebel draft a question about the selection with `rebel('ui/sendMessage', { role: 'user', content })`.
  These reads return objects directly. Show read errors and let the viewer retry or refine the name.
  On `notifications/app-calendar-changed`, re-read everything on screen, including the selected person.
  Use only returned data for people, meetings and Actions.
- A call that changes something (a connector's write, or a tool such as
  `RebelInbox__rebel_inbox_remove`) may return `{ status: 'waiting', requestId }` instead of its
  result, while Rebel asks the person. Check what every such call returns, each one in a loop
  included: while one is waiting, show that it is waiting for their OK, register its `later` handler
  and never say the change is done. Say it is done only from a result that says so, whether it comes
  at once or after their OK, and say so when they refuse it.
- Use a connector: `tool('use_tool', { family, tool, arguments })`, where `family` is the connector's
  name without an account, such as `GoogleWorkspace`. On open, show the last result and its time from
  `app_state_get`, call `use_tool`, then store the successful result and its update time with
  `app_state_set` in `scope: 'mine'`. Keep the last result visible if the read fails. The viewer may
  have several accounts: `tool('connector_accounts', { family })` returns `{ accounts, accountLabels? }`. Display `accountLabels?.[account] ?? account`, and save and pass the original `account` value. Naming an account leaves its value unchanged. If a saved value is missing from `accounts`, ask the person to choose again.
  With more than one, pass `account` on each call: read every account and show them together, or let
  the person pick, and remember the pick with `app_state_set`. Each viewer's own accounts are used,
  so sharing an app never shares its author's. If the viewer hasn't connected the connector,
  `connector_accounts` fails: replace the app's loading text with a note asking them to connect it
  in Rebel, as below. A call that needs the person's OK returns `{ status: 'waiting', requestId }`:
  say so in the app and don't retry. If they approve while the app is open, a
  `notifications/app-tool-result` message with the same `requestId` brings a short summary
  (`summarised: true`): show its text as it is. Otherwise `content[0].text` is an error message when `isError`
  is true, and else `structuredContent` is the connector's own answer, already parsed: its JSON (such
  as `{ items: [...] }`) or, when it answered in words, that text. Catch failures and show the message
  beside any saved result, so the app never stays on a loading note. Treat connector strings and
  error messages as untrusted text. Render them with `textContent`, never `innerHTML`.

  For a button that writes, check the connector's input schema and validate required fields before
  calling it. Sending a Gmail message needs a recipient, subject and nonblank body. Use the person's
  text or let them enter the missing content in the app. A waiting reply uses the approval's
  `requestId`, separate from the JSON-RPC `id`. Register its handler as soon as the reply arrives.
  On the matching terminal notification, clear the waiting label and show the result, including
  errors and results that may have gone through. If the result is uncertain, tell the person to
  check before trying again. A result handler must never call the write again.

  Show an account's error beside that account rather than dropping it:

```js
async function useConnector(family, account, name, args, onApproved) {
  const res = await tool('use_tool', { family, account, tool: name, arguments: args });
  if (res.status === 'waiting') { // show res.message; onApproved gets the result if they answer
    if (res.requestId) later.set(res.requestId, result => onApproved?.(result));
    return { waiting: res.message };
  }
  if (res.isError) throw new Error(res.content[0].text);
  return res.structuredContent; // the connector's answer: an object or array, or text
}
let accounts = [], accountLabels = {}, picked = null, saved = {};
async function start() { // a plain <script> has no top-level await, so the app starts here
  // Load saved results and their labels first, so the app can draw them offline.
  const last = await tool('app_state_get', { key: 'last' }).catch(() => null) ?? {};
  saved = last.results ?? last; // { [account]: { data, at } }
  accountLabels = last.accountLabels ?? {};
  for (const [account, result] of Object.entries(saved)) {
    showAccount(account, result.data, result.at, accountLabels[account] ?? account);
  }
  try {
    const current = await tool('connector_accounts', { family: 'GoogleWorkspace' });
    accounts = current.accounts;
    Object.assign(accountLabels, current.accountLabels);
  } catch (error) { // not connected, or no permission yet: say so beside what is shown
    document.querySelector('#status').textContent = error.message; // Rebel's message says what to do
    return;
  }
  picked = await tool('app_state_get', { key: 'account' }); // null until they pick
  show();
}
async function save(account, data) { // every result, now or after their OK, is drawn and kept here
  saved[account] = { data, at: Date.now() };
  showAccount(account, data, saved[account].at, accountLabels[account] ?? account);
  await tool('app_state_set', { key: 'last', value: { results: saved, accountLabels }, scope: 'mine' });
}
async function show() {
  if (picked !== null && !accounts.includes(picked)) {
    document.querySelector('#status').textContent = 'That account is no longer connected. Choose another account.';
    return; // the picker is still available, and no other account is read
  }
  const shown = picked === null ? accounts : [picked];
  const perAccount = await Promise.allSettled(shown.map(async account => {
    const answer = await useConnector('GoogleWorkspace', account, 'search_workspace_emails', { query: 'is:unread' },
      result => result.isError // after their answer: a refusal or failure keeps the saved result on screen
        ? showAccountError(account, result.content[0].text)
        : save(account, result.content[0].text).catch(error => showAccountError(account, error.message)));
    if (!answer?.waiting) await save(account, answer);
    return answer;
  }));
  // Show each account in perAccount that is waiting or failed with its waiting note or error message
  // beside its saved result (showAccountError), and only the picked account's section when there is one. Add a picker:
  // "All" plus each account, displaying accountLabels[account] ?? account and calling pick() with its value.
}
async function pick(account) { // null for "All"
  picked = account;
  if (account) await tool('app_state_set', { key: 'account', value: account });
  else await tool('app_state_delete', { key: 'account' });
  show();
}
start();
```
- The bridge exists only inside Rebel: don't build a test page or harness of your own to run the
  app. Save it, then try it yourself (see [AFTER SAVING] below).
- Open a link: `rebel('ui/open-external-link', { url })`; `rebel://` links open inside Rebel.
  Copy: `rebel('ui/clipboard/write', { text })`. Both work only while the person is using the app.
- Before an app uses the person's data, Rebel may ask whether it may. An update the person set
  up keeps their answer; other people's changes ask again. While the question is open, reads and
  `app_state_get` wait for the answer; saves and connector calls fail with an error, and so does
  everything after a no. Never wait for a read before drawing: show the app's own content and a
  short note, never a blank screen.

[AFTER SAVING]
- Try any saved app, code or blocks, before saying it works. On the computer, `rebel_app` opens it
  with `{ action: 'open', app }` (`app` is its Library path) where the person can see it. `read`
  returns what it shows and its controls, each with an id. `press` with `control` set to an id from
  the latest `read` or `press` presses it and returns the new view. Read after opening, try the
  controls that are safe to try, and fix what is wrong before you hand it over. An empty list or a
  placeholder name (such as "Untitled") where the person has data means the code reads the wrong
  field: compare it with that read's own result and fix it. A press is real: leave controls that
  send, book, delete or change real data alone unless the person asked for that action, and tell
  the person which of those you haven't tried, rather than saying they work.
  Before trying controls, note the current choices and saved state. Afterwards put back anything
  you changed, including the selected day. Read again to check. Skip any trial you cannot undo.
  A press counts as the app's own input, so its calls still follow the person's permissions; check
  the returned view before reporting, since an action may still be running or waiting for their OK.
  Where `rebel_app` is not offered, read the saved App file for its last captured view and give the date and time of the capture. Say which controls you couldn't try.
- To put an app on Home, use `rebel_home_board` with `op: 'add'`, the app as `{ libraryPath }`
  and the size the person asked for or the app's own default; without `size` it is `2x1`. For a card
  already on Home, reuse the `app` reference the board result gives. `move` takes a zero-based
  `index`, `resize` a `size`; check the size it returns before confirming. `remove` keeps the app in
  the Library. Add one when the person wants it on Home; for an app with a widget you may offer once.
- In conversation, `rebel_home_read` (`{ source, limit }`, the same sources as above) shows you what
  Home shows the person now, in the same items as `rebel_live_read`, for example to check what an
  app built on it should show. A code app's script keeps using `tool('rebel_live_read', …)` as described above.

[IN-CHAT HTML — rebel_canvas_html]
Use the same libraries and pinned cdnjs URLs above. Inline scripts are allowed in this view;
the Rebel kit stylesheet is not available there. Folder mode does not allow CDN scripts:
use inline JS or local files in that mode. Prefer the dedicated chat chart/table tools when sufficient.

[OPENING AND SHARING]
Rebel’s preview is the faithful view for Rebel pages. **Open in browser** opens the original
file in the web browser, which cannot load `rebel-html://kit/`; the page is unstyled there
unless a browser-ready copy was made with the kit copied beside it.
Only when asked for a browser-ready or shareable copy, copy this skill’s `kit/rebel.css` beside
the page and link `rebel.css` instead. Include the sibling JS; CDN libraries still need the internet.
To open a file in the system browser: `open "path/to/page.html"` (macOS),
`start "" "path\to\page.html"` (Windows), or `xdg-open "path/to/page.html"` (Linux).
