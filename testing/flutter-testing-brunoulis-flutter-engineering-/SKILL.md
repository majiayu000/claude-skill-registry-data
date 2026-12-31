---
name: flutter-testing
description: >-
  Use when writing, debugging, or migrating Dart and Flutter tests: unit tests
  with package:test or package:checks, widget tests with WidgetTester/Finder/Matcher,
  integration tests with integration_test and Flutter Driver/MCP, mocks with
  mockito (@GenerateNiceMocks) or mocktail, or LCOV test coverage reports.
  Respects existing project test conventions and avoids leaky test fixtures.
license: MIT
compatibility: Dart SDK for pure-Dart unit tests; Flutter SDK for widget and integration tests.
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Dart and Flutter Testing Strategy

Apply alongside `flutter-engineering-guardrails`. Match the target package's SDK and existing test helpers (R0a & R2): do not introduce Flutter dependencies into pure-Dart packages, and do not switch mocking or assertion libraries unasked.

## 1. Choose the Right Layer and Runner

| Package / Goal | Location | Command |
| --- | --- | --- |
| Pure-Dart unit / CLI / service | `test/**/*_test.dart` | `dart test` |
| Flutter unit & widget tests | `test/**/*_test.dart` | `flutter test --no-pub <path>` |
| Integration / E2E tests | `integration_test/*_test.dart` | `flutter drive --driver=test_driver/integration_test.dart --target=integration_test/app_test.dart` (or `flutter test integration_test` on supported targets) |

Mirror the `lib/` directory structure under `test/`. For bug fixes and refactors, observe the regression test **fail before** applying the fix and **pass after**.

## 2. Unit Tests (`package:test` & `package:checks`)

- Use `group()`, `test()`, `setUp()`, and `tearDown()` (or `addTearDown()`) to isolate state and clean up temp dirs, streams, and clients.
- Use `async`/`await` for asynchronous tests; avoid arbitrary `Future.delayed` sleeps—coordinate joins/races deterministically with `Completer` and await an observable event before asserting call counts.
- If the project uses `package:checks` (or the user asks to migrate from `package:matcher`):

| `package:matcher` | `package:checks` |
| --- | --- |
| `expect(x, equals(y))` | `check(x).equals(y)` |
| `expect(x, isTrue)` / `isNull` | `check(x).isTrue()` / `isNull()` |
| `expect(x, isA<T>())` | `check(x).isA<T>()` |
| `expect(list, contains(v))` | `check(list).contains(v)` |
| `expect(fn, throwsA(isA<FormatException>()))` | `check(fn).throws<FormatException>()` |
| `await expectLater(fut, completes)` | `await check(fut).completes()` |
| `expect(obj, predicate(...))` | `check(obj).has((o) => o.field, 'field').equals(...)` |

Do not migrate an entire test suite from `expect` to `check` inside an unrelated task.

## 3. Widget Tests (`WidgetTester`)

- Wrap the widget under test in `MaterialApp` (or `Directionality` / `Localizations` if Material is unnecessary) so inherited themes and direction exist.
- Prefer semantic finders (`find.text`, `find.bySemanticsLabel`, `find.byKey(const ValueKey('...'))`, `find.byType`) over fragile tree indices.
- **Frame pumping:**
  - Static render: `await tester.pumpWidget(...)` then assert.
  - Discrete state update (tap, text entry): `await tester.pump()`.
  - Finite animations/transitions: `await tester.pumpAndSettle()`. **Never** call `pumpAndSettle()` on an infinite animation (such as a looping `CircularProgressIndicator`); pump explicit durations (`await tester.pump(const Duration(milliseconds: 300))`).
- **Scrolling:** call `await tester.scrollUntilVisible(itemFinder, 300, scrollable: listFinder)` before interacting with lazily built items.
- **Lifecycle safety in test widgets too:** always dispose controllers, focus nodes, and subscriptions in `State.dispose()` even inside sample/harness widgets.

### Example: Leak-Free Stateful Widget and Test

```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

class TodoComposer extends StatefulWidget {
  const TodoComposer({super.key});

  @override
  State<TodoComposer> createState() => _TodoComposerState();
}

class _TodoComposerState extends State<TodoComposer> {
  final _todos = <String>[];
  final _controller = TextEditingController();

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _addTodo() {
    final text = _controller.text.trim();
    if (text.isEmpty) return;
    setState(() {
      _todos.add(text);
      _controller.clear();
    });
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: Scaffold(
        body: Column(
          children: [
            TextField(key: const ValueKey('todo_input'), controller: _controller),
            Expanded(
              child: ListView.builder(
                itemCount: _todos.length,
                itemBuilder: (context, index) => ListTile(
                  title: Text(_todos[index]),
                ),
              ),
            ),
          ],
        ),
        floatingActionButton: FloatingActionButton(
          key: const ValueKey('todo_add'),
          onPressed: _addTodo,
          child: const Icon(Icons.add),
        ),
      ),
    );
  }
}

void main() {
  testWidgets('adds a trimmed todo and clears input', (tester) async {
    await tester.pumpWidget(const TodoComposer());
    expect(find.byType(ListTile), findsNothing);

    await tester.enterText(find.byKey(const ValueKey('todo_input')), '  Buy milk  ');
    await tester.tap(find.byKey(const ValueKey('todo_add')));
    await tester.pump();

    expect(find.text('Buy milk'), findsOneWidget);
    final field = tester.widget<TextField>(find.byKey(const ValueKey('todo_input')));
    expect(field.controller?.text, isEmpty);
  });
}
```

## 4. Test Doubles and Mocking (R2-Aware)

Use what the repository already uses:
- **Prefer hand-written fakes** for small interfaces, stateful repositories, or `http.Client` (`MockClient` from `package:http/testing.dart`).
- **If using `mockito`:**
  - Prefer `@GenerateNiceMocks([MockSpec<ApiClient>()])` and import the generated `.mocks.dart` file.
  - Use `when(mock.syncMethod()).thenReturn(value)` only for synchronous returns.
  - **Always** use `thenAnswer((_) async => value)` (or `Stream.value(...)`) for `Future`/`Stream` methods—never `thenReturn`.
  - Regenerate only after relevant interface changes with `dart run build_runner build --delete-conflicting-outputs` (scoped to what the project expects).
- **If using `mocktail`:** register fallback values in `setUpAll` only when `any()` is used with custom types, and use `thenAnswer` for async returns.

## 5. Integration Tests (`integration_test`)

1. Add `integration_test` and `flutter_test` as `dev_dependencies` (`sdk: flutter`) only when requested.
2. Place E2E tests in `integration_test/<name>_test.dart` starting with `IntegrationTestWidgetsFlutterBinding.ensureInitialized();`.
3. Add stable `ValueKey`s to critical interactive targets.
4. Provide `test_driver/integration_test.dart`:
   ```dart
   import 'package:integration_test/integration_test_driver.dart';

   Future<void> main() => integrationDriver();
   ```
5. **Optional MCP exploration:** if Dart/Flutter MCP exposes app-driver tools (`launch_app` / `dtd`, `widget_inspector`, `flutter_driver_command`), use them on a dedicated test entrypoint (`enableFlutterDriverExtension()`) to map keys and validate flows, then convert those steps into permanent `integration_test/` assertions. Remember to keep `enableFlutterDriverExtension()` out of production release entrypoints.
6. **Execution targets:**
   - Android/iOS device or simulator: `flutter drive --driver=test_driver/integration_test.dart --target=integration_test/app_test.dart`
   - Chrome: start `chromedriver --port=4444` and pass `-d chrome`
   - Performance traces: wrap actions with `binding.traceAction(...)` and summarize via `driver.TimelineSummary` in a dedicated `test_driver/perf_driver.dart`.

## 6. Coverage (LCOV)

- **Flutter:** `flutter test --no-pub --coverage` writes `coverage/lcov.info`.
- **Pure Dart:** with `coverage` in `dev_dependencies`, run `dart test --coverage=coverage` followed by `dart run coverage:format_coverage --lcov --in=coverage --out=coverage/lcov.info --report-on=lib --check-ignore`.
- Use `// coverage:ignore-line` sparingly for genuinely unreachable defensive paths. Do **not** add `// coverage:ignore-file` to hide untested business logic or inflate percentages.
