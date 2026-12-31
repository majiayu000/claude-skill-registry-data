---
name: flutter-localization
description: >-
  Use when setting up or updating Flutter internationalization/localization
  (i18n/l10n), adding flutter_localizations and intl, configuring l10n.yaml,
  authoring .arb translation files, using ICU placeholders/plurals/selects,
  or fixing broken package:flutter_gen / synthetic-package imports.
  Applies to Flutter apps only; respect existing localization libraries.
license: MIT
compatibility: Flutter SDK with flutter_localizations and intl.
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Flutter Internationalization and Localization (l10n)

Apply alongside `flutter-engineering-guardrails`. Check `pubspec.yaml`, `pubspec.lock`, and any existing localization solution (e.g., `slang`, `easy_localization`, `intl_utils`) before changing setup (R0a & R2).

## 1. Modern Setup (No `synthetic-package`)

Flutter removed the synthetic `package:flutter_gen` package. Always generate localization files directly into the source tree (default `lib/l10n/`).

- **Never** set `synthetic-package: true` in `l10n.yaml`.
- **Never** import `package:flutter_gen/gen_l10n/app_localizations.dart`.
- **Always** import from your source tree (e.g., `import 'l10n/app_localizations.dart';`).

### Checklist
1. Add dependencies (only if not already present):
   ```sh
   flutter pub add flutter_localizations --sdk=flutter
   flutter pub add intl:any
   ```
   Confirm `pubspec.yaml` lists both under `dependencies` and enables code generation:
   ```yaml
   flutter:
     generate: true
   ```
2. Create `l10n.yaml` at the project root:
   ```yaml
   arb-dir: lib/l10n
   template-arb-file: app_en.arb
   output-localization-file: app_localizations.dart
   use-escaping: true
   ```
3. Run `flutter gen-l10n` (or `flutter pub get`) to generate `lib/l10n/app_localizations.dart` and per-locale files.
4. Wire delegates and `supportedLocales` into `MaterialApp` / `CupertinoApp`.

## 2. Delegates (R0a-Aware)

Match imports to the UI package the project actually declares:

**Standard Flutter (`package:flutter/material.dart`):**
```dart
import 'package:flutter/material.dart';
import 'l10n/app_localizations.dart';

class LocalizedApp extends StatelessWidget {
  const LocalizedApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      localizationsDelegates: AppLocalizations.localizationsDelegates,
      supportedLocales: AppLocalizations.supportedLocales,
      home: const HomePage(),
    );
  }
}
```
(`AppLocalizations.localizationsDelegates` includes `AppLocalizations.delegate`, `GlobalMaterialLocalizations.delegate`, `GlobalWidgetsLocalizations.delegate`, and `GlobalCupertinoLocalizations.delegate`.)

**Decoupled UI packages (`package:material_ui/material_ui.dart` / `package:cupertino_ui/cupertino_ui.dart`, only when declared in `pubspec.yaml`):**
- Spread `...GlobalMaterialLocalizations.delegates` (or `...GlobalCupertinoLocalizations.delegates`) alongside `AppLocalizations.delegate`.
- If you also import `GlobalWidgetsLocalizations` directly from `package:flutter_localizations/flutter_localizations.dart`, restrict it with `show GlobalWidgetsLocalizations` to avoid `ambiguous_import`.

## 3. Authoring `.arb` Files and ICU Formatting

Keep the template ARB (`app_en.arb`) authoritative with `@key` metadata descriptions, and mirror every key across all supported locale ARBs.

```json
{
  "@@locale": "en",
  "helloWorld": "Hello World!",
  "@helloWorld": {
    "description": "Greeting shown on the home screen"
  },
  "welcomeUser": "Welcome, {userName}",
  "@welcomeUser": {
    "description": "Personalized greeting",
    "placeholders": {
      "userName": {
        "type": "String",
        "example": "Alex"
      }
    }
  },
  "itemCount": "{count, plural, =0{No items} =1{1 item} other{{count} items}}",
  "@itemCount": {
    "description": "Number of items in the list",
    "placeholders": {
      "count": {
        "type": "int",
        "format": "compact"
      }
    }
  },
  "pronoun": "{gender, select, male{he} female{she} other{they}}",
  "@pronoun": {
    "description": "Third-person pronoun",
    "placeholders": {
      "gender": {
        "type": "String"
      }
    }
  }
}
```

Rules:
- **Never** concatenate translated fragments with `+` or string interpolation (word order differs across languages); use placeholders.
- **Always** include the `other` branch in `plural` and `select` expressions.
- For locale-aware dates and currency, specify `type: "DateTime"` / `"int"` / `"double"` with `format` metadata rather than hand-formatting strings.
- Prefer non-null access via `AppLocalizations.of(context)!` only when guaranteed beneath a localized `MaterialApp`/`CupertinoApp`; otherwise handle `null` or pass the localization object explicitly.
- Never silently hardcode English fallbacks for missing keys without reporting untranslated entries (`untranslated-messages-file` in `l10n.yaml` helps track gaps).

## 4. Verification

1. Run `flutter gen-l10n` (or `flutter pub get`) and fix any ARB syntax errors, mismatched placeholders, or missing `other` clauses.
2. Run `flutter analyze --no-pub` to confirm no broken `flutter_gen` imports or delegate ambiguities.
3. Add a widget test that pumps the target widget with at least two locales (including one long-string locale such as `de` or `es`, and an RTL locale like `ar` when supported) plus elevated `MediaQuery` text scale (`1.5–2.0`) to catch clipping and overflow early.
