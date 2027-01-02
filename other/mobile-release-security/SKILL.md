---
name: mobile-release-security
description: Use when preparing, reviewing, securing, testing, or shipping mobile app releases — App Store/Play Store/TestFlight/internal distribution, EAS Build/Submit/Update, fastlane, signing, secrets, OWASP MASVS/MASTG, mobile privacy, release verification, OTA rollout/rollback, CI/CD, and store-review risk. Do not use for app-listing ASO/keyword optimization — use `aso`; do not use for general non-mobile security audits — use `security-auditor` or `security-lord`; do not use for Expo implementation details outside release control — use `react-native-expo-expert`.
personas:
  - MOBILE
  - SEC
  - DEVOPS
  - QA
triggers:
  - mobile release
  - app store
  - play store
  - testflight
  - fastlane
  - eas build
  - eas submit
  - eas update
  - mobile security
  - owasp mobile
  - masvs
  - mastg
  - app signing
  - mobile release checklist
  - ota rollout
tech_stack:
  - ios
  - android
  - expo
  - eas
  - fastlane
  - owasp-masvs
---

# Mobile Release & Security

## Objective

Ship mobile releases without leaking credentials, bricking installations, violating store policy, or confusing OTA updates with native releases. Treat signing, secrets, privacy, release verification, and rollback as production engineering work.

## Required workflow

1. **Classify the release.** Development, preview/internal, beta/TestFlight, production, hotfix, OTA-only, or store-required native release. The verification and approval requirements differ.
2. **Classify the change.** JavaScript/Dart-only, asset-only, configuration, native dependency, native code, permission, signing, or store metadata. Native/runtime changes require a new binary; OTA cannot add native capability.
3. **Inventory credentials and secrets before touching CI/CD.** Never automate personal Apple/Google passwords. Use store-issued API keys, service accounts, EAS secrets, fastlane credential managers, or platform secret storage. Do not print secrets in logs or commit them.
4. **Run the security gate.** Apply OWASP MASVS/MASTG mobile controls relevant to storage, network, authentication, platform interaction, code integrity, privacy, and resilience. See `references/owasp-mobile.md`.
5. **Verify on real release artifacts.** Debug builds are insufficient. Test minified/obfuscated/release builds on the slowest supported physical devices and account for offline, upgrade, migration, fresh-install, and low-storage paths.
6. **Stage rollout and define rollback before release.** Store rollout percentage, OTA channel promotion, telemetry owner, crash-free target, rollback trigger, and hotfix owner are explicit.
7. **Never bypass anti-bricking or compatibility safeguards** merely to make an update appear or a pipeline pass.

## Non-negotiable rules

- No secrets in source control, app config, public env variables, test fixtures, crash reports, analytics, or logs.
- `.easignore`, `.gitignore`, `.npmignore`, and build-context behavior must be audited before cloud builds; ignore files are part of secret hygiene.
- `EXPO_PUBLIC_*`, `--dart-define` client values, and bundled mobile config are public by definition. Never place private service-role keys in a mobile binary.
- Store Console/App Store Connect credentials are high-impact secrets. Prefer narrowly scoped API keys/service accounts and rotate on suspicion.
- OTA production publication requires explicit user/product approval with exact project, channel/environment, platform, runtime version, and message.
- A new native dependency, permission, SDK upgrade, or native configuration change is not OTA-compatible merely because the app still launches in development.
- Never weaken certificate validation, trust all certificates, disable ATS/Network Security Config, or bypass root/tamper checks to make a release work.
- Never expose admin/service-role data to client apps; backend authorization/RLS is part of mobile security.
- Store review risk is part of release planning: thin/cloned/template-looking apps, misleading metadata, hidden functionality, and unrequested account deletion/payment behavior can trigger rejection.

## Reference router

| Need | Read |
|---|---|
| OWASP MASVS categories and high-value MASTG practices | `references/owasp-mobile.md` |
| EAS Build/Submit/Update, channels, runtime versions, private capture | `references/eas-release.md` |
| App Store/Play signing, review, rollout, fastlane lanes | `references/store-release.md` |
| Maestro/Patrol/native testing and release verification matrix | `references/testing-e2e.md` |
| Secrets, signing identities, key rotation, CI permissions | `references/signing-secrets.md` |

## Release checklist

- [ ] Release type and change/native compatibility are explicit.
- [ ] Version/build numbers and runtime-version policy are correct.
- [ ] Signing credentials are valid, minimally scoped, and not exposed.
- [ ] Migrations, fresh install, upgrade install, offline start, and account switching were tested.
- [ ] Release artifact was tested on physical iOS and Android hardware where the change affects both.
- [ ] Crash reporting, symbol upload, analytics identity reset, and rollback/kill-switch behavior are wired.
- [ ] Store metadata, privacy labels/data-safety forms, permissions, and account-deletion requirements match actual behavior.
- [ ] Rollout percentage, monitoring window, rollback trigger, and owner are documented.

## Cross-references

- Expo/EAS implementation depth: `react-native-expo-expert`
- Secure storage/data handling: `mobile-data-offline`
- iOS platform security: `swiftui-expert`
- Android platform security: `compose-expert`
