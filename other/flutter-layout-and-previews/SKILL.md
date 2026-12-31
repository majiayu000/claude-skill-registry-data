---
name: flutter-layout-and-previews
description: >-
  Use when building adaptive or responsive Flutter layouts (LayoutBuilder,
  MediaQuery.sizeOf, Expanded/Flexible, ConstrainedBox, SliverGrid),
  diagnosing layout constraint or overflow errors ("RenderFlex overflowed",
  "Vertical viewport was given unbounded height", "InputDecorator...unbounded
  width", "Incorrect use of ParentData widget"), or creating interactive
  @Preview / MultiPreview widget previews with package:flutter/widget_previews.dart.
  Applies to Flutter UI only; skip for pure-Dart packages.
license: MIT
compatibility: Flutter SDK. Widget Previewer features require Flutter 3.47+ (verify project SDK per R0a).
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Flutter Adaptive Layouts, Constraint Debugging, and Widget Previews

Apply these workflows together with `flutter-engineering-guardrails`. Before writing imports or API calls, check `pubspec.yaml` and the resolved SDK (R0a): default to `package:flutter/material.dart` (or `package:flutter/widgets.dart`), and use decoupled UI packages such as `package:material_ui/material_ui.dart` only when declared by the project.

## 1. Adaptive and Responsive Layouts

Measure the space the app window actually receives, not the physical device label.

- **Window size:** use `MediaQuery.sizeOf(context)` so widgets rebuild only when size changes, not on keyboard/padding updates.
- **Parent constraints:** use `LayoutBuilder` and inspect `constraints.maxWidth` to switch layouts inside split-screen, desktop, foldable, and resizable windows.
- **Avoid brittle signals:** never use `kIsWeb` as a width breakpoint, never check device type ("phone" vs "tablet"), and avoid `MediaQuery.orientationOf` / `OrientationBuilder` near the root to switch layouts.
- **Space distribution:** use `Expanded` (tight fill) and `Flexible` (bounded, allowed to shrink) as direct children of `Row`, `Column`, or `Flex`.
- **Readable line lengths & large screens:** wrap content blocks, forms, and long lists in `Center` + `ConstrainedBox(constraints: BoxConstraints(maxWidth: 800))` (or project design tokens). Upgrade unbounded vertical lists to `GridView.builder` with `SliverGridDelegateWithMaxCrossAxisExtent` when multi-column density helps. Always use lazy `.builder` constructors for dynamic or large lists.
- **Orientation & inputs:** do not lock screen orientation by default (foldables and large-screen tiers require both orientations and resizing). If a strict business requirement locks orientation, use the `Display` API rather than `MediaQuery` in compatibility mode. Keep touch targets accessible, support keyboard/focus traversal, hover/mouse/trackpad input, and respect text scaling.

### Example: Adaptive Shell with Bounded Content

```dart
import 'package:flutter/material.dart';

const double _wideLayoutMinWidth = 600;

class AdaptiveCatalogPane extends StatelessWidget {
  const AdaptiveCatalogPane({
    super.key,
    required this.sidebar,
    required this.content,
  });

  final Widget sidebar;
  final Widget content;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        if (constraints.maxWidth >= _wideLayoutMinWidth) {
          return Row(
            children: [
              SizedBox(width: 260, child: sidebar),
              const VerticalDivider(width: 1),
              Expanded(child: content),
            ],
          );
        }
        return content;
      },
    );
  }
}

class ReadableList extends StatelessWidget {
  const ReadableList({super.key, required this.items});

  final List<String> items;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 800),
        child: ListView.builder(
          itemCount: items.length,
          itemBuilder: (context, index) => ListTile(title: Text(items[index])),
        ),
      ),
    );
  }
}
```

## 2. Debugging Constraint and Overflow Errors

Remember Flutter's layout protocol: **Constraints go down. Sizes go up. Parent sets position.**

| Error Signature | Root Cause | Minimal Fix |
| --- | --- | --- |
| `Vertical viewport was given unbounded height` | Scrollable (`ListView`, `GridView`) directly inside an unconstrained vertical `Column` | Wrap the scrollable in `Expanded` (to consume remaining space) or `SizedBox(height: ...)` for an intentional fixed viewport |
| `An InputDecorator...cannot have an unbounded width` | `TextField` / `TextFormField` directly inside a `Row` | Wrap the field in `Expanded` or `Flexible` (or give it an explicit `SizedBox(width: ...)`) |
| `RenderFlex overflowed by X pixels` | `Row`/`Column` children ask for more space than allocated (also check large text scaling) | Wrap overflowing `Text`/child in `Expanded` or `Flexible`, or allow scrolling/wrapping when content is legitimately taller/wider |
| `Incorrect use of ParentData widget` | `Expanded`/`Flexible` outside `Flex`, or `Positioned` outside `Stack` | Move the parent-data widget so it is a direct child of its required ancestor (remove intermediate wrappers) |
| `RenderBox was not laid out` | Cascading side effect of an earlier layout failure | Ignore this line and fix the first constraint error higher in the stack trace |

### Diagnostic Loop

1. Capture the exact primary exception from `get_runtime_errors` (if Dart/Flutter MCP is attached) or from debug console / `flutter test --no-pub`.
2. Inspect the failing widget's incoming constraints via `widget_inspector` (MCP) or by checking the immediate parent in source.
3. Apply the smallest constraint fix matching the table above—do not hide overflows with arbitrary clipping.
4. Trigger `hot_reload` (MCP) or re-run the targeted widget test across both narrow (e.g., `320px`) and wide widths plus elevated text scale (`1.5–2.0`).

## 3. Interactive Widget Previews

On Flutter 3.47+ (verify SDK first per R0a), import `package:flutter/widget_previews.dart` to render isolated widgets in the Widget Previewer.

- **Valid `@Preview` targets:** top-level functions, static methods, or public widget constructors/factories with **no required parameters** returning `Widget` or `WidgetBuilder`.
- **Key parameters:** `name`, `group`, `size`, `textScaleFactor`, `wrapper`, `theme` (returning a `PreviewThemeData` subclass), `brightness`, and `localizations`.
- **Reusable previews:** subclass `Preview` for shared project themes/wrappers and `MultiPreview` for matrices (such as light + dark). Override `transform()` to compute dynamic names or theme builders that cannot be expressed in a `const` constructor.
- **Web-environment limits:** the previewer runs on Web:
  - Avoid transitive `dart:io` or `dart:ffi` dependencies in previewed trees (use fakes, wrappers, or conditional imports).
  - Reference package assets with package paths (`packages/<pkg>/assets/...`).
  - Keep annotation callback arguments public and constant.
  - Set `size:` explicitly for widgets that expand or expect bounded constraints (unconstrained previews default to roughly half the viewport).
  - The previewer caches artifacts in `.widget_preview/` at the project root.
- **Running:** in supported IDEs open the **Flutter Widget Preview** sidebar; from CLI run `flutter widget-preview start`. After editing global/static state use global hot restart; for local state use the card's individual hot restart.

### Example: Custom Theme Preview and Light/Dark `MultiPreview`

```dart
import 'package:flutter/material.dart';
import 'package:flutter/widget_previews.dart';

final class AppPreviewTheme extends PreviewThemeData {
  const AppPreviewTheme({this.brightness});

  final Brightness? brightness;

  @override
  Widget apply(BuildContext context, Widget child) {
    final resolved = brightness ??
        MediaQuery.maybePlatformBrightnessOf(context) ??
        Brightness.light;
    return Theme(
      data: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.teal,
          brightness: resolved,
        ),
      ),
      child: child,
    );
  }
}

final class LightDarkPreview extends MultiPreview {
  const LightDarkPreview({required this.name, this.group = 'Components'});

  final String name;
  final String group;

  @override
  List<Preview> get previews => const [
        Preview(brightness: Brightness.light),
        Preview(brightness: Brightness.dark),
      ];

  @override
  List<Preview> transform() {
    return super.transform().map((preview) {
      final b = preview.brightness ?? Brightness.light;
      return (preview.toBuilder()
            ..group = group
            ..name = '$name (${b.name})'
            ..theme = () => AppPreviewTheme(brightness: b))
          .build();
    }).toList();
  }
}

@LightDarkPreview(name: 'Empty State Card')
Widget emptyStateCardPreview() => const Card(
      child: Padding(
        padding: EdgeInsets.all(16),
        child: Text('No items yet'),
      ),
    );
```

> Note: verify the exact `PreviewBuilder` method (`build()` vs `toPreview()`) against your resolved Flutter SDK's `package:flutter/widget_previews.dart` source before committing (R0a).
