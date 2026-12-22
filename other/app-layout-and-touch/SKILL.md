---
name: app-layout-and-touch
description: "Design app layouts that stay usable across phones, tablets, foldables, and resizable windows, covering spacing, safe areas, touch targets, thumb reach, window size classes, large text, rotation, and hardware input."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# App layout and touch

This fragment owns layout foundations, system insets, target sizes, reachability, and adaptation by actual window size for native app experiences. Use it with `app-experience-foundations` for structure and with `app-platform-adaptation` for platform-specific expectations. For optional light-brand visual grammar, `toc-visual-review` may guide look and feel; this fragment and the target platform still determine spatial scale, interaction targets, and control states.

## Layout foundations

- **Hierarchy before decoration.** Arrange by importance from top to bottom and from leading to trailing. Group related content; separate groups with whitespace; align for order. Do not make every item equally large and equally heavy.
- **One primary action area per screen.** Put the main call to action where the thumb can reach and where it is visually obvious. Keep destructive actions away from frequent actions and out of the same position for the same gesture.
- **Margins and whitespace are functional.** Content pressed against edges increases accidental taps and reading fatigue. Android commonly uses an **8dp spacing grid with 4dp fine adjustment** for small elements. Material 3 recommends **48×48dp interaction targets with about 8dp between targets**; a small icon may gain a large hit area through padding.
- **Do not stretch.** Lists, forms, body text, and dialogs need a readable maximum width on large screens. When a component changes with the window, prefer adding columns, revealing more content, or changing presentation before widening phone controls across the pane.
- **Density is adjustable without harming access.** Desktop and large screens may offer a denser mode, but never at the cost of shrunken touch targets or unreadable text. States and action feedback must remain consistent after a density change.

## Safe areas, system chrome, and cutouts

- **Safe areas and insets are occupied space.** Navigation bars, tab bars, keyboards, notches and Dynamic Island, rounded corners, gesture indicators, and camera cutouts cover parts of the window. Backgrounds and scrollable content may extend underneath them, but titles, buttons, fields, links, and other key information must stay inside safe areas.
- **Android edge-to-edge:** draw behind system bars and handle **separate insets** for the status bar, navigation bar, gesture area, and display cutout. Never place clickable or draggable areas inside the system gesture region. When bars are transparent, status icons and action buttons still need sufficient contrast. Content may scroll under a bar, but key actions must not be obscured.
- **Apple:** respect safe areas, layout margins, and readable width. Avoid placing controls against edges or where they conflict with system gestures. Do not apply dimensions from another platform, such as tvOS's 60/80pt, to iPhone.
- **HarmonyOS:** when a camera cutout would cover important information or interactive elements, including top/bottom tabs, toolbars, titles, search fields, inputs, FABs, or notification banners, offset only the affected elements. Floating controls, lists, and cards that are not obscured need not all detour around it; avoid large asymmetric whitespace created merely to avoid the cutout. Check portrait and landscape.
- **One UI:** Samsung's official grid guidance requires information and interactive components to keep **at least 24dp margins on left and right** to clear curved edges. Edge **Reject zones** and **Grip zones** guard against accidental palm and multi-finger input; do not place key actions in edge areas the system rejects.

## Touch target reference

| Platform or standard | Target | Rule and exceptions |
|---|---|---|
| **Apple iOS/iPadOS (HIG)** | **44×44pt** | Default controls are about 44pt, and tappable areas should reach at least 44pt. HIG also lists platform-specific compact exceptions, including a **28×28pt absolute minimum**; that is not a general target. Small icons and borderless controls need sufficient hit area or spacing. |
| **Material 3 / Android** | **48×48dp** | A visible icon may be 24dp, but its hit area is at least 48dp. Leave about **8dp** between touch targets. Material's roughly **7–10mm** physical comfort reference applies to target sizing. |
| **HarmonyOS** | Recommended **48×48vp**; mandatory items never below **40×40vp** | Applies to phone, tablet, and foldable tap areas. For wearables, the recommendation is **46vp** and the minimum is **40vp**. Slider controls must be at least **20% of screen height** on phones and foldables. |
| **WCAG 2.2 AA** (Web/H5 reference) | Minimum **24×24 CSS px** | The spacing and other exceptions must be met. Enhanced success criterion 2.5.5 sets **44×44 CSS px**. This is a Web baseline, not a replacement for native 44pt/48dp targets. |
| **Mini-programs** | Follow host touch targets | Finger precision is much lower than pointer precision. Avoid tiny or crowded buttons; prefer official host components so hit areas and feedback match the host. |

- **The hit area is larger than the visual.** A 24dp icon inside a 48dp invisible target is normal and recommended. Space adjacent targets so tapping A never lands on B.
- **If it is clickable, it must look clickable.** Links, icon buttons, and fully tappable rows need clear affordance and pressed feedback. Distinguish disabled state from the reason a control is unavailable.
- **Input method changes the target.** Mouse and trackpad targets can be smaller but still need hover and focus feedback. TV remotes, vehicles, and wearables have different viewing distance and attention constraints; re-evaluate the layout for each form factor instead of copying phone values.

## Ergonomics and reachability

- **Put frequent actions in the natural thumb zone.** In one-handed phone use, the middle and lower areas are easier to reach; the top-right corner is harder on large screens. Toolbars suit low-frequency global actions; do not put the only main action in the farthest corner.
- **Allocate by frequency, not symmetry.** Make frequent actions large and close. Move destructive and infrequent actions back and separate them. Do not fill a bottom bar with low-frequency entries just because they fit.
- **Two hands and landscape:** watch for palm tactile errors and occlusion when gripping horizontally. Do not place primary actions against the bottom gesture area. Video and camera controls must avoid covering or being covered by the hands.
- **Keep actions discoverable.** Hidden gestures are accelerators, never the only entry. Provide visible controls for common actions and a contextual hint at least on first use.
- **Respect platform placement logic.** One UI places primary actions in the lower reachable area. Android bottom navigation is the default mental model for top-level phone destinations. iOS places toolbars and tab bars at the bottom. Do not blend an Android bottom FAB with an iOS tab bar into a hybrid shell with no platform logic.

## Adaptive layout by window size, not device name

### Android window size classes

| Class | Width breakpoint | Height breakpoint (where applicable) |
|---|---|---|
| Compact | < 600dp | < 480dp |
| Medium | 600–839dp | 480–899dp |
| Expanded | 840–1199dp | ≥ 900dp |
| Large | 1200–1599dp | — |
| Extra-large | ≥ 1600dp | — |

- Choose layout from the **actual available window**, not device model, orientation, or physical screen size. Split screen, multiple windows, desktop windowing, and folding all change available size. Check height too: a wide but short window should not inherit a tall-tablet layout.
- **Breakpoints are not the endpoint.** Material 3's pane system supports one to three panes that sit side by side, stack, float, or dock. Components may resize, show or hide, or change presentation, such as an extended FAB becoming a standard FAB or a navigation rail expanding. Android guidance describes compact windows with one pane, medium with one or two, and large/extra-large with multiple panes, but content determines the final choice.
- **Use a progressive hierarchy:** single column on a narrow phone → rail plus one or two panes at medium sizes → persistent navigation plus side-by-side list and detail on large screens. A bottom sheet may become a side sheet or dialog on large screens. Do not stretch fields or a bottom bar across the full width.
- **Android 16 change:** for apps targeting the new version with minimum width **≥ 600dp**, the system ignores fixed orientation, aspect ratio, and non-resizable restrictions. Design for resizable windows instead of forcing portrait to solve tablet and foldable layouts. Confirm the current migration documentation for exact applicability.
- **iPadOS:** combine compact and regular size classes rather than hard-coding "iPhone" and "iPad". Support Split View, Slide Over, external keyboards and pointers, and multitasking. A tab bar may adapt to a sidebar at regular wide sizes; multi-column layouts must keep the current selection consistent.
- **Foldables:** the cover display is usually compact and portrait; the unfolded display may be wide and nearly square; a half-fold can create tabletop or book postures. Preserve the browsing position, input, and media progress across switches. In a supported posture, content may occupy the upper half and controls the lower half; never straddle key interactions across the hinge or crease. Samsung One UI also calls for a clear visual transition into and out of Flex mode.
- **Rotation:** allow portrait and landscape and keep state unless there is a strong reason not to, such as a game with a fixed camera angle. Do not stretch list rows into hard-to-scan lines in landscape. Xiaomi's large-screen standard requires **at least one portrait and two landscape orientation sets**; games may fix orientation, but must inform users when auto-rotate is enabled.
- **Large screens should not have black bars or empty shells.** Use available space while keeping a reasonable reading density. Give dialogs, menus, lists, and inputs maximum widths. If inner and outer foldable screens use different layouts, do not flash white or lose state on the switch.
- **Multiple windows:** adapt to the actual window size. Do not let a full-height gesture area or full-screen scrim obstruct another window. Keep focus, software keyboard behavior, and dragging consistent across windows.

## Large text, orientation, and hardware input

- **Text scales with system settings.** Use Dynamic Type on iOS, scalable `sp` on Android, and system font size on HarmonyOS; Xiaomi's large-screen standard requires responding to system font-size levels without breaking the layout. Line heights, button widths, row containers, labels, and icons must grow with text. Wrap, stack vertically, hide secondary columns, or make content scroll as needed; never truncate critical information.
- **Test extremes.** Apple HIG recommends supporting larger accessibility font sizes up to roughly **200%** where possible. Before release, complete key tasks at the system's maximum font size, including error messages, buttons, and critical numbers such as prices and amounts.
- **Do not lock typography as a shortcut.** Fixed-height buttons, single-line text containers, and absolute positioning are major causes of overlap at large sizes.
- **Hardware input:** when tablets, foldables, or desktop-like windows support external keyboards, verify Tab order, visible focus, Esc/Enter semantics, and shortcuts. For mouse and trackpad, ensure every hover detail or action has a keyboard-focus equivalent, and keep wheel/trackpad scrolling working in pointer contexts. Offer a context menu only where real commands exist and platform convention fits, not on every scrollable area. Do not assume Android large screens and desktop windows are touch-only.

## Related skills

- **App entry and review:** `app-experience-foundations` is the entry for scope and flows; `app-review-and-handoff` covers review, evidence, and source routing.
- **App neighbors:** `app-platform-adaptation` covers platform-specific expectations; `app-visual-roles-and-icons` owns visual roles and appearance modes; `app-privacy-and-accessibility` owns accessibility acceptance and input alternatives.
- **Cross-family:** `interaction-motion` owns transitions; `gesture-haptics-and-sound` owns gestures; `web-responsive-and-input` and `web-keyboard-focus-and-dialogs` cover browser H5 adaptation and keyboard or pointer behavior.
- **Implementation and evidence:** implement with `code-change-practices`; verify with `testing-strategy` and `ui-evidence-and-recheck`.

## Sources and provenance

Official platform guidance checked at the research baseline, **2026-12-18 (Asia/Shanghai)**:

- Apple HIG: [Layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).
- Google: [Material 3 designing for accessibility](https://m3.material.io/foundations/designing/structure), [layout overview](https://m3.material.io/foundations/layout/understanding-layout/overview), [color roles and accessibility context](https://m3.material.io/styles/color/roles).
- Android: [Layout basics](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics), [grids and units](https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units), [edge-to-edge design](https://developer.android.com/design/ui/mobile/guides/layout-and-content/edge-to-edge), [adapt layouts](https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout), [use window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes), [app orientation, aspect ratio, and resizability](https://developer.android.com/develop/ui/compose/layouts/adaptive/app-orientation-aspect-ratio-resizability).
- HarmonyOS: [General app UX experience standard V31, updated 2026-10-28](https://developer.huawei.com/consumer/cn/doc/design-guides/ux-guidelines-general-0000001760708152).
- Samsung One UI: [Grid system](https://developer.samsung.com/one-ui/layout/grid.html), [Designing for foldables](https://developer.samsung.com/one-ui/largescreen-and-foldable/designing_for_foldable.html).
- Xiaomi: [Large-screen app UX experience standard, updated 2025-07-31](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2040); WeChat: [Mini Program Design Guide, updated 2026-04-20](https://developers.weixin.qq.com/miniprogram/design/?lang=en).
- W3C: [WCAG 2.2 target size minimum](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), used only as Web/H5 reference.

The numerical platform targets and named system behaviors above are official guidance from their cited owners. The layout heuristics and synthesis are team baseline. Platform names are trademarks of their owners.
