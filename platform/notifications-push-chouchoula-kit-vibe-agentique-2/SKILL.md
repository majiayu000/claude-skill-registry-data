---
name: notifications-push
description: Send useful, safe push notifications to a mobile or web app - Firebase Cloud Messaging (HTTP v1 API), Apple Push Notification service, Expo Push, Web Push (VAPID, service worker), when to ask for permission (Android 13 and later, iOS, web), storing and cleaning device tokens, content without sensitive data, preferences, frequency and quiet hours, deep links, send queue and tests. Use when adding, reviewing or debugging push notifications.
---

# Push notifications

## The principle
A push notification is an **interruption**: it must be expected, useful and timely. Too many notifications, a permission prompt at first launch or pointless content, and the user turns everything off or uninstalls (see `comportement-utilisateurs`). On the security side: **only the server sends**, and content visible on the lock screen reveals nothing sensitive.

## The channels (checked on December 19, 2026)
| Target | Service | Remember |
|---|---|---|
| Android (and iOS through Firebase) | **Firebase Cloud Messaging, HTTP v1 API**: `POST https://fcm.googleapis.com/v1/projects/<id>/messages:send` | The legacy APIs (server key, XMPP) were deprecated on June 20, 2023 and shut down from July 2024; v1 uses a **short-lived OAuth access token** obtained with the service account, never a fixed key |
| Native iOS | **APNs** with a `.p8` authentication key (JWT token) | Separate development and production environments |
| Expo app | **Expo Push Service** (`ExponentPushToken[…]` token) | Easy to start; check receipts to clean dead tokens |
| Browser | **Web Push** (VAPID keys + service worker) | On iPhone and iPad, only for a **web app added to the Home Screen** (iOS 16.4 and later), and the request must follow a user gesture |
For several channels at once, a service such as OneSignal or an aggregator saves coding everything; keep an internal interface `envoyerNotification({ utilisateur, type, donnees })` so you can switch.

## Permission: ask at the right time
- **Android 13 and later**: runtime permission `POST_NOTIFICATIONS` required; **iOS** and **web**: a single system prompt, hard to show again after a refusal.
- **Never** ask at first launch. Ask **in context**, when the value is obvious ("Get notified when your order is delivered?"), with your own explanation screen **before** the system prompt, and a "Later" button.
- If the user refuses: the app still works, and settings offer to re-enable with the exact path.

## The rules
1. **Send from the server only.** The Firebase service account file, the APNs `.p8` key, the VAPID private key and the Expo access token stay in the server's secrets; never in the app or in a `NEXT_PUBLIC_` / `EXPO_PUBLIC_` variable (detected by gitleaks and code review).
2. **Device tokens**: registered by the server after sign-in, linked to the account **and** the device, refreshed at each launch (they change), deleted at sign-out and when the service answers "invalid / unregistered token" (FCM `UNREGISTERED`, APNs 410, Expo `DeviceNotRegistered`).
3. **No sensitive data** on the lock screen: no detailed amount, full one-time code, diagnosis or private message. Show "New message from Paul" and display the content after opening and authentication. Never put a sign-in token in the notification data.
4. **Verified deep link**: the notification opens the relevant screen; the app re-checks the session and rights before displaying (a notification can be forged on a compromised device).
5. **Per-type preferences** (orders, messages, promotions), **quiet hours** in the user's time zone, a frequency cap; marketing messages need separate consent.
6. **Send queue** with retries, **idempotency key** (never the same alert twice), grouping (`collapse_key`, `apns-collapse-id`, `tag`) to replace rather than stack.
7. **Android channels** (importance, sound) and iOS categories defined from the start; short copy, action verb, the user's language (`ux-writing-microcopy`).
8. **Log**: send id, type, status, service errors; never the full content or the whole token.

Example code (FCM v1 in Node, Expo, VAPID Web Push, token cleanup): [references/exemples.md](references/exemples.md).

## Verify
- Tests: token registered then deleted at sign-out; "unregistered" response → token erased; "promotions" preference off → nothing sent; quiet hours respected; lock-screen content without sensitive data; deep link refused without a session.
- On a real device: Android 13+ (refuse then re-enable), iPhone (installed app or Home Screen web app), airplane mode then back online.
- `node .kit/kit.mjs scan`: secrets in client code (gitleaks, rules MAIL001/MAIL002 for send keys), documented environment variables (DUR015).

## Limits
Platform APIs change often: check the Firebase, Apple, Expo and MDN documentation before going to production. Agents do not create Firebase projects, APNs keys or provider accounts: the user does it and stores the keys in the server's secrets.
