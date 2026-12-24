---
name: android-architect
version: 1.2.0
description: Native Android and Jetpack Compose standards - AGP 9 built-in Kotlin, Compose BOM and SDK pairing, core library desugaring, KMP-ready day-one library choices and platform boundaries, Room with SQLCipher and schema export, Keystore AES-GCM and Tink (no EncryptedSharedPreferences), OIDC PKCE and Credential Manager passkeys, WorkManager, Glance widgets, Play Vitals and GlitchTip, Roborazzi matrix and TalkBack accessibility. Use when scaffolding, writing, or reviewing native Android Kotlin apps.
---

# Android Architect

Native Android and Jetpack Compose conventions. Targets **AGP 9.0.1**, **Kotlin 2.5.0**, **compileSdk 36**, **targetSdk 36**, and **minSdk 24**. Companion to [kotlin-architect](../../languages/kotlin-architect/SKILL.md) (language, Gradle, KSP, serialization, ktlint/detekt), [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) (platform shapes and accessibility), and [security-reviewer](../../quality/security-reviewer/SKILL.md). Pinned versions live in [STACK.md](STACK.md).

## 1. Gradle, AGP 9 and SDK pairing

- **AGP 9+ ships built-in Kotlin.** Never apply `org.jetbrains.kotlin.android` in app or library modules; configure `KotlinAndroidProjectExtension` directly inside `build-logic` convention plugins (no `subprojects {}`).
- **Pair Compose BOM to `compileSdk` and AGP.** `2026.08.00+` requires `compileSdk 37` and AGP `9.1.0`; keep `2026.04.01` on `compileSdk 36` + AGP `9.0.1`. Check R8 metadata support before advancing Kotlin ahead of AGP's bundled R8.
- **Enable core library desugaring whenever `minSdk < 26`** and `java.time` is used directly or inside OpenAPI-generated models. Wire `isCoreLibraryDesugaringEnabled = true` and `coreLibraryDesugaring(libs.desugar.jdk.libs)` once in the shared Android convention plugin so every library passes lint `[NewApi]`. If a second platform is plausible, keep `java.time` at the Android/UI edge and use `kotlinx-datetime` in domain/shared types.
- **Keep pure Kotlin modules Android-free.** `:core:model`, `:core:network`, `:core:data`, and `:core:testing` never import `android.*` or hold `Context`, and test with JUnit 5; use `kotlin.jvm` while single-target, or the KMP plugin with `commonMain`/`jvmMain` once a real second target exists. Only `:core:database`, `:core:designsystem`, `:sync`, `:feature:*`, and `:app` apply Android plugins.
- **Bundle fonts as `.ttf`/`.otf`**, never `.woff2`. Variable TTFs with `FontVariation.Settings` work on API 26+ and fall back cleanly on API 24-25.

## 2. KMP-ready boundaries from day one

Even if the app ships Android-only today, choose libraries that do not make a later iOS target a rewrite. The one timeless habit: **never pass `android.content.Context` into repositories, API clients or ViewModels.**

| Layer | Pick now | Avoid if iOS may come |
|---|---|---|
| Networking | Ktor (OkHttp engine on Android) | Retrofit/OkHttp types in domain or feature code |
| JSON | `kotlinx.serialization` | Gson/Moshi |
| DI | Koin or manual DI | Hilt/Dagger (the biggest KMP trap) |
| Persistence | Room with its KMP-compatible setup, or SQLDelight | Android-only Room/DAO patterns leaking out |
| Dates/time | `kotlinx-datetime` | `java.time`/`java.util.Date` in shared code |
| Money/decimals | `Long` minor units or a KMP decimal library | `java.math.BigDecimal` in shared/domain types |
| Key-value | DataStore | `SharedPreferences` |
| ViewModels | AndroidX `ViewModel` | `AndroidViewModel` (leaks `Application` context) |

- **Keep platform-only capabilities behind small interfaces at the Android edge:** Keystore, BiometricPrompt, Glance, WorkManager, Credential Manager, SQLCipher and notification APIs stay in Android modules; common/domain code depends on the port only.
- **Platform-only exceptions are allowed when an Android requirement wins** (SQLCipher, Glance, Credential Manager, OkHttp `Authenticator`), but never let their types reach `:core:model`, `:core:data` or a feature ViewModel.
- **Refactor shape:** later create `:shared` with `commonMain`/`androidMain`/`iosMain`, move models, Ktor client, persistence ports, repositories and ViewModels into `commonMain`, implement platform ports in each source set; keep Compose in `androidApp` for SwiftUI, or move it to `commonMain` for Compose Multiplatform.

## 3. Module layout and adaptive shell

- **Feature-first multi-module tree:** `:app`, `build-logic`, `:core/{designsystem,model,network,database,data,testing}`, `:sync`, and `:feature/<name>`. Features never depend on `:core:network` or `:core:database` directly; they receive domain models and callbacks.
- **Follow window size classes, never orientation or device labels:** Compact (`<600dp`: bottom bar + FAB, pushed secondary routes hide the bar and show a back arrow), Medium (`600-839dp`: navigation rail + FAB), Expanded (`840dp+`: permanent drawer + list-detail). Store breakpoints in one shared constant object.
- **Edge-to-edge and insets:** call `enableEdgeToEdge()`, apply `safeDrawingPadding()` and IME padding on modal sheets, and use `heightIn(min = ...)` rather than fixed heights so 200% font scale never clips.
- **Static shortcuts with build-type suffixes:** when `debug` sets `applicationIdSuffix = ".debug"`, provide `src/debug/res/xml/shortcuts.xml` with the matching `targetPackage` so debug launchers resolve shortcut intents.
- **App identity:** keep Kotlin package `namespace` separate from Play `applicationId` via one Gradle property (for example `app.applicationId`), so `applicationId` can differ from the namespace without moving source packages.

## 4. Secrets and local storage

- **Never use deprecated `androidx.security:security-crypto` (`EncryptedSharedPreferences`, `MasterKeys`).** Google deprecated it through `1.1.0` due to OEM keyset corruption and main-thread I/O. Use **direct Android Keystore AES-GCM** (via a single shared helper like `KeystoreCipher`, never copy-pasted across stores) or **DataStore + Google Tink** for token persistence.
- **Use DataStore for key-value preferences; keep `SharedPreferences` behind an edge storage interface.** Encrypt sensitive Room databases with `net.zetetic:sqlcipher-android`. Android File-Based Encryption only protects while locked or powered off; once unlocked, rooted devices and ADB pulls read plaintext SQLite. Never use the abandoned `net.zetetic:android-database-sqlcipher` artifact; `sqlcipher-android` `4.6.1+` ships 16KB page-aligned native libraries required by Google Play.
- **Key handling:** generate a random 32-byte key with `SecureRandom`, wrap it with Android Keystore AES-GCM, pass `key.copyOf()` to `SupportOpenHelperFactory`, and zero the temporary array immediately. Keep `net.zetetic.**` in R8 rules and call `System.loadLibrary("sqlcipher")` before building Room.
- **Always set `exportSchema = true` on Room** with `ksp { arg("room.schemaLocation", "$projectDir/schemas") }` and commit the exported JSON schemas so future migrations stay testable.
- **Backups and recents:** set `android:allowBackup="false"` and `android:usesCleartextTraffic="false"` in `AndroidManifest.xml`. Suppress recents thumbnails when signed in via `setRecentsScreenshotEnabled(false)` on API 33+ and `FLAG_SECURE` below API 33 or while locked. Clear both session credentials and the local DB cache on sign-out.

## 5. Authentication and networking

- **Use OIDC + PKCE in Custom Tabs (RFC 8252)** for external sign-in, never embedded WebViews, and **Android Credential Manager** for native passkeys. Bind the Play `applicationId` and signing SHA-256 fingerprint to the web origin via `/.well-known/assetlinks.json`.
- **Prefer short-lived Bearer access tokens (in memory) + rotating refresh tokens (Keystore/Tink)** over `HttpOnly` cookie jars. Native apps lack a browser same-origin sandbox, and cookie jars complicate rotation, redirects, and process-death persistence.
- **Keep transport behind an `AuthStore` interface** and handle HTTP 401 refresh with a thread-safe authenticator/interceptor (Ktor Auth/refresh plugin with an OkHttp engine for KMP-candidate apps, or OkHttp `Authenticator` at the Android/JVM edge), deduplicating concurrent refreshes and clearing session + cache on terminal refresh failure.
- **Never commit client secrets** into the APK/AAB or `BuildConfig`. Public native clients use PKCE without static secrets.

## 6. Background work, notifications and widgets

- **Local WorkManager over FCM** when reminders can be scheduled from synced local data; keep push opt-in until real-time server events justify it.
- **Declare `POST_NOTIFICATIONS` inside the library module that calls `NotificationManagerCompat.notify()`** as well as `:app`, and guard every `notify()` call with `ContextCompat.checkSelfPermission` on API 33+. Otherwise Android Lint `[MissingPermission]` fails the library build even when `:app` declares the permission.
- **Mask sensitive amounts by default in Glance widgets** (tap toggles reveal). Share Ink & Paper color constants via a small `WidgetPalette` object in `:core:designsystem` so Glance never duplicates raw hex literals.
- **One notification channel per urgency** (for example default for upcoming, high for overdue) with `PendingIntent.FLAG_IMMUTABLE` and verified deep links.

## 7. Crash reporting and observability

- **Start v1 with Google Play Vitals only** (OS-level, anonymous, aggregated, zero third-party SDK bloat; tracks `<0.47%` ANR and `<1.09%` crash thresholds).
- **For private real-time traces post-v1, prefer self-hosted MIT GlitchTip** (wire-compatible with the Sentry Android SDK, ~512 MB-1 GB RAM vs full Sentry's 16+ GB stack). Scrub PII, emails, tokens, and monetary amounts inside `beforeSend` and upload R8 mapping files per release.
- **Use Firebase Crashlytics only** when sending telemetry to Google Cloud is acceptable for the app's privacy policy.

## 8. Accessibility, theming and screenshot matrix

Design rules for a mobile screen (navigation model, reach, gestures, surfaces, phone forms, keyboard, offline states) are [ui-ux-architect MOBILE.md](../../frontend/ui-ux-architect/MOBILE.md); this section is the Compose mechanics that implement them.

- **Brand palette over dynamic color:** when the app enforces an intentional brand palette, map light and dark brand tokens once in `:core:designsystem` and ban raw `Color(0x...)` in `:feature:*`.
- **TalkBack parity:** attach `Role.Tab` + `selected` on tabs and nav items, `Role.Button` / `Role.RadioButton` / `Role.Checkbox` + `toggleableState` on custom rows, `heading()` on top-bar/sheet/section titles, summary `contentDescription` on Canvas charts and heatmaps, explicit `contentDescription` on icon buttons and FABs, and `clearAndSetSemantics {}` on decorative glyphs and chevrons.
- **Component catalog (Android equivalent of Storybook):** shared Compose libraries keep a non-published `:catalog` app module, and multi-route apps keep a debug-only `:catalog` module or `src/debug/` screen rendering library primitives and `:feature:*` screens on demo fixtures with live theme, shape, and font-scale switches. Pair with `@Preview` multipreviews (`@PreviewLightDark`, `@PreviewFontScale`, `@PreviewScreenSizes`). Prefer plain Compose `:catalog` + `@Preview` + Roborazzi over KSP-based browsers that lag behind new AGP/Kotlin toolchains; once a Compose screen exists, update its previews/catalog/Roborazzi PNGs instead of drawing new HTML mockups (`mockup-architect`), and delete losing proposal screens after deciding.
- **Roborazzi matrix (mandatory before UI sign-off):** capture `320x568` (small phone), `390x844` light and dark, `720x900` (medium), `1160x960` (expanded), and `390x844` at **200% font scale** (`LocalDensity` override). On Gradle 9+, set `separateOutputDirs.set(true)` in the `roborazzi {}` block.
- **Visually inspect every PNG:** verify no double horizontal insets inside padded cards (`horizontalPaddingDp = 0` when nested), `maxLines = 1, softWrap = false` on status pills, `heightIn(min = ...)` on chart callouts, `weight(1f)` + ellipsis between ranked-bar labels and values, and single-column KPI stacking when `fontScale >= 1.5f`.

## 9. Release, size and CI

- **Enable `isMinifyEnabled = true` and `isShrinkResources = true` on release** and ship **Android App Bundles (`.aab`)** so users download only their ABI slice (matters especially with SQLCipher's native `.so` libraries). Track release size budgets against the universal APK and AAB.
- **Keep `R8` serializer and JNI rules current:** retain `**$$serializer`, `Companion`, and `serializer(...)` for generated DTOs and internal `@Serializable` cache models, plus `net.zetetic.**`.
- **Real-device gate before Play internal/closed track:** verify cold start, scroll frame rate, memory headroom, WorkManager under Doze, live TalkBack/contrast/RTL/reduced motion, biometric prompt + recents suppression, deep links, widget toggle, SAF exports, and baseline profiles.
- **Manual or path-filtered CI** runs `check`, OpenAPI drift check, `:app:assembleDebug`, and `:app:assembleRelease` with pinned SHA actions and JDK 21. See [repo-tooling-architect](../../tooling/repo-tooling-architect/SKILL.md) for CI hygiene.

## 10. Out of scope

- **Kotlin language rules, K2, coroutines, serialization, KSP, ktlint/detekt, OpenAPI codegen** -> [kotlin-architect](../../languages/kotlin-architect/SKILL.md).
- **Wails v3 WebView Android shells** -> [wails-architect](../wails-architect/SKILL.md).
- **Cross-platform shapes, mockups, and visual audits** -> [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) and [mockup-architect](../../frontend/mockup-architect/SKILL.md).
- **HTTP API contracts and backend auth endpoints** -> [rest-api-architect](../../protocols/rest-api-architect/SKILL.md).
