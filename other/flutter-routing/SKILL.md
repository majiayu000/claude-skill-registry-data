---
name: flutter-routing
description: >-
  Use when configuring declarative URL routing with go_router, MaterialApp.router,
  nested stateful tabs (StatefulShellRoute, StatefulNavigationShell), web path
  URL strategy, or Android/iOS deep links (App Links, Universal Links,
  assetlinks.json, apple-app-site-association, FlutterDeepLinkingEnabled).
  Applies to Flutter apps; respect existing routers instead of migrating unasked.
license: MIT
compatibility: Flutter SDK; go_router when using declarative URL routing (verify resolved version in pubspec.lock).
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Flutter Declarative Routing and Deep Linking

Apply alongside `flutter-engineering-guardrails`.

## 1. Check Existing Navigation First (R0a & R2)

Before editing routes:
- Inspect `pubspec.yaml`, `pubspec.lock`, and existing `Navigator`, `go_router`, `auto_route`, or other routing calls.
- **Do not mix navigation styles** (e.g., `Navigator.push`, `Get.to`, and `context.go` in the same app unless explicitly isolated) and **do not migrate an existing router** unless requested with a migration plan.
- Verify the installed `go_router` version and its API docs before writing route builders or redirects.

## 2. Declarative Setup with `go_router`

Core building blocks:
- `GoRouter` defines the route tree, `initialLocation`, `redirect` guards, and `errorBuilder`.
- `GoRoute` maps a path pattern (e.g., `details/:id`) to a screen using `state.pathParameters` and `state.uri.queryParameters`.
- `StatefulShellRoute.indexedStack` preserves navigation stack and widget state per tab branch via `StatefulNavigationShell`.
- `usePathUrlStrategy()` (from `package:flutter_web_plugins/url_strategy.dart`) removes `#` from web URLs; ensure the hosting server rewrites unknown paths to `index.html`.

Keep a single owner for the `GoRouter` instance (do not recreate `GoRouter` inside `build()`, which resets the navigation stack on rebuilds).

```dart
import 'package:flutter/material.dart';
import 'package:flutter_web_plugins/url_strategy.dart';
import 'package:go_router/go_router.dart';

void main() {
  usePathUrlStrategy();
  runApp(const App());
}

final GoRouter _router = GoRouter(
  initialLocation: '/home',
  routes: [
    StatefulShellRoute.indexedStack(
      builder: (context, state, navigationShell) {
        return NavShell(navigationShell: navigationShell);
      },
      branches: [
        StatefulShellBranch(
          routes: [
            GoRoute(
              path: '/home',
              builder: (context, state) => const HomeScreen(),
              routes: [
                GoRoute(
                  path: 'details/:id',
                  builder: (context, state) {
                    final id = state.pathParameters['id'];
                    if (id == null || id.isEmpty) {
                      return const NotFoundScreen();
                    }
                    return DetailsScreen(id: id);
                  },
                ),
              ],
            ),
          ],
        ),
        StatefulShellBranch(
          routes: [
            GoRoute(
              path: '/settings',
              builder: (context, state) => const SettingsScreen(),
            ),
          ],
        ),
      ],
    ),
  ],
  errorBuilder: (context, state) => const NotFoundScreen(),
);

class App extends StatelessWidget {
  const App({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      routerConfig: _router,
      title: 'App',
    );
  }
}

class NavShell extends StatelessWidget {
  const NavShell({super.key, required this.navigationShell});

  final StatefulNavigationShell navigationShell;

  void _onDestinationSelected(int index) {
    navigationShell.goBranch(
      index,
      initialLocation: index == navigationShell.currentIndex,
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: navigationShell,
      bottomNavigationBar: NavigationBar(
        selectedIndex: navigationShell.currentIndex,
        onDestinationSelected: _onDestinationSelected,
        destinations: const [
          NavigationDestination(icon: Icon(Icons.home), label: 'Home'),
          NavigationDestination(icon: Icon(Icons.settings), label: 'Settings'),
        ],
      ),
    );
  }
}
```

### Navigation Call Semantics
- `context.go('/home/details/42')`: declarative—replaces the current stack to match the target route tree.
- `context.push('/home/details/42')`: imperative—pushes onto the current stack so `context.pop()` returns.
- `context.goNamed('details', pathParameters: {'id': '42'})`: uses named routes to avoid duplicating path strings.
- `context.pop()`: pops the top route; guard with `context.canPop()` when deep-linked directly onto a detail route.

### Auth and State Redirects
- Pass `refreshListenable` pointing to an existing auth/session listenable so `redirect` re-evaluates on login/logout without recreating `GoRouter`.
- Avoid redirect loops by checking `state.matchedLocation` before redirecting back to `/login`.
- Preserve the intended destination as a validated relative path (never blindly redirect to an arbitrary external URL).

## 3. Platform Deep Linking

Verify bundle IDs, team IDs, domains, and SHA-256 signing fingerprints with the user—never fabricate or commit placeholder production values.

### Android (App Links)
1. Add an `<intent-filter android:autoVerify="true">` inside `.MainActivity` in `android/app/src/main/AndroidManifest.xml`:
   ```xml
   <intent-filter android:autoVerify="true">
       <action android:name="android.intent.action.VIEW" />
       <category android:name="android.intent.category.DEFAULT" />
       <category android:name="android.intent.category.BROWSABLE" />
       <data android:scheme="https" android:host="example.com" />
   </intent-filter>
   ```
   (Include `http` only if genuinely required; avoid an overly broad `<data android:scheme="https" />` without `host`, which can claim unrelated links.)
2. Host `https://example.com/.well-known/assetlinks.json` (HTTPS, `application/json`, no redirect):
   ```json
   [{
     "relation": ["delegate_permission/common.handle_all_urls"],
     "target": {
       "namespace": "android_app",
       "package_name": "com.example.app",
       "sha256_cert_fingerprints": ["<SHA256_CERT_FINGERPRINT>"]
     }
   }]
   ```

### iOS (Universal Links)
1. In `ios/Runner/Info.plist`:
   ```xml
   <key>FlutterDeepLinkingEnabled</key>
   <true/>
   ```
   If the project uses a third-party deep-link plugin (e.g., `app_links`), set this to `<false/>` so handlers do not conflict.
2. In `ios/Runner/Runner.entitlements`:
   ```xml
   <key>com.apple.developer.associated-domains</key>
   <array>
     <string>applinks:example.com</string>
   </array>
   ```
3. Host `https://example.com/.well-known/apple-app-site-association` (no `.json` extension, served as `application/json` over HTTPS):
   ```json
   {
     "applinks": {
       "details": [{
         "appIDs": ["<TEAM_ID>.com.example.app"],
         "components": [{"/": "/*"}]
       }]
     }
   }
   ```

## 4. Verification

- **Widget tests:** pump `MaterialApp.router` with a fresh `GoRouter(initialLocation: ...)` per test to cover route resolution, missing/invalid parameters (`errorBuilder`), auth redirects, and tab state preservation.
- **Android device/emulator:**
  ```sh
  adb shell am start -a android.intent.action.VIEW -c android.intent.category.BROWSABLE -d "https://example.com/home/details/123" com.example.app
  ```
- **iOS simulator:**
  ```sh
  xcrun simctl openurl booted "https://example.com/home/details/123"
  ```
- **Web:** verify direct URL refresh, browser back/forward buttons, and SPA fallback rules on the host. Note that unit/widget tests do not prove OS-level App Link or Universal Link domain verification.
