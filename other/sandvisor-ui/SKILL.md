---
name: sandvisor-ui
description: |
  Defines Sandvisor's visual design system, layout geometry, interaction patterns,
  copywriting discipline, and Avalonia UI implementation rules. Use whenever
  designing, building, modifying, or reviewing any view, ViewModel, theme token,
  icon, localization string, or desktop shell interaction in Sandvisor.App.
---

# Sandvisor UI & Interaction Design Standards

## 1. Visual Identity & Theme Tokens

- **Palette**: Apple Pro Blue paired with quiet neutral surfaces — never muddy navy tints in Dark mode.
  - **Light**: `#FFFFFF` main canvas, `#F3F5F8` sidebar rail, `#F6F7FA` subtle wells, `#E5E8EE` / `#CFD5E0` hairlines, `#111827` primary ink, `#0066CC` accent.
  - **Dark**: `#1A1B1E` pure graphite main canvas, `#141517` rail, `#222428` subtle wells, `#2A2C32` / `#3A3D46` hairlines, `#F3F4F6` primary ink, `#0A6CD6` button fill / `#4B9EFF` text & icon accent.
- **Flat Neutral Discipline**: Zero gradients, zero gratuitous drop shadows, zero heavy pill capsules. Use elevation (`BoxShadow`) only on genuinely floating surfaces (`ToastCard` notifications and modal dialogs).
- **Typography**: `Inter, Microsoft YaHei UI, Segoe UI` (`AppFontFamily`); `Cascadia Mono, Consolas` (`MonoFontFamily`) strictly for timestamps, ports, and CIDR/IP metadata.

## 2. Core Restraint: "Say It Once"

Let layout, icon, OR text communicate a fact — **never duplicate the same signal across multiple elements**.

- **No redundant status text**: A green `7px` dot already means ready; do not also print `"Ready"` / `"已就绪"` beside it. A pulsing blue dot already means active; do not also print `"In progress"` / `"进行中"`.
- **No explanatory helper banners**: Do not place instructional subtitle paragraphs or tip lines at the top of list pages (Templates, Base Images, Sandboxes, Activity). If a control needs explanation, put it in a hover `ToolTip` or `InfoTip`.
- **Icon vs. Text action rule**:
  - Common-sense actions (`Edit`, `Clone`, `Delete`, `Start`, `Stop`, `Refresh`, `Copy`, `Browse`) use crisp 1.65px Lucide outline icons (`controls:SvgIcon`) with clear `ToolTip.Tip` text (`ToolTip.ShowOnDisabled="True"` on disabled buttons to explain why).
  - Non-obvious or critical workflow actions (`Finalize` / `完成并锁定`, `New template` / `新建模板`, `Import ISO` / `导入 ISO`) use concise text buttons.

## 3. Copywriting & Localization (EN + ZH Parity)

- **Plain user language only — zero engineering jargon**:
  - Use `Background quick launch` / `后台快速启动` (never `Warm Standby` / `后台热备` / `预热池`).
  - Use `Auto-clean delay` / `关闭后延迟清理` (never `Exit grace period` / `退出宽限期`).
  - Use `Finalize` / `完成并锁定` (never `Seal read-only` / `只读封印`).
  - Use `Live share` / `实时共享` (never `Plan 9` / `9P2000.L`).
  - Use `Reclaim unused memory` / `自动回收空闲内存` (never `Cold page discard` / `冷内存页回收`).
- **Zero middot (`·`) chains and zero verbose `—` prose lists**: Never join three states as `A · B · C` or `16.4 GB — Windows 11 Pro — 2 templates`. Use structured table columns with icon + number pairs for metrics, and natural single sentences with normal commas when writing a status notice (e.g., `尚未锁定，完成后可用于新建沙盒`).
- **Strict EN/ZH parity**: Every key in `AppLocales/en-US.json` and `zh-CN.json` (and `Core/Localization/Locales/*.json`) must stay 100% matched and dynamically refresh on live language switch without restarting.

## 4. Aligned 3-Column Resource Tables (Templates, Base Images, and Future Lists)

All resource list pages follow the same twin structure:

1. **Top Header**: Section title on the left, single secondary button (`New template`, `Import ISO`) on the right that toggles a collapsible inline creation card (auto-expanded only when the list is empty). No explanatory subtitle.
2. **Table Header & Rows**: Identical fixed `ColumnDefinitions` across header and every row:
   - **Column 1 (`*`) — `Name`**: `15×15` status dot panel + item name + at most one quiet subtitle line (e.g., base image name or edition name when ready; concise status sentence when draft or editing).
   - **Column 2 (`224px` fixed) — `Status`**: Fixed-width horizontal sub-slots holding `[outline icon] N` metrics with tooltips (`[Box] 2`, `[Play] 1`, `[Layers] 2`, muted at `0.40` opacity when `0`, green for active running count) plus right-aligned disk size. During a row operation (`Cloning`, `Finalizing`, `Deleting`), replace this column cleanly with an inline `13px` spinner + status text.
   - **Column 3 (fixed right-aligned) — `Actions`**: Pin a fixed-width icon grid (`30px` slots, `4px` gaps) to the far right edge so `Edit`, `Clone`, and `Delete` sit in razor-straight vertical columns across every row. Any conditional primary text button (`Finalize`) sits to the **left** of the fixed icon grid so icons never shift horizontally.

## 5. Responsive Full-Viewport Adaptation

Design every view like a responsive desktop/web workspace covering compact (`820×560`), default (`1160×700`), maximized (`1920×1080` / `2560×1440`), and high-DPI Windows scaling (`125%–175%`):

- **No narrow center caps on primary workspaces**: Never wrap the main workspace stage in a narrow `MaxWidth="860"` box. Tables, Home, Activity, and Settings expand fluidly across the available window width.
- **Full-height master-detail splits**: Views like `SandboxesView` sit directly in the stage without an outer `ScrollViewer`, using independent left/right `ScrollViewer`s so vertical hairline dividers run edge-to-edge at every window height.
- **Bounded control columns inside fluid containers**: On side-by-side layouts like `HomeView`'s composer, constrain the right options column (`MinWidth="310" MaxWidth="440"`) so segmented controls never overstretch on ultrawide monitors while the primary drop-well expands fluidly.
- **Fluid centered wizards**: Onboarding and modals use `HorizontalAlignment="Stretch"` with `MaxWidth` (e.g., `660px`), never hard-coded `Width`, so they never clip on compact or high-DPI displays.

## 6. Live State, Busy Feedback & Shell Chrome

- **Home Drop-to-Run Launch State**: Dropping or launching hides BOTH sides of the composer while keeping exact fixed card height (`330px`) and crisp rounded corners, rendering **only** a centered progressive checklist (green `✓` completed + rotating `Arc` spinner active + one plain-language line per step — zero step numbers, zero extra chrome). Automatically restores on launch completion or error.
- **Two Micro-Indicators Only**:
  - `StatusDot` (`7px`) + `StatusPulseRing` breathing halo for ongoing background or live states (`Editing`, `Building`, `Saving state`, active sidebar status).
  - Slim rotating `Arc` spinner (`13px`/`15px`) inline when an action is actively executing.
- **Destructive / Exiting Row States** (`Stopping`, `Cleaning`, `Deleting`): Dim the row (`Classes.Dimmed`, `Opacity="0.54"`), show an inline spinner + label, and disable conflicting action buttons.
- **Bottom-Left Sidebar Status**:
  - Anchored strictly **above `Settings`**.
  - **Single line only** (`7px` dot [pulsing when busy] + concise main label). **No second subtitle line and no tinted blue/green background fill**; place extra context in the hover tooltip.
  - **Clickable only when a jump target exists; non-interactive static display when idle**: Render `Button.SidebarStatusBtn` (`Cursor="Hand"` + subtle hover + jump command) only when an active operation is running or no base image is installed; render a non-interactive `<Border>` (`Classes="SidebarStatusStatic"`, default arrow cursor, zero hover fill, keeps tooltip) when idle ready, disabled, or offline.
- **Rounded `CheckBox` & Rounded Tray Context Menu**:
  - Global `CheckBox` (and `CheckBox.FlatCheck`) uses a custom `16×16` rounded box (`CornerRadius="4.5"`, `1.25px` hairline border, Apple Pro Blue fill and rounded checkmark path on `:checked`, zero square `SimpleTheme` chrome).
  - System tray right-click menu (`TrayMenuWindow`) renders a borderless transparent window containing a floating rounded card (`CornerRadius="10"`, `ToastBgBrush`, `LineStrongBrush` `1px` border, `ToastShadow`) with `Button.TrayMenuItem` rows (`CornerRadius="6"`, `Danger` hover accent for Exit).
- **Activity Log**: Left `28×28` rounded-square outline category icon (`Disc`, `Box`, `Layers`, `Globe`, `Zap`, `Settings`; tooltip = category name), concise title (inline pulsing dot only when in progress), optional quiet detail only when it adds new information, right-aligned monospace timestamp, and edge-to-edge right-side `360px` detail drawer on row click (`Escape` or `×` closes).
- **Onboarding**: Full-canvas shell with top solid circular numbered steps `1` — `2` — `3` (pure white digits on dark/accent circles in Light mode; pure black digits on bright circles in Dark mode), zero redundant step eyebrow text, progressive build checklist (only completed + active, no redundant overall percentage text), quiet bottom-right `Skip`.
- **Settings, Sandboxes & Built-In Defaults**: Real-time coalesced auto-save on both Settings and persistent Sandboxes (no Save or Apply buttons; 350ms slider/name debounce; all feedback via bottom-right Toast; non-blocking inline restart banner for running sandboxes), enlarged `15.5px SemiBold` section headers (`32px` top spacing), single `Context menu` switch, configurable 4-corner notification position (`bottom-right` default), and `Animations` toggle (`Window.NoAnimations` disables all GPU-composited transitions cleanly). Built-in desktop behaviors (minimize-to-tray on close, silent `--tray` sign-in auto-start) require zero settings toggles.

## 7. Avalonia Implementation Guardrails

- **Rounded corners inside bordered cards**: Avalonia `Border.ClipToBounds="True"` clips to the rectangular bounding box, not the `CornerRadius` curve. Always set matching inner `CornerRadius` (e.g., `11,0,0,11` and `0,11,11,0` inside a `12px` / `1px`-bordered parent) so child backgrounds never paint over rounded outer corners.
- **No dark `:pressed` flash**: Keep custom `ControlTemplate` button resets in `SandvisorTheme.axaml` overriding `SimpleTheme` defaults.
- **Zero dropdown flicker on 4s polling**: Reconcile `ObservableCollection`s in place instead of calling `Clear()` + re-adding items.
- **Visual proof before shipping**: Capture rendered frames via `SANDVISOR_CAPTURE_SCREENSHOTS` in both Light and Dark themes (and across default `1160×700` + maximized `1920×1080` viewports when changing layout), then visually inspect every PNG with the `Read` tool.
