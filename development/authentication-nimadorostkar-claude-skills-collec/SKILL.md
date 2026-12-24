---
name: authentication
description: Use when adding login to an application or changing how users sign in. Covers choosing sessions or tokens, sign-in with Google and other OpenID Connect providers, passkeys, password reset, MFA, and logout that actually ends the session. Trigger on "add login with google", "should we use jwt or sessions", "implement password reset", "add passkeys", "user is still logged in after logout". Do not use for injection or per-object permission checks — see the secure-coding skill; for API keys and service credentials, see the secrets-management skill.
metadata:
  category: backend
  version: 1.0.0
  tags: [authentication, oauth, oidc, sessions, passkeys]
---

# Authentication

## Purpose

Build sign-in that cannot be bypassed, phished cheaply, or taken over through its side doors. The login form is rarely where accounts are lost. They are lost through the reset flow, through the account that was linked by email, and through the token that stays valid after logout.

## When to Use

- Adding login to an application, including "sign in with Google", GitHub, Microsoft, or Apple.
- Deciding between server sessions and JWTs.
- Building password reset, email change, MFA, or passkeys.
- A user who stays logged in after logout or after a password change.
- Reviewing an authentication flow before launch.

## Capabilities

- Session design: cookies, lifetime, rotation, and revocation.
- OAuth 2.0 and OpenID Connect sign-in: the authorization code flow with PKCE, and what to validate.
- Passkeys (WebAuthn) and MFA, and the recovery path that undermines both.
- Password storage, reset, and change flows.
- The account-takeover paths: email linking, user enumeration, reset-link poisoning, and open redirects.

## Inputs

- The kind of client: a browser app on its own backend, a single-page app on a separate API, a mobile app, or a third party.
- The identity providers to support, if any.
- The framework, and the authentication library or hosted provider it already offers.
- Regulatory requirements: MFA mandates, session timeouts, audit logging.

## Outputs

- A sign-in flow built on a maintained library or provider, configured rather than reimplemented.
- Session cookies with explicit attributes, rotated at login and revoked at logout.
- Reset, email-change, and recovery flows that do not leak which accounts exist.
- A list of the takeover paths checked, and how each is closed.

## Workflow

1. **Use what exists** — The framework's authentication, a maintained library, or a hosted provider. Write configuration and glue, not a token format, an OAuth client, or a password reset scheme from scratch.
2. **Default to server sessions for browsers** — A browser app on its own backend should hold a random session ID in a cookie with `HttpOnly`, `Secure`, and `SameSite=Lax`, with the session stored on the server. Reach for JWTs when a token must be verified by a service that cannot see the session store.
3. **Sign in with OpenID Connect correctly** — Use the authorization code flow with PKCE, never the implicit flow. Send and check `state` and `nonce`. Validate the ID token's signature, `iss`, `aud`, and `exp`. Identify the user by `iss` and `sub`, never by email.
4. **Store passwords with a password hash** — Argon2id, or bcrypt where Argon2 is unavailable. Rehash on login when the parameters change. Check new passwords against a breached-password list instead of imposing composition rules.
5. **Close the side doors** — Password reset, email change, account linking, and recovery codes each need the same care as login. They are where takeovers happen.
6. **Make logout and revocation real** — Delete the session on the server at logout. Revoke every other session when the password is reset or changed, or when MFA is added or removed.
7. **Test the attacks, not the happy path** — Reuse a reset link. Replay a refresh token. Sign in with an unverified email that matches an existing account. Change the `next` parameter to another domain.

## Best Practices

- Rotate the session ID at login and at any privilege change. Keeping the pre-login ID allows session fixation: an attacker who set the victim's session ID before login owns the session after it.
- A JWT cannot be revoked before it expires without a server-side denylist, which is a session store with extra steps. If "log out everywhere" or "ban this user now" is a requirement, use sessions or access tokens of five to fifteen minutes.
- Never put a session token or access token in `localStorage`. Any XSS on the origin reads it and sends it elsewhere. An `HttpOnly` cookie cannot be read by script.
- `SameSite=Lax` blocks cross-site form posts but allows top-level `GET` navigation. A `GET` endpoint that changes state is still cross-site request forgery.
- Give the same response and the same timing for "no such account" and "wrong password", on login, registration, and reset. Hash against a dummy hash when the account does not exist, or the response time reveals which emails are registered.
- Build the reset link from configuration, never from the request's `Host` header. A forged `Host` makes the application email the victim a valid reset token on the attacker's domain.
- Store only a hash of reset tokens, email-verification tokens, and recovery codes. Make each single-use and short-lived. A fast hash such as SHA-256 is correct here: the token is 256 random bits, not a guessable password.
- Rotate refresh tokens on every use and detect reuse. When a refresh token that was already exchanged is presented again, revoke the whole family: one of the two holders stole it.
- After login, redirect only to a relative path or an allowlisted origin. `?next=https://evil.example` on a login page is an open redirect, and it is used in phishing.
- Require recent re-authentication before changing the email, the password, or the MFA settings. A stolen session should not be able to lock the owner out.

## Examples

**Login that does not reveal which accounts exist:**

```python
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()                                 # Argon2id with current default parameters
DUMMY_HASH = ph.hash("never-a-real-password")


def authenticate(users, email: str, password: str):
    user = users.find_by_email(email.strip().lower())
    try:
        # Verify against a dummy hash when there is no account, so a missing
        # account takes as long to reject as a wrong password.
        ph.verify(user.password_hash if user else DUMMY_HASH, password)
    except VerifyMismatchError:
        return None
    if user is None:
        return None
    if ph.check_needs_rehash(user.password_hash):     # parameters were raised since this was stored
        users.set_password_hash(user.id, ph.hash(password))
    return user
```

The caller then rotates the session: it discards the anonymous session, issues a new ID, and sets it as `HttpOnly; Secure; SameSite=Lax`. Every framework has a call for this, such as Django's `login()`, Rails' `reset_session`, or `req.session.regenerate()` in Express.

**Signing in with OpenID Connect: whose account is it?**

```python
# Wrong: the account is chosen by email. Any provider that issues a token
# saying victim@example.com without verifying it signs the attacker in as the victim.
user = users.find_by_email(claims["email"])

# Right: the identity is the pair (issuer, subject). Email is a profile field.
user = users.find_by_identity(issuer=claims["iss"], subject=claims["sub"])
if user is None:
    if not claims.get("email_verified"):
        raise LoginError("Verify your email address with the provider, then try again.")
    if users.find_by_email(claims["email"]):
        # An account already exists for this email. Do not merge silently:
        # the owner signs in the old way and links the provider from settings.
        raise LoginError("Sign in with your password, then connect this account in settings.")
    user = users.create(email=claims["email"], identity=(claims["iss"], claims["sub"]))
```

**Validating the ID token, when the library does not do it for you:**

```python
import hmac

import jwt                                           # PyJWT 2


def verify_id_token(id_token: str, signing_key, *, client_id: str, issuer: str, nonce: str) -> dict:
    claims = jwt.decode(
        id_token,
        signing_key,                                 # from the provider's JWKS, chosen by the token's kid
        algorithms=["RS256"],                        # pinned; never taken from the token header
        audience=client_id,                          # issued to this app, not to another one
        issuer=issuer,
        options={"require": ["exp", "iat", "iss", "aud", "sub", "nonce"]},
    )
    if not hmac.compare_digest(claims["nonce"], nonce):   # binds the token to this login attempt
        raise jwt.InvalidTokenError("nonce does not match")
    return claims
```

## Notes

- An ID token tells your app who signed in. It is not an access token for your API: its audience is your client ID, and an API that accepts it will also accept ID tokens issued to that client for other purposes. APIs take access tokens whose audience is the API.
- bcrypt uses only the first 72 bytes of a password. Depending on the library, longer input is silently truncated or rejected, which matters for passphrases and for schemes that pre-concatenate a pepper.
- OWASP's minimum for Argon2id is 19 MiB of memory, two iterations, and one degree of parallelism. Library defaults are usually higher. Measure the login latency on production hardware before raising them.
- Passkeys resist phishing because the browser binds each credential to the site's domain, so a look-alike domain cannot use it. That protection is only as strong as the recovery path: if "lost your passkey?" sends an email link, the email inbox is the real credential.
- SMS codes are the weakest second factor, because of SIM swapping and number recycling. Prefer passkeys or TOTP, and hash recovery codes like passwords.
- The OAuth 2.0 security best current practice, RFC 9700, deprecates the implicit flow and the resource owner password grant, and requires PKCE for public clients. A tutorial that sends tokens in the URL fragment predates it.
