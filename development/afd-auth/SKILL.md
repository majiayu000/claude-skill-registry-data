---
name: afd-auth
description: >
  Adds sign-in to AFD apps with @lushly-dev/afd-auth and Python afd.auth: AuthAdapter,
  auth middleware, auth-* commands, Mock/Convex/Better Auth, plus TS SessionSync and React
  hooks. Use when gating commands behind sign-in or writing an adapter.
---

# AFD auth

`packages/auth/README.md` is the TypeScript package reference (`@lushly-dev/afd-auth`, in the fixed `afd-npm` release group: read its version in `packages/auth/package.json`, and the published one with `npm view @lushly-dev/afd-auth version`). Python implements the same core adapter, middleware (`is_verified_credentials` backstop included), built-in `auth-*` commands and `MockAuthAdapter` in `afd.auth` (`python/src/afd/auth/`); browser-only `SessionSync`, React hooks and third-party JS adapters remain TypeScript-only.

| Import | Exports | Needs |
|---|---|---|
| `@lushly-dev/afd-auth` | the types, `createAuthMiddleware`, `AuthAdapterError`, `SessionSync`, `AUTH_COMMAND_NAMES`, `MockAuthAdapter`, `BetterAuthAdapter`, `LOADING`, `UNAUTHENTICATED` | afd-core only: no React, server or Zod |
| `/commands` | `createAuthCommands`, `createAuthSessionGetCommand`, `createAuthMutationCommands` | peers `@lushly-dev/afd-server`, `zod` |
| `/react` | `createAuthHooks`, `useConvexAuthAdapter` | peer `react` |
| `/mock-capabilities` | `withMockCapabilities` | afd-core only; kept out of the root so a first paint that builds a Mock leaves it out |
| `/testing` | `allocateLoopbackPort`, `startTestHostChild`, `stopTestHostChild`, `startManagedTestHost`, `openTestSqliteDatabase`, `listenTestHttpServer`, `runTestHostChild` | Node-only (`openTestSqliteDatabase` loads `node:sqlite` lazily for Node 22.13+ / 24+); shared by `hosted/better-auth` and downstream Better Auth test hosts, excluded from browser builds |

## Session state and the adapter contract

```typescript
type AuthSessionState =
  | { status: 'unauthenticated'; session: null; user: null }
  | { status: 'loading'; session: null; user: null }
  | { status: 'authenticated'; session: Session; user: User };

interface AuthAdapter {
  signIn(options: SignInOptions): Promise<SignInOutcome | void>;
  signOut(): Promise<void>;
  getSession(): AuthSessionState;
  onAuthStateChange(callback: (state: AuthSessionState) => void): { unsubscribe: () => void };
  refresh?(): Promise<void>;            // read the session from the provider now
  sessions?: SessionManagement;         // listSessions(), revokeSession(handle | 'others' | 'all')
  passkeys?: PasskeyManagement;         // listPasskeys(), addPasskey({ name? }), renamePasskey, removePasskey
  organization?: OrganizationAccess;    // membership(orgId), listMembers, invite, …, accept/rejectInvitation
}

type SignInOutcome =
  | { kind: 'signed-in' }               // accepted; the session may arrive later via onAuthStateChange
  | { kind: 'redirect'; url?: string }  // OAuth continues at the provider
  | { kind: 'pending' };                // another step first, such as email verification
```

- Check `status` before reading `user`. There is no `refreshing` state.
- `Session` is `{ id, expiresAt? }`, with no token: tokens stay inside the adapter. Omit `expiresAt` when the provider reports none (Convex); never invent one.
- `SignInOptions` is `{ method: 'credentials', email, password? }`, `{ method: 'oauth', provider, scopes?, redirectTo? }` or `{ method: 'passkey', autoFill? }`. Resolving `signIn()` with nothing counts as `signed-in`. An adapter without passkeys throws `passkeyUnsupported()`.
- The capabilities are optional; check for one before using it. A `SessionRow` names a session by `handle`, the first 16 hex characters of SHA-256 over its token, never the token, with a `device` label from the user agent and no IP address. Every `OrganizationAccess` call names the organization by id, and an empty id is a `TypeError`: never let a call fall back to the provider's active organization.
- Call each subscriber in isolation, so one that throws neither stops the others nor makes `signIn()` reject. The built-in adapters do it with `ListenerSet` (`src/listeners.ts`, not exported) and report the error to their `onListenerError` option.
- Throw `AuthAdapterError` so commands map it: `invalidCredentials()`, `tokenExpired()`, `providerError(name, details?)`, and the exported functions `passkeyCancelled()` (the person dismissed the ceremony) and `passkeyUnsupported()` (no WebAuthn, or no passkeys at the provider; functions, not statics, so an unused one is tree-shaken) are not retryable; `networkError()` and `refreshFailed()` are.

## Middleware

`createAuthMiddleware(adapter, { exclude?, isVerifiedCredentials?, clock? })`:

| Adapter state | Result |
|---|---|
| `unauthenticated` | `UNAUTHORIZED`, not retryable |
| `loading` | `UNAUTHORIZED`, retryable |
| `authenticated`, `expiresAt` at or before now, or invalid | `TOKEN_EXPIRED`, retryable (the provider may refresh first) |
| `authenticated` | sets `context.auth`, fills `context.actor`, runs the command |
| any, with `credentials` afd-server verified | deletes `context.auth`, keeps `context.actor`, runs the command; the session is not read; `auth-*` commands are `UNAUTHORIZED` (a token has no session) |
| any, with `credentials` afd-server verified but expired | deletes `context.auth`, returns `TOKEN_EXPIRED` (retryable); the session is never read, even for `exclude`d or `auth-*` commands |

- `auth-sign-in`, `auth-sign-out` and `auth-session-get` (`AUTH_COMMAND_NAMES`) always pass for session calls; `exclude` only adds names.
- `context.auth` is set or deleted on every call, excluded commands included, so a caller-supplied value never reaches a handler. A module augmentation types it as `AuthenticatedSessionState | undefined`.
- **The credentials backstop.** A host serving MCP with token authorization through this middleware must pass `isVerifiedCredentials` from `@lushly-dev/afd-server/credentials`; without it, every token's call would be gated on the adapter's session and stamped with its user, so `createMcpServer` and `createMcpHandler` with `auth` refuse to be built with this middleware lacking it (directly or inside `composeMiddleware`). A middleware wrapped in a function of the host's own is not seen, so pass the option there too, and take `isVerifiedCredentials` from the copy of afd-server that serves the request, since each copy keeps its own brand. Only the object afd-server branded after verifying a token passes (a module-private `WeakMap` holding its admitted deadline), frozen, and only until its `expiresAt` plus admission clock skew on the middleware's clock or the end of its request. Branded credentials whose deadline has passed fail closed with `TOKEN_EXPIRED` without reading the session; unbranded `credentials` (caller-built, copied, or `createContext`'s) are not recognised and get the session treatment below. A nested call keeps the brand only with the same object. Never pass a predicate of your own.
- **One clock.** `clock` is what `expiresAt` is compared with. A kernel that gives the Mock its own clock (fake, replayed) passes the same one here, or every gated call compares with wall time.
- A `human` or missing actor becomes `{ kind: 'human', id: user.id, label: user.name }`. An `agent`, `service` or `script` actor keeps its identity and gets `onBehalfOf: user.id`, replacing any the caller set. Install `createApprovalMiddleware` after this, so tokens bind to that actor.

## Commands

`createAuthCommands(adapter, { signInTimeoutMs? })` returns three commands on Zod Mini (`defineCommandWithSchema`), so a browser bundles no classic Zod for them. A staged host can take `createAuthSessionGetCommand(adapter)` first and `createAuthMutationCommands(adapter, options)` later.

| Command | `mutation` | `destructive` | `expose` |
|---|---|---|---|
| `auth-sign-in` | true | false | palette, cli; not agent (a person signs in; an agent asks them) or mcp |
| `auth-sign-out` | true | true, with `confirmPrompt` | palette, agent, cli; not mcp |
| `auth-session-get` | false | false | palette, agent, cli, mcp |

`auth-sign-in` never reports a stale state as signed in:

- A `redirect` or `pending` outcome returns the current state, "Not signed in yet" reasoning, and a `SIGN_IN_REDIRECT` (URL in `details.url`) or `SIGN_IN_PENDING` warning.
- Otherwise it waits for the next non-loading `onAuthStateChange`, up to `signInTimeoutMs` (default 10 s), and returns the new session. On timeout it returns the current state with `SIGN_IN_PENDING`; if the adapter settles on no session it fails with `PROVIDER_ERROR`.
- An `AuthAdapterError` becomes a failure with its code, suggestion and retryable flag.
- The journal middleware skips `auth-*` commands by default, since sign-in takes a password.

## Built-in adapters

**`MockAuthAdapter`** (tests): `new MockAuthAdapter({ delay?, onListenerError?, clock? })`, with `_setUser(user, sessionOverrides?)` (`{ expiresAt: new Date(0) }` for expired), `_setLoading()`, `_reset()` and `_getListenerCount()`. `_triggerError(code)` only returns an `AuthAdapterError`; it does not make `signIn` fail. The user id is `mock-user-<email>`, stable across reloads and replays.

- Every time it records reads `clock` (afd-core's `Clock`): a session's `expiresAt` is one hour after sign-in on it, and `refresh()` signs out a session past it. Pass the kernel's clock so an expiry falls on the kernel's time.
- Its `sessions`, `passkeys` and `organization` are `undefined`, and a passkey sign-in is `PASSKEY_UNSUPPORTED`, until `withMockCapabilities(mock, { roles? })` from `/mock-capabilities` attaches them in memory on the same clock (once per Mock: a second call throws a `TypeError`). Loam attaches them on its `late` path, so its first paint never bundles them: keep capability code out of `mock.ts`.
- `roles` is `{ [organizationId]: { [userId]: role } }`; owners and admins manage members and invitations, only an owner makes or changes an owner, and the last owner cannot leave or be demoted (Better Auth's error codes in the message). Ids count up (`mock-passkey-1`), so runs are deterministic.
- Once attached, a passkey sign-in signs in the holder of the passkey added last, and with none is `PASSKEY_CANCELLED`; `_setPasskeyCeremony('cancel' | 'unsupported' | 'complete')` sets how later ceremonies end.

**`useConvexAuthAdapter`** (`/react`) takes one of two option shapes, fixed for the component's life. Both take `useConvexAuth` and `meQuery` (`() => useQuery(api.users.me)`).

- **2.x** (`ConvexAuthV2AdapterOptions`): `signOut` (`useAuthActions().signOut`), `signInWithPassword` (`useSignInWithEmailPassword(api.auth).signIn`) and `oauth` (`{ github: useSignInWithGithub(api.auth).signIn }`). Call the method hooks in the component and pass their functions. A method not passed is `PROVIDER_ERROR`. The methods' error values map as follows: `INVALID_CREDENTIALS`, `USER_NOT_FOUND` and the password rules to `INVALID_CREDENTIALS`, `RATE_LIMITED` to `PROVIDER_ERROR`, and `OTHER_ERROR` by its `cause`. New apps use 2.x; 0.0.x support goes in the next major (#3006).
- **0.0.x** (`ConvexAuthAdapterOptions`): `useAuthActions` and `passwordProviderId` (default `'password'`, the stock `Password()` id).
- 0.0.x credentials call `signIn(passwordProviderId, { email, password, flow: 'signIn' })`; a missing password is `INVALID_CREDENTIALS`. OAuth forwards `redirectTo` and rejects `scopes` with `PROVIDER_ERROR`: set them on the provider in `convex/auth.ts`.
- 0.0.x errors: `InvalidAccountId`, `InvalidSecret` and `Invalid credentials` map to `INVALID_CREDENTIALS`, fetch failures to `NETWORK_ERROR`, the rest to `PROVIDER_ERROR`; production Convex hides error text unless it is a `ConvexError`, so bad credentials there are `PROVIDER_ERROR`.
- `loading` while `meQuery` returns `undefined`, `unauthenticated` on `null`. No `expiresAt`: Convex refreshes its JWT itself. The hook returns the same adapter on every render.
- 2.x email and password sign-up mails a link that must be opened before the first sign-in. A test with no inbox passes a stand-in mutation as `emailSender.sendEmail` (`packages/auth/hosted/convex/convex/mail.ts`); `createUser` gets an empty profile, so scope checks on the address belong in `onSignIn`.
- Convex module filenames allow only letters, digits, underscores and periods; a hyphenated one fails deployment (`packages/auth/hosted/convex/module-paths.mjs` checks this).

**`BetterAuthAdapter`**: `new BetterAuthAdapter({ client, initial?, onListenerError? })` bridges the client's `useSession` nanostore to `onAuthStateChange`; `dispose()` unsubscribes. It forwards OAuth `scopes` and `redirectTo` (as `callbackURL`) to `signIn.social` and reports the redirect as a `redirect` outcome. A credentials 401 is `INVALID_CREDENTIALS`.

- Tested on Better Auth 1.7.26 with `@better-auth/passkey` 1.7.26, pinned exactly (1.7.14's passkey peers do not resolve without `--legacy-peer-deps`).
- `initial` is reported until the store first answers (a session the page read from its server). `refresh()` calls the store's `refetch`.
- It always has `sessions` (Better Auth's `/list-sessions`, which needs a fresh session, and `/revoke-*`), `passkeys` (needs `passkeyClient()`) and `organization` (needs `organizationClient()`). The client is a path proxy that answers every property, so a missing plugin cannot be detected: its calls fail with `PROVIDER_ERROR`. Never detach a method with `.call` or `.bind`: the proxy reads those as route names.
- A passkey ceremony needs WebAuthn (checked first, `PASSKEY_UNSUPPORTED`), and `autoFill: true` needs `PublicKeyCredential.isConditionalMediationAvailable()` too. SimpleWebAuthn's abort and `NotAllowedError`, and the plugin's `AUTH_CANCELLED`, are `PASSKEY_CANCELLED`; so is a network failure while the client verifies the assertion, which the plugin reports as `AUTH_CANCELLED`. Better Auth needs a verified email to list or accept an invitation.
- `refresh()` rejects when the provider did not answer (`NETWORK_ERROR`, or `REFRESH_FAILED` for a 5xx): Better Auth's `refetch` itself resolves and keeps the stale session. Session handles are forgotten on sign-out and on a change of user; `removeMember` refuses an id with `@`, which Better Auth would read as an email.

## React hooks

`createAuthHooks(adapter)` returns `{ useAuth, useSession, useUser }`. `useSession` caches the `useSyncExternalStore` snapshot by value, so an adapter returning a new object from every `getSession()` does not loop; the server snapshot is `LOADING`.

## Session sync across tabs

- `new SessionSync(options?)` never touches the adapter: the app calls `notifySessionChanged(message)` on its own changes and refetches provider state in `onSessionChanged(callback)`. BroadcastChannel first, localStorage `storage` events as fallback; SSR-safe. Call `dispose()` when done.
- Messages: `signed-in` and `profile-updated` (optional `userId`), `signed-out`, `session-refreshed`, and `visibility-refresh` (also raised locally after `visibilityRefreshMs` hidden, default 5 min). Received payloads are validated and stripped; an invalid outgoing one throws `TypeError`. `signed-out` is delivered at once and cancels older pending messages; other types are debounced per type.
- The refresh lock uses the Web Locks API (`navigator.locks.request` with `ifAvailable: true`) in `acquireRefreshLockAsync()` where available, releasing on `releaseRefreshLock()`, `dispose()`, `lockTimeoutMs`, or tab close. Where Web Locks is unavailable or denied, it falls back to `localStorage` (writing, waiting `lockCheckDelayMs` and reading back). `acquireRefreshLock()` is `localStorage`-only and does not mutually exclude a Web Locks holder (do not mix sync and async calls on the same `lockKey`), and only the owner can `releaseRefreshLock()`.

## Layout and verification

In `packages/auth/src/`, `index.ts`, `commands.ts` and `react.ts` are the entries; the commands live in `session-get-command.ts` and `mutation-commands.ts`, the adapters in `adapters/`, and each other module is named for what it exports. `browser/` holds the Chromium suite (`pnpm -F @lushly-dev/afd-auth test:browser`), `hosted/` the Better Auth and Convex fixtures.

- Local, credential-free hosted checks and fixture setup: `docs/operations/hosted-verification.md` and the `packages/auth/hosted/*/README.md` files; run `pnpm test:hosted:local`.
- What the last hosted round proved and left open: `docs/operations/hosted-verification-round.md`. A new round needs fresh, scoped authorization before anything is provisioned.
