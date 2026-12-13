---
name: sec-mobile
description: >-
  Mobile security pack (Flutter, React Native/Expo, iOS Swift, Android Kotlin, Capacitor/Cordova). Load when writing or reviewing storage and logs, Keychain/Keystore, biometrics, TLS and pinning, exported components and Intents, deep links, WebView bridges, push, in-app purchases, Firebase rules, OTA updates, release signing, privacy SDKs. OWASP MASVS v2; mandatory for wallet/financial apps.
globs: ["**/pubspec.yaml", "**/AndroidManifest.xml", "**/*.xcodeproj/**", "**/Info.plist", "**/*.swift", "**/*.kt", "**/app.json", "**/metro.config.js"]
user-invocable: false
---

# sec-mobile: Mobile security checklist

## Scope
Client code, manifests and build configuration of native iOS / Android and cross-platform (Flutter, React Native, Expo) apps. Issues in the backend API itself are covered by `sec-web`.

## Read first
- Severity definitions: [severity.md](../sec-core/severity.md). **Private key / funds issues are at least P1**; defense-in-depth items (root detection, obfuscation, integrity attestation) default to P2/P3 and may be raised one level for wallet/payment apps with a stated reason.
- Backend issues are not repeated here: trusting client identity [WEB-01/02](../sec-web/SKILL.md), JWT and token lifecycle WEB-08–11, OAuth WEB-14, hardcoded secrets WEB-42, crypto misuse and disabled TLS verification WEB-46/47, dependencies WEB-55, PII in logs WEB-56.
- Wallet keys and signing: [sec-wallet-dapp](../sec-wallet-dapp/SKILL.md) WAL-01 (entropy), WAL-02/03 (key storage), WAL-05 (in-memory residency), WAL-06 (log reporting), WAL-07 (clipboard), WAL-08 (screenshots/keyboard), WAL-09 (backup export), WAL-14 (embedded wallet message boundary), WAL-15–27 (signing display). This pack covers **platform mechanisms** only; WAL items are authoritative for wallet semantics.
- Framework specifics (mandatory when writing for that stack):
  [Flutter](refs/flutter.md) · [React Native / Expo](refs/react-native-expo.md) · [iOS / Swift](refs/ios-swift.md) · [Android / Kotlin](refs/android-kotlin.md)

## Hard defaults when writing code (AI-generated code must follow these)
1. **No secrets in the app package**: anything baked into IPA/APK/AAB, Dart AOT, the JS bundle, `Info.plist`, `BuildConfig` or a bundled `.env` is public; third-party secret keys live only on the backend.
2. Tokens, passwords and private keys go only into Keychain / Android Keystore-wrapped storage; never into `SharedPreferences`, `UserDefaults`, `AsyncStorage`, unencrypted MMKV/Hive, or logs.
3. Do not disable TLS verification or add ATS/cleartext exceptions to "fix an error"; for intranet/self-signed certificates use `debug-overrides` or Debug-only configuration.
4. Biometrics must unlock a Keystore/Keychain key (`CryptoObject` / `SecAccessControl`), not just check a `true/false` result.
5. Authorization, limits, OTP verification, and membership/admin decisions all happen server-side; the client only handles UX.
6. Android components default to `exported="false"`; `PendingIntent` defaults to `FLAG_IMMUTABLE`; treat deep link parameters as untrusted input.
7. WebView defaults to JS off and file access off; when a JS bridge is needed, expose minimal methods only to allowlisted origins and never expose signing/key-retrieval capabilities.
8. Release builds: not debuggable, WebView debugging off, R8/`--obfuscate` on, logs stripped, OTA updates must be signature-verified.
9. Attach session credentials only to requests whose parsed scheme + host + port equal the logged-in server (never by string prefix, never on shared image/HTTP clients); never interpolate credentials, auth-flow state or message text into log calls.
10. Purchases, entitlements and limits are verified on the server (StoreKit 2 JWS / Play purchase token checked by the backend); BaaS rules (Firebase/Supabase/Cognito) enforce per-user access.

---

## Attacker start and severity caps

Before rating any mobile finding, name the attacker's **starting point** and write it as the first words of `severityRationale` (e.g. `Attacker start: other app on the device.`). The start sets the ceiling; the item default and severity.md then apply below it. Baseline runs over-rated more findings than they under-rated (every severity miss was too high), so apply the ceiling before the item's upper variant.

| Attacker start | Typical entry | Ceiling |
|---|---|---|
| Remote, no user action | push/data message, message or note rendered on receipt, auto-fetched attachment or preview, LAN/P2P peer | P0 |
| Remote, one ordinary user action | tapping a link or notification, opening a received note/file, scanning a QR code, visiting a page in an in-app WebView | P0 when it ends in session/credential theft, funds or account takeover; otherwise P1 |
| Other app on the same device, no special permission | exported components, deep links/custom schemes, share targets, ContentProviders, forged notification extras, clipboard | P1 (P0 when, with no user action, it moves funds, changes credentials, exports user data or steals keys/session, as in MOB-29/66) |
| Physical access to the unlocked device, or a user-shared log/backup | lock-screen and app-lock bypass, logs, unencrypted backups, data left after logout | P2 (P1 for wallet keys or a funds action) |
| Locked device used through what the OS exposes while locked | App Intents/Siri/Shortcuts, widgets, notification actions, Control Center controls that run without auth (MOB-70, MOB-73) | P1 for a payment, transfer, export or account change; P2 otherwise |
| Data extraction from a locked device, root/jailbreak, debugger or instrumentation | Keychain/Keystore extraction, Frida hooking, repackaging | P3 (wallet key rules in WAL-02/03 still apply) |
| Same app sandbox, or the user against themselves | — | not reported |

**Enablers are rated alone; chains carry the chain severity.** A setting that only widens what another flaw can do — WebView file or universal access, missing CSP, a substring navigation guard, a constant bridge session token, a custom-scheme OAuth redirect that PKCE and `state` still protect, user-CA trust, missing pinning, missing FLAG_SECURE — gets its item's default level (usually P2/P3) when filed on its own. When a concrete chain exists, file **one chain finding** at the chain's level that names every link, and keep each enabler that needs its own fix as a separate finding at its standalone level; do not raise each enabler to the chain's level. Same root cause on several sinks with one fix (e.g. the same unescaped template used in four places) is one finding with several locations.

**Crashes.** A crash or hang that another app, a link, a message or a received file can trigger is P2 (severity.md "Only VA is H": one user or a recoverable outage), including a crash that recurs until the user clears data. P1 only for a long-term outage of the whole service or every user. Only a crash the user can trigger alone is P3. An item variant that says "crash only" means this rule, not an automatic P3.

**Hardening cap.** Items with no concrete exploit path (obfuscation, root detection, overlay protection, backup flags, permission requests, pinning on ordinary apps) follow the cap under "Noise reduction" below.

---

## Checklist

The 84 items live in `refs/items-*.md`, so a task reads only the part it needs. This index gives each item's ID, title and default level. Items are numbered in the order they were added, so related items can sit in different number ranges; use the file names below.

- Writing or changing code, or `sec-check`: read the files covering what the change touches.
- Full audit: sec-audit assigns item IDs to each perspective (see "Audit perspectives"); read only those items.
- Looking up one item: open the file named here and read from its `### MOB-NN` heading to the next `###` heading.

**[refs/items-storage.md](refs/items-storage.md)** — Storage and data leakage (MASVS-STORAGE)
- MOB-01 Sensitive data in plaintext key-value storage · default P1 (P0 for private keys/mnemonics, see WAL-02)
- MOB-02 Improper iOS Keychain accessibility class and access control · default P2 (P1 for wallet keys)
- MOB-03 Android Keystore misuse / reliance on deprecated EncryptedSharedPreferences · default P2 (P1 for wallet keys)
- MOB-04 Data left behind after reinstall and logout · default P2
- MOB-05 Local databases and files unencrypted or with wrong protection class · default P2 (P1 when containing ID documents/transaction details/tokens)
- MOB-06 Backup and device migration carry out sensitive data · default P2 (P1 for wallet files/keys)
- MOB-07 Logs and crash reporting leak data in release builds · default P2 (P1 for tokens/passwords/mnemonics in logs; mnemonics see WAL-06)
- MOB-08 Screenshots, screen recording and background snapshots · default P2 (P2 for wallet/payment screens, WAL-08)
- MOB-09 Clipboard leakage · default P2 (WAL-07)
- MOB-10 Keyboard cache, third-party keyboards and autofill · default P3 (P2 for mnemonic/private key input)
- MOB-11 Notifications, widgets and lock screen expose sensitive content · default P3 (P2 for OTPs/balances/transaction verification codes)
- MOB-12 HTTP cache, WebView storage and temp files left behind · default P3
- MOB-58 Sensitive values reach logs through generic interpolation and API side effects · default P2 (also for passwords or message content in the on-device log, which needs device access or a user-shared log; P1 when the sink ships credentials or private content off-device automatically, e.g. crash/analytics backends or remote log upload; P3 when only reachable in debug builds)
- MOB-59 Data scope across users, profiles and Direct Boot · default P3 (P2 when tokens or keys are kept in device-protected storage or exposed across profiles)

**[refs/items-crypto-auth.md](refs/items-crypto-auth.md)** — Cryptography and authentication (MASVS-CRYPTO, MASVS-AUTH)
- MOB-13 Secrets bundled into the app · default P0 (production third-party secrets / cloud credentials / signing keys)
- MOB-14 Weak algorithms and crypto misuse · default P1
- MOB-15 Non-cryptographic random numbers · default P1 (P0 when generating private keys/mnemonics, see WAL-01)
- MOB-16 Encryption keys derived from device identifiers or fixed values · default P1
- MOB-17 Biometrics only checks a boolean result · default P1 (wallet unlock/payment confirmation) · P2 (general app unlock)
- MOB-18 Biometric key policy too broad · default P2
- MOB-19 Authentication or authorization only on the client · default P0
- MOB-20 Session token lifecycle · default P2 (P1 for a never-expiring refresh token stored in plaintext; credentials sent to other hosts are MOB-74)
- MOB-21 Improper mobile OAuth/OIDC implementation · default P1 (P0 if account takeover is possible)
- MOB-22 App lock: no attempt limit and no auto-lock · default P2 (P1 for wallets, see WAL-03)
- MOB-60 Unauthenticated or fail-open encryption construction · default P2 (P1 when an attacker supplies or modifies the ciphertext: received messages, synced/backup files, downloaded bundles, shared storage, and the result is forged/injected plaintext or disclosure; crash-only outcomes stay P2)
- MOB-61 Native and social login tokens accepted without audience, issuer or nonce verification · default P1 (P0 when the backend trusts a client-supplied user ID/email, or auto-links to an existing account by an unverified email)
- MOB-62 Account recovery, new-device login and re-enrollment weaker than login · default P1 (P0 when SMS/email OTP alone yields a session that can move funds, sign, or export keys; P2 when the bypass needs the unlocked device)
- MOB-63 Logout and account deletion leave server-side access alive · default P2 (P1 when a logged-out or deleted account's tokens still read data, or pushes with content keep reaching the device or its next user)

**[refs/items-network.md](refs/items-network.md)** — Network and backend trust (MASVS-NETWORK)
- MOB-23 iOS ATS exceptions · default P2 (P1 when the production API uses cleartext)
- MOB-24 Android cleartext traffic and insecure network_security_config · default P2 (P1 when the production API uses cleartext)
- MOB-25 Custom certificate validation accepts everything · default P1 (P0 when wallet/payment traffic carries signing requests or tokens)
- MOB-26 Certificate pinning missing or fragile · default P2 (wallet/payment/financial apps) · P3 (general apps)
- MOB-27 Debug proxies and development network config left in release builds · default P1
- MOB-28 Assuming "only my app calls the API" · default P1 (P0 when relied on for authorization, see WEB-01/02)
- MOB-64 Push notification payloads, opened-notification extras and push tokens trusted · default P2 (P1 when push data or forged notification extras reach a credential sink or a sensitive action; P0 when a remote sender triggers it with no user action)

**[refs/items-ipc-deeplink.md](refs/items-ipc-deeplink.md)** — IPC, deep links and OS integration (MASVS-PLATFORM)
- MOB-29 Unprotected exported components · default P1 (P0 when able to trigger payments/password changes/data export)
- MOB-30 Intent redirection (forwarding untrusted Intents) · default P1
- MOB-31 Mutable + implicit PendingIntent · default P1
- MOB-32 ContentProvider / FileProvider exposed too broadly · default P1
- MOB-33 Broadcasts carrying sensitive data or unrestricted dynamic receivers · default P2
- MOB-34 Deep link parameters directly drive sensitive operations · default P1 (P0 when able to transfer funds/authorize/leak tokens directly)
- MOB-35 Hijackable custom schemes / unverified App Links and Universal Links · default P2 (P1 when carrying OAuth codes, magic links or payment callbacks)
- MOB-40 iOS App Extension, App Group and Keychain sharing boundaries · default P2
- MOB-41 Overlay tapjacking and task hijacking · default P2 (wallet confirmation/authorization buttons) · P3 (other)
- MOB-42 Received shared/opened files and content not validated · default P2
- MOB-65 Unsafe deserialization of IPC, link or file input (Android) · default P2 (P1 when `ObjectInputStream`, Jackson default typing or a Parcelable read/write mismatch is reachable from another app, a link or a received file) · crash only: P2 when another app, a link or a received file triggers it (severity.md "Only VA is H"), P3 when only the user can trigger it
- MOB-66 Component, class or route chosen by external input · default P1 (P0 when the reachable screen or action changes credentials or moves funds without a further gate) · P2 (only screens that are public anyway)
- MOB-67 URI permission grants leaked to other apps · default P1 (P0 when the granted URI exposes keys, wallet files or session databases) · P2 (provider holds only non-sensitive files)
- MOB-68 Account and credential provider boundaries · default P1 (P0 when a password manager, passkey provider or token authenticator releases credentials to an app or origin that does not own them)
- MOB-69 Accessibility services and secondary displays read or drive sensitive screens · default P3 (P2 for mnemonic/private key/card/OTP display and wallet/payment confirmation screens)
- MOB-70 iOS system integration entry points act without auth or donate sensitive content · default P2 (P1 when a transfer, payment, unlock or data export runs from the lock screen, Siri or a shared Shortcut without authentication) · P3 (PII donated to search/Handoff/suggestions only)
- MOB-71 iOS unsafe decoding and injection sinks · default P2 (P1 when insecure unarchiving or predicate injection is fed by network, message or shared-file data)
- MOB-72 Untrusted links handed to system URL handlers · default P2 (P1 when the link reaches the app's own exported handlers or a sensitive deep-link action, or `intent://` keeps its component/selector) · P3 (only http/https sent to an external browser)
- MOB-73 Deep link landing bypasses the app lock, and verified-link host risks · default P2 (P1 when it reaches signing, transfer or account actions, or when a taken-over host receives OAuth codes or magic links)
- MOB-74 Session credentials attached by loose origin matching · default P1 (P0 when a message, link or remote content makes the app send them to an attacker host with zero or one click, see MOB-20)

**[refs/items-webview-hybrid.md](refs/items-webview-hybrid.md)** — WebView, hybrid apps and JS bridges (MASVS-PLATFORM, MASVS-CODE)
- MOB-36 WebView JS bridge exposes native capabilities to untrusted pages · default P1 (P0 when exposing signing, key retrieval, transfers, file read/write)
- MOB-37 WebView loads untrusted URLs and navigation is uncontrolled · default P1
- MOB-38 WebView file access and cross-origin access · default P1
- MOB-39 WebView/JS debugging enabled in release builds · default P2
- MOB-57 Untrusted content rendered as HTML in hybrid/WebView app UI or app-served pages · default P1 (P0 when script runs in a page whose bridge exposes keys, signing, file access or account actions, MOB-36) · P2 (page served to other browsers with no session or bridge)
- MOB-75 WebView permission, popup and file callbacks grant capabilities to any origin · default P2 (P1 when an attacker-chosen page can reach that WebView, MOB-34/37, and gets camera, microphone, location or a bridged popup; P0 when the popup inherits a bridge that exposes keys, signing or file access, MOB-36)
- MOB-76 Capacitor / Cordova / Ionic configuration exposes the native bridge · default P1 (P0 when release loads the app or any allowed navigation from an origin the developer does not control, or over cleartext, and sensitive plugins are registered) · P2 (missing or weak CSP alone)
- MOB-77 Framework bridge methods trust their JS/Dart caller · default P2 (P1 when the same app has a path for attacker JS/Dart to run: XSS in a WebView-rendered UI MOB-57, a remote page with the bridge MOB-36/76, unsigned OTA MOB-46; P0 when a reachable method returns keys or mnemonics, signs, or reads/writes caller-chosen paths)

**[refs/items-build-privacy.md](refs/items-build-privacy.md)** — Build, release, supply chain, resilience and privacy (MASVS-CODE, MASVS-RESILIENCE, MASVS-PRIVACY)
- MOB-43 Debuggable release builds or leftover development features · default P1
- MOB-44 Third-party SDK over-collection and supply-chain risk · default P2 (P0 when collecting mnemonics/passwords/card numbers)
- MOB-45 Outdated dependencies and platform versions · default P2 (P1/P0 when a reachable known high-severity vulnerability exists, see WEB-55)
- MOB-46 OTA / hot update packages without signature verification · default P1 (P0 for wallet/payment apps)
- MOB-47 Dynamically loading executable code · default P1
- MOB-48 Root / jailbreak environment not detected or handled · default P3 (P2 for wallet/payment)
- MOB-49 Not obfuscated or readable symbols retained · default P3 (P2 for wallet core logic)
- MOB-50 No anti-tampering / repackaging / dynamic instrumentation detection · default P3 (P2 for wallets)
- MOB-51 Integrity attestation missing or decided on the client · default P2 (P1 when the verdict is parsed on the client and used to grant access)
- MOB-52 Excessive permission requests · default P3 (P2 when reading contacts/SMS/precise location without need)
- MOB-53 Tracking SDKs, ATT and privacy declarations inconsistent · default P3 (P2 when PII is uploaded without consent)
- MOB-54 Excessive collection of device identifiers and PII · default P2
- MOB-78 Release artifact and signing defects · default P2 (P1 when the release is signed with the Android debug key, an AOSP test key or another publicly known key, or the iOS distribution build carries `get-task-allow` or an enterprise/ad-hoc profile; P0 when the signing private key or keystore password is in the repo, MOB-13) · P3 (`testOnly`, v1-only signing with minSdk ≥ 24)
- MOB-79 SDKs collect before consent, or read photos/clipboard covertly · default P2 (P1 when an SDK or app code reads the photo library, clipboard, contacts or precise location without a user-initiated feature, or sends account/wallet/financial identifiers to third parties before consent; P0 when it can harvest recovery phrases, passwords or card data, e.g. OCR over the photo gallery) · P3 (store-declaration mismatch with no data leaving the device, MOB-53)
- MOB-80 Review, demo and test bypasses reachable in production · default P1 (P0 when the server accepts a fixed OTP/2FA/KYC code, magic phone number or bypass header for any account, or a hidden menu exposes token export or environment switching to all users) · P2 (hidden menu showing diagnostics only)

**[refs/items-logic-local.md](refs/items-logic-local.md)** — Business logic, local services and nearby/physical inputs
- MOB-55 Local loopback/LAN servers, proxies and sockets without client authentication · default P1 (P0 when the listener relays the user's traffic, tokens or keys and another app can call it or pre-bind its port) · P2 (DoS only)
- MOB-56 Nearby sharing and P2P transfer: unauthenticated discovery and peer TLS · default P1 (P0 when files, keys or credentials move between peers and a same-network attacker can impersonate a peer without user action)
- MOB-81 In-app purchases and entitlements trusted on the client · default P2 (P1 when the backend grants entitlements from an unverified or replayable receipt/token, or applies a purchase to a client-chosen user id) · P3 (features that run entirely on-device)
- MOB-82 Client-authoritative business logic · default P1 (P0 when money, credits or assets move: double withdrawal or redemption, client-computed balance or price) · P2 (rate limits, cool-downs and quotas with no direct financial effect)
- MOB-83 Backend-as-a-service rules and keys shipped with the app allow broad access · default P1 (P0 when any user or unauthenticated client can read other users' personal/financial data, or write fields that grant roles, balances or ownership) · P2 (exposed data is public by design but writable or unbounded)
- MOB-84 Scanned and nearby inputs drive sensitive actions without confirmation · default P1 (P0 when scanning or a tap alone completes a login approval, payment or pairing with no confirmation screen) · P2 (payload only pre-fills a form the user then reviews)

---

## Self-check workflow
1. **Identify the stack**: `pubspec.yaml` → Flutter; `package.json` + `app.json`/`metro.config.js` → RN/Expo; `*.xcodeproj` / `build.gradle(.kts)` → native. Read the matching refs.
2. **Read the manifests**: merged `AndroidManifest.xml`, `network_security_config.xml`, `file_paths.xml`, `Info.plist` (each configuration), `*.entitlements`, `app.json`. Go through MOB-06/23/24/29/35/43 first.
3. **Find all secrets and storage writes**: search for the intersection of `token|secret|password|mnemonic|privateKey|apiKey` and storage APIs (MOB-01–05, 13), and every place those values reach a log, crash reporter or `canOpenURL` (MOB-07, 58); for wallets switch to WAL-01–09.
4. **Find all TLS and HTTP clients**: OkHttp/Retrofit, URLSession/Alamofire, Dart `HttpClient`/Dio/http, RN fetch/axios, WebView, each SDK (MOB-23–27).
5. **Find all external entry points**: exported components, deep links/App Links/Universal Links, notification actions, share extensions, clipboard, WebView bridges (MOB-29–42), local listeners and nearby/P2P endpoints (MOB-55/56), untrusted content rendered in hybrid UI (MOB-57), push and notification extras (MOB-64), iOS App Intents/Spotlight/Handoff (MOB-70), scanned QR/NFC/BLE input (MOB-84), framework bridge methods (MOB-77). For each entry point write "who can call it → what it passes → what it triggers".
6. **Find biometrics and local authentication**: `LAContext`, `BiometricPrompt`, `local_auth`, `expo-local-authentication` (MOB-17–22).
7. **Check build and release**: release config, OTA, obfuscation, debug switches, review/demo bypasses, signing and shipped source maps, SDK list and consent order (MOB-43–51, 78–80); purchases and BaaS rules in the repo (MOB-81, 83).
8. **Run tools**: see README; tool results are only leads. When the repo or the user supplies a built APK/AAB/IPA, also run the optional artifact check in MOB-78 (merged manifest, signing certificate, entitlements and provisioning profile, shipped source maps/symbols/secrets); no dynamic testing.
9. **Conclusion**: P0/P1 findings include `file:line` + exploitation path + attacker start (table in "Attacker start and severity caps") + impact; facts outside the repo such as signing configuration, assetlinks/AASA and backend verification are marked "needs-verification".

### Noise reduction: the following are usually **not** reported, or are downgraded to P3
- Data already in Keychain/Keystore that can only be read with root/jailbreak + physical access (this is the platform trust boundary itself).
- Firebase `apiKey`, restricted Maps keys, Stripe `pk_`, Sentry DSN appearing in the package (check Firebase Rules and key restrictions instead).
- Ordinary apps without certificate pinning, root detection or obfuscation (P3 recommendation); upgrade per item only for wallet/payment apps.
- Debug code only inside `src/debug/`, `#if DEBUG`, `kDebugMode`, `__DEV__` and removed at compile time.
- "Self-attacks" within the same OS user and the same app sandbox.
- Paste allowed into password or OTP fields, or password-manager autofill enabled (these are required for accessible authentication; MOB-10). Copying *out of* secret displays is still a finding.
- An enabler filed alone above its item default (see "Attacker start and severity caps"): e.g. a custom-scheme OAuth redirect when PKCE and `state` are verified, user-CA trust in a non-financial app, a WebView file-access flag with no untrusted content loaded.
- Store-policy items with no security or privacy consequence (pricing wording, metadata, age rating).
- **Cap the number of P3 hardening items**: P3 hardening items without a concrete exploitation path (overlay protection, permission requests, obfuscation, root detection, backup flags, etc., such as MOB-07/41/48–52) get at most 5 standalone findings per perspective; merge the rest into a "hardening list" appendix (one line each: location + one-sentence recommendation); in the client report these items all go into a single hardening summary table rather than separate sections. This is presentation only, not root-cause merging; issues with an exploitation path are still reported individually. Source: bench mobile-1.

---

## Audit perspectives
A full audit runs the four perspectives below plus **lens 5** (five sub-agents). Each returns "checked list + candidates", with the attacker start of every candidate (table in "Attacker start and severity caps"); P3 hardening items follow the cap under "Noise reduction".

### 1. Local storage and keys
- List every class of data the app persists (token, refresh token, PIN, mnemonic/private key, PII, transaction records, cache, logs, screenshots) → location → encryption method → where the key lives → what happens to it on backup/migration/uninstall/logout.
- For Keychain/Keystore items, verify accessibility, `ThisDeviceOnly`, access control, biometric binding and invalidation policy.
- Items: MOB-01–16, MOB-17/18/22, MOB-58–60; WAL-01–09.

### 2. Network and backend trust
- Enumerate all HTTP stacks and domains: TLS validation, ATS/cleartext, pinning coverage, leftover debug proxies.
- Review the backend assuming "the attacker has the app package and can intercept traffic": secrets in the package, client-side authorization, request signing, OTP echo, whether integrity attestation is verified server-side.
- Run [method-bridge-backend.md](refs/method-bridge-backend.md) part B when the repo ships Firebase/Supabase/Cognito/Algolia/AppSync config.
- Items: MOB-13, MOB-19–21, MOB-23–28, MOB-51, MOB-56, MOB-61–64, MOB-74, MOB-81–83; WEB-01/02/05/08–14/48.

### 3. Platform interaction (IPC, deep links, WebView)
- Draw an entry point map: exported components, Intents/PendingIntents, Providers, broadcasts, deep links and verified links, extensions, notification actions, clipboard, shared files, local loopback/LAN listeners, every WebView (which origins it loads, which bridge methods it has, file access settings).
- For each entry point confirm: whether the caller's identity is verified, whether parameters are validated, whether current user confirmation is required, whether it can reach a sensitive sink (signing, transfers, token retrieval, file reads).
- For Flutter, React Native/Expo, Capacitor or Cordova apps, run [method-bridge-backend.md](refs/method-bridge-backend.md) part A (bridge surface).
- Items: MOB-29–42, MOB-55, MOB-57, MOB-65–73, MOB-75–77, MOB-84; WAL-14, WAL-15; WEB-29/30/32.

### 4. Build, release and protections
- Check release builds: debuggable, entitlements, log stripping, WebView debugging, environment switching, obfuscation, symbols, SDK list and permissions, privacy manifest.
- Check the update chain: custody of the store signing key, OTA signing and anti-rollback, dynamic loading.
- Assess whether defense in depth matches asset value (wallet/payment: root/jailbreak signals, integrity attestation, overlay protection).
- Items: MOB-07, MOB-39, MOB-43–54, MOB-78–80.


### 5. Entry map and data flow (lens)
- Run [method-entry-taint.md](refs/method-entry-taint.md): build the entry map (every external entry, who can reach it, what it accepts, what it checks), then trace class A (untrusted input → dangerous sink) and class B (sensitive data → log, storage, third-party host or IPC sink). This lens is item-independent: it catches flows that cross perspectives (a deep link reaching a credential-bearing request, a notification extra reaching "send as user", an auth-state enum reaching a log line).
- Output: the entry map and the taint table in the internal report appendix; each candidate is filed under its MOB item or dismissed with the quoted guard. Overlapping candidates from perspectives 1–4 are joined in Step 3 of sec-audit, not filed twice.

---

## Further reading
- Framework specifics: [Flutter](refs/flutter.md) · [React Native / Expo](refs/react-native-expo.md) · [iOS / Swift](refs/ios-swift.md) · [Android / Kotlin](refs/android-kotlin.md)
- OWASP MASVS v2 (CC-BY-SA-4.0, IDs cited only): https://mas.owasp.org/MASVS/
- OWASP MASTG test cases and MASWE weakness catalog (CC-BY-SA-4.0, linked only): https://mas.owasp.org/MASTG/ · https://mas.owasp.org/MASWE/
- Android App security best practices / Security risks guides: https://developer.android.com/privacy-and-security/security-tips · https://developer.android.com/privacy-and-security/risks
- Android Lint security checks list: https://googlesamples.github.io/android-custom-lint-rules/checks/categories.md.html
- Apple Platform Security Guide: https://support.apple.com/guide/security/welcome/web
- RFC 8252 OAuth 2.0 for Native Apps: https://www.rfc-editor.org/rfc/rfc8252
- Wallet keys and signing: [sec-wallet-dapp](../sec-wallet-dapp/SKILL.md); backend API: [sec-web](../sec-web/SKILL.md)
