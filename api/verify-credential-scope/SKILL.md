---
name: verify-credential-scope
description: Prove that a Go port sends each token, cookie and client certificate only where the original did - per request, across redirects, in logs and errors, and on reused connections. Use when porting API clients, proxies, multi-tenant services or anything that holds a secret.
---

# Verify Credential Scope (Who Gets to See the Token?)

A leaked token changes no response body, so no comparison of answers will show it. Go's defaults are sensible for one user and one host. They are not the defaults of `requests`, `axios` or `fetch`, and a client shared by many users needs more care than any of them.

## When to use

- Porting an SDK, a proxy, a webhook sender, or a service that acts for several users or tenants.
- Porting code that follows redirects, or sends a key in a header of its own (`X-Api-Key`).
- Adding logs, traces or error reports to code that handles requests.

## Inspect the original

- Where does each secret come from, and for how long does it hold: process, tenant, user, one request?
- Which hosts receive it? What does the original's client do on a redirect to another host, another port, or from https to http?
- Is there a session or a cookie jar, and who shares it?
- What do the logs hold when a call fails: the URL with its query, the headers, the body?
- Does the login belong to the connection (mutual TLS, NTLM), so that the next user of the pool inherits it?

## Go traps and fixes

1. **A token stored in the shared client.** One `http.Client` for all users is right, one default header for all users is not. Pass the token with the call and set it on that request only; clone a request before you change it.
2. **Trusting the redirect rule for your own headers.** `net/http` drops `Authorization` and `Cookie` when the host changes. It keeps them for a subdomain, for another port and from https to http, and it always keeps a header it does not know, such as `X-Api-Key`. State the rule yourself:

```go
// keepOrigin follows redirects, but sends the secret headers to the first origin only.
func keepOrigin(secretHeaders ...string) func(*http.Request, []*http.Request) error {
	return func(next *http.Request, via []*http.Request) error {
		if len(via) >= 10 {
			return errors.New("stopped after 10 redirects")
		}
		first := via[0].URL
		if first.Scheme == "https" && next.URL.Scheme != "https" {
			return errors.New("refused a redirect from https to " + next.URL.Scheme)
		}
		for _, hop := range append(via[1:len(via):len(via)], next) {
			if hop.URL.Scheme != first.Scheme || hop.URL.Host != first.Host {
				for _, name := range secretHeaders {
					next.Header.Del(name)
				}
			}
		}
		return nil
	}
}
```

   Set it as `CheckRedirect` and name every header that carries a secret, `Authorization` and `Cookie` included.

3. **A secret that prints itself.** A `String` method that hides the value is not called for an unexported field: `%+v` of the struct around it prints the raw string. Keep the value where `fmt`, `slog` and `encoding/json` cannot reach it:

```go
// Secret holds a value that no formatting verb, logger or encoder can print.
type Secret struct{ reveal func() string }

func NewSecret(value string) Secret { return Secret{func() string { return value }} }

func (s Secret) Reveal() string               { return s.reveal() }
func (s Secret) String() string               { return "[secret]" }
func (s Secret) MarshalText() ([]byte, error) { return []byte("[secret]"), nil }
```

4. **Errors that carry the URL.** `*url.Error` prints the whole address, `?api_key=...` included; only a password in the user part is masked. `httputil.DumpRequest` prints every header. Remove the query before you log, wrap or return such an error.
5. **Sharing the pool when the connection is the identity.** With client certificates or NTLM, use one `Transport` per identity. Give each user a `Jar` of their own as well.

## Prove it with go-anything

```sh
go-anything app client-check credentials > plan.json   # same origin, other host, other port, https to http
go-anything app client-check credentials --original original.json --candidate go.json
go-anything app record . --effects http --inputs calls.jsonl -- python3 sync.py
go-anything app replay . --build ./go/app/app
go-anything security init log_redaction
go-anything security run log_redaction.toml --original http://127.0.0.1:3000 --port http://127.0.0.1:8080
```

Use made-up markers (`token-A`, `token-B`) and never a real key: plans, captures and cases are plain files. The HTTP sink records method, URL, content type and body, not the other headers, so check headers with the plan or with a test server of your own.

## Checklist

- [ ] No secret is a field or a default header of something that two users share.
- [ ] Redirects to another host, port or scheme were tried with every header that carries a secret.
- [ ] Two calls for two users through one client each show their own marker, also when they run at the same time.
- [ ] A failing call leaves no marker in logs, errors, traces or panics.
- [ ] Recordings, journals and test plans hold no real credential.

## Does not cover

- Access rules of the server itself: run `go-anything security list` for the checks there are.
- Proxies, compression and keep-alive: see [verify-http-transport](../verify-http-transport/SKILL.md).
- Retrying a call that carries a token: see [port-retries](../port-retries/SKILL.md).
