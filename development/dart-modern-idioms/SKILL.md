---
name: dart-modern-idioms
description: >-
  Use when writing or refactoring pure Dart 3+ code: Dart 3.13 primary
  constructors (class C(final int x);, this :, abbreviated new/factory syntax),
  pattern matching and sealed ADTs, strict type soundness/null safety/error
  handling, diagnosing pub version conflicts (dart pub outdated), or writing
  Effective Dart /// API documentation with {@example} directives. Pure Dart;
  no Flutter dependency required.
license: MIT
compatibility: Dart SDK >=3.0 for pattern matching/sealed types; Dart >=3.13 for stable primary constructors (3.12 requires --enable-experiment=primary-constructors).
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Modern Dart Idioms, Type Safety, Dependencies, and Documentation

Pure-Dart guide—never pull in Flutter widgets or `flutter_lints` for Dart-only packages. Check `pubspec.yaml` SDK constraints and resolved language version before adopting newer syntax (R0a).

## 1. Primary Constructors and Concise Syntax (Dart 3.13+)

- **Dart 3.13+:** enabled by default.
- **Dart 3.12:** requires `primary-constructors` experiment flag.
- **Dart 3.11 and earlier:** unsupported—keep standard constructors.

### Parameter Forms
1. **Declaring (`var` / `final`):** declares an instance field and initializes it in the header (`class Point(final int x, final int y);`).
2. **Initializing (`this.` / `super.`):** initializes an existing field or super parameter.
3. **Regular (no modifier):** available only during initialization (non-late field initializers and `this :` initializer lists); does **not** create a field.

```dart
class const Point(final int x, final int y) {
  this : assert(x >= 0 && y >= 0);

  new origin() : this(0, 0);
}

class Rect(final double width, final double height) {
  // Primary initializer scope: parameters are visible in non-late initializers.
  final double area = width * height;
}

class Derived(final int x, int parentValue) extends Base {
  this : super(parentValue);
}

extension type const UserId(int value); // Cannot use `var` on representation field.
```

### Abbreviated In-Body Constructors and Empty Bodies
- Empty bodies on classes, mixins, mixin classes, extensions, and extension types can end with `;`.
- Omit the class name inside the body with `new() {}`, `new named() {}`, `const new();`, `factory() => ...`, or `factory named() => ...`.

### Scoping & Diagnostics Rules
- **`late` restriction:** primary constructor parameters are **not** in scope inside `late` field initializers (compile-time error if referenced there).
- **Shadowing:** in non-late initializers `x` refers to the parameter; in `late` initializers `x` refers to an existing field.
- **Redirecting-only rule:** when a class, mixin class, or enum has a primary constructor, every other generative constructor must redirect directly or indirectly to it.
- **No mutation / double init:** primary parameters cannot be assigned during initialization, and a field cannot be initialized both in its declaration and in `this :` or as an initializing formal.

### Safe Migration Steps
1. Move plain `final`/`var` fields + matching generative constructor into the header; use `;` if the body becomes empty.
2. Move assertions and computed initializers into `this : ...` or non-late field initializers.
3. Convert other in-body generative constructors to redirecting `new named() : this(...);`.
4. Run `dart analyze` and `dart test`; do not rewrite untouched classes across unrelated files (R9).

## 2. Pattern Matching and Sealed ADTs (Dart 3+)

Reach for patterns when they clarify structure and enforce exhaustiveness—do **not** replace trivial `if (flag)` checks or single `is` type promotions.

- **Schema validation / JSON:** use map and list patterns (`case {'id': final int id, 'tags': final List<Object?> tags}:`).
- **Path / token splitting:** use list patterns with rest elements (`case ['api', 'v1', ...final rest]:`, `case [..., final parent, _]:`) instead of `.length` and index math.
- **Exhaustive state/result modeling:** pair `sealed class` hierarchies with `switch` expressions so missing branches fail to compile.
- **Multiple returns / unpacking:** destructure records and 3+ object fields (`final Config(:host, :port) = config;`).
- **Ranges & grouping:** combine relational (`>= 200 && < 300`), logical-or (`||`), and wildcard (`_`) patterns.

```dart
sealed class ParseResult;
final class ParsedValue(final String value) extends ParseResult;
final class ParseFailure(final String reason) extends ParseResult;

String formatResult(ParseResult result) => switch (result) {
      ParsedValue(:final value) => 'ok:$value',
      ParseFailure(:final reason) => 'err:$reason',
    };
```

## 3. Sound Types, Null Safety, Error Handling, and Analysis

- Enable strict analysis under `analyzer: language:` (`strict-casts: true`, `strict-inference: true`, `strict-raw-types: true`) when setting up or tightening a package (measure baseline first).
- Use explicit generics and casts rather than implicit `dynamic` downcasts.
- Use `_` wildcards (Dart 3.7+) for intentionally ignored locals/parameters.
- Catch `Exception` (or specific error types) for recoverable failures; never blanket-catch `Error` (`avoid_catching_errors`), and use `rethrow` to preserve stack traces.
- Run `dart analyze` and `dart fix --dry-run`. **Never** run repo-wide `dart fix --apply` without explicit user scope (R9), and **never** suppress diagnostics with `// ignore_for_file: type=lint`. Prefer targeted single-line `// ignore: <code>` with a brief reason when a suppression is genuinely justified.

## 4. Pub Dependency and Conflict Hygiene (R0a)

Inspect `pubspec.yaml`, `pubspec.lock`, and `.dart_tool/package_config.json` (or the workspace root for pub workspaces) before changing dependencies.

- **`dart pub outdated` columns:**
  - *Current:* locked in `pubspec.lock`.
  - *Upgradable:* newest allowed by `pubspec.yaml` constraints.
  - *Resolvable:* newest compatible across all dependencies.
  - *Latest:* newest published non-prerelease version.
- Use caret constraints (`^1.2.3`) for libraries/apps and enforce lockfiles in CI with `dart pub get --enforce-lockfile`.
- When resolving version conflicts, inspect `dart pub deps` to identify the exact constraining package before widening a range or overriding. Check migration notes/SDK constraints for any intentional bump—cleanup tasks do **not** authorize `dart pub upgrade`.

## 5. Effective Dart API Documentation (`///` and `{@example}`)

- Document **public APIs** with consecutive `///` lines (never `/** ... */`).
- First paragraph: single concise sentence ending with a period, followed by a blank `///` line before details (never an empty newline without `///`).
- **Openers:** noun phrase for properties (`/// The timeout duration.`); `"Whether..."` for booleans; third-person verb for methods (`/// Parses the input buffer.`).
- Place doc comments **before** annotations (`@override`, `@Deprecated`); omit redundant docs on unchanged overrides; document only the getter of a getter/setter pair.
- **No Javadoc tags** (`@param`, `@return`, `@throws`)—weave parameter/return/exception behavior into prose using `[identifier]` links (and `[ClassName.new]` for unnamed constructors).
- Extract multi-line examples into analyzable `.dart` files and inject them with `{@example /example/foo.dart#region}` using `// #region name`, `// #endregion name`, and `// #hide` markers so examples stay linted and runnable.
