---
name: flutter-data-and-networking
description: >-
  Use when implementing HTTP requests with package:http, manual JSON
  serialization (dart:convert, fromJson/toJson with Dart 3 pattern matching),
  background JSON parsing with Isolate.run or compute(), or wiring async data
  fetches into Flutter FutureBuilder/ViewModels without leaking http.Client or
  breaking Flutter Web with dart:io imports.
license: MIT
compatibility: Dart SDK (dart:convert, package:http); Flutter SDK only for compute() and UI integration.
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Dart/Flutter Networking, JSON Serialization, and Background Parsing

Apply alongside `flutter-engineering-guardrails`. Respect the repository's existing HTTP client (`dio`, `http`, generated client) and serialization library (`json_serializable`, `freezed`, `dart_mappable`, or manual `dart:convert`) per R0a & R2—never swap libraries unasked.

## 1. Platform Permissions (Flutter Apps)

Only add permissions the app actually needs:
- **Android (`android/app/src/main/AndroidManifest.xml`):**
  ```xml
  <uses-permission android:name="android.permission.INTERNET" />
  ```
- **macOS (`macos/Runner/DebugProfile.entitlements` and `Release.entitlements`):**
  ```xml
  <key>com.apple.security.network.client</key>
  <true/>
  ```

## 2. HTTP Client Discipline (R3, R4, R8)

- **Inject and own `http.Client`:** pass `http.Client` through constructors so callers reuse connections and tests inject `MockClient` (`package:http/testing.dart`). The owner closes it via `client.close()` inside `dispose()`/`close()`. Avoid scattered top-level `http.get(...)` calls.
- **No `dart:io` in cross-platform or UI code:** do **not** import `dart:io` for `HttpHeaders` constants in Flutter widgets or shared web-compatible packages—it fails to compile on Web. Use plain lowercase header strings (`'authorization'`, `'accept'`, `'content-type'`).
- **Timeouts & failures:** attach `.timeout(...)` to network requests, distinguish timeout vs network error vs non-2xx HTTP status, and throw typed exceptions on failure. Never return `null` silently on HTTP errors (callers cannot differentiate empty data from failure).
- **Security & privacy:** never hardcode API keys or bearer tokens in source, and never log `Authorization` headers, cookies, or raw sensitive response bodies.
- **URIs:** build URLs with `Uri.https(...)` / `Uri.http(...)` (or `Uri.parse` for validated config URLs) so query parameters are properly escaped.

## 3. Manual JSON Serialization (`dart:convert`)

Cast `jsonDecode(...)` strictly to `Map<String, Object?>` or `List<Object?>`—avoid leaking `dynamic` through models. Validate structure with Dart 3 pattern matching and throw `FormatException` on mismatched schemas.

```dart
import 'dart:convert';
import 'package:http/http.dart' as http;

class User {
  const User({required this.id, required this.name, required this.email});

  final int id;
  final String name;
  final String email;

  factory User.fromJson(Map<String, Object?> json) {
    return switch (json) {
      {
        'id': final int id,
        'name': final String name,
        'email': final String email,
      } =>
        User(id: id, name: name, email: email),
      _ => throw const FormatException('Invalid User JSON shape.'),
    };
  }

  Map<String, Object?> toJson() => {'id': id, 'name': name, 'email': email};
}

class ApiException implements Exception {
  const ApiException(this.statusCode, this.message);

  final int statusCode;
  final String message;

  @override
  String toString() => 'ApiException($statusCode): $message';
}

class UserClient {
  UserClient({required http.Client client, required this.baseHost})
      : _client = client;

  final http.Client _client;
  final String baseHost;

  Future<User> fetchUser(int id, {String? bearerToken}) async {
    final headers = <String, String>{
      'accept': 'application/json',
      if (bearerToken != null) 'authorization': 'Bearer $bearerToken',
    };

    final response = await _client
        .get(Uri.https(baseHost, '/users/$id'), headers: headers)
        .timeout(const Duration(seconds: 15));

    if (response.statusCode != 200) {
      throw ApiException(response.statusCode, 'Failed to load user $id.');
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, Object?>) {
      throw const FormatException('Expected a JSON object for User.');
    }
    return User.fromJson(decoded);
  }

  void close() => _client.close();
}
```

## 4. Background Parsing (Evidence-Based, R7)

Do not spin up an isolate for tiny payloads (isolate spawn/copy overhead can exceed parsing time). Offload JSON decoding/mapping only when payload size or profiling shows work exceeding the frame budget (~16 ms at 60 Hz):

- **Pure Dart (VM/CLI/server):** use `Isolate.run(() => parseUsers(body))` (`dart:isolate`).
- **Flutter (mobile/desktop/Web):** use `compute(parseUsers, body)` (`package:flutter/foundation.dart`), where `parseUsers` is a **top-level or static function** so closures do not capture non-sendable widget state.

```dart
import 'dart:convert';
import 'package:flutter/foundation.dart';

List<User> parseUsers(String body) {
  final decoded = jsonDecode(body);
  if (decoded is! List<Object?>) {
    throw const FormatException('Expected a JSON array of Users.');
  }
  return [
    for (final item in decoded)
      if (item is Map<String, Object?>)
        User.fromJson(item)
      else
        throw const FormatException('Expected each item to be a JSON object.'),
  ];
}

Future<List<User>> decodeUsersInBackground(String body) {
  return compute(parseUsers, body);
}
```

## 5. Safe Flutter UI Integration

- **Never create a `Future` inside `build()`:** store it in `initState` (or inside your existing ViewModel/controller) so unrelated rebuilds do not re-fire network requests.
- **Own and close the client:** close any `http.Client` created by a `State` inside `dispose()` (never dispose an injected client owned by a parent).
- **Handle all states:** explicitly render loading, error (with retry action), empty, and success states. Guard `if (!mounted) return;` before calling `setState` after an `await`.

```dart
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

class UserCard extends StatefulWidget {
  const UserCard({super.key, required this.userId, required this.baseHost});

  final int userId;
  final String baseHost;

  @override
  State<UserCard> createState() => _UserCardState();
}

class _UserCardState extends State<UserCard> {
  late final UserClient _client;
  late Future<User> _userFuture;

  @override
  void initState() {
    super.initState();
    _client = UserClient(client: http.Client(), baseHost: widget.baseHost);
    _userFuture = _client.fetchUser(widget.userId);
  }

  @override
  void didUpdateWidget(covariant UserCard oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.userId != widget.userId) {
      _userFuture = _client.fetchUser(widget.userId);
    }
  }

  @override
  void dispose() {
    _client.close();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<User>(
      future: _userFuture,
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return Center(child: Text('Error: ${snapshot.error}'));
        }
        final user = snapshot.data;
        if (user == null) {
          return const Center(child: Text('No user data'));
        }
        return ListTile(title: Text(user.name), subtitle: Text(user.email));
      },
    );
  }
}
```
