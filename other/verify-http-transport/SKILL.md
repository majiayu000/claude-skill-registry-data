---
name: verify-http-transport
description: Check what a Go HTTP client or server really puts on the wire compared with Node, Python, Java or PHP stacks - header case, automatic gzip, HTTP/2, keep-alive, proxies from the environment, truncated bodies. Use when a port behaves differently behind a proxy, on another platform or against one odd server.
---

# Verify the HTTP Transport (Same Request, Other Stack)

Two clients can make the same call and send different bytes. Most servers do not care. The one that does reads header names with their case, signs the compressed body, or closes idle connections after five seconds, and it only answers in production.

## When to use

- Porting an HTTP client or an SDK, or moving a service from another runtime's server to `net/http`.
- The port works on your machine and fails behind the company proxy, in a container or on Windows.
- Rare `EOF` or `connection reset` errors, bodies of the wrong length, or signatures that do not verify.

## Inspect the original

- Capture one real request and one answer as bytes, from both sides of any proxy.
- Which proxy settings does the original read? `requests` and Go read `HTTP_PROXY` and `NO_PROXY`; Node's own `http` module does not by default.
- Does it ask for compression, and does the caller get the packed or the unpacked body?
- Which protocol was used: HTTP/1.1, or HTTP/2 through TLS? HTTP/2 has no upper case in header names and no `Connection` header.
- How many connections does it keep per host, and for how long? What are the idle timeouts of the server and the balancer?

## Go traps and fixes

1. **Header names change their case.** `Header.Set("X-ID", v)` sends `X-Id`. That is legal, and some servers still compare the text. Write to the map directly when the case matters. `Get` does not find a key written that way.
2. **gzip that nobody asked for.** The transport adds `Accept-Encoding: gzip`, unpacks the answer and removes `Content-Encoding` and `Content-Length`. For a proxy, a checksum or a signature over the body, switch it off.
3. **Two idle connections per host.** The default pool closes the rest after every burst. Set the pool from the original's, and keep `IdleConnTimeout` below that of the server: otherwise a request goes out on a connection that is just being closed.

```go
// newTransport starts from Go's defaults, which read HTTP_PROXY, HTTPS_PROXY and NO_PROXY.
func newTransport(perHost int, serverIdle time.Duration) *http.Transport {
	t := http.DefaultTransport.(*http.Transport).Clone()
	t.DisableCompression = true // hand on the body and its headers as the server sent them
	t.MaxIdleConnsPerHost = perHost
	t.IdleConnTimeout = serverIdle * 3 / 4
	t.ResponseHeaderTimeout = 30 * time.Second
	return t
}

// setExactHeader sends name as written over HTTP/1.1. Header.Set would send X-ID as X-Id.
func setExactHeader(h http.Header, name, value string) {
	h.Del(name)
	h[name] = []string{value}
}
```

4. **An answer that is cut off.** `Do` succeeds as soon as the headers are there. A body shorter than its `Content-Length` shows up as `io.ErrUnexpectedEOF` while you read it, so an unchecked read passes half a document on. Read to the end and close, or the connection is not used again.

```go
// readBody returns the whole body, or an error when it is cut off or longer than limit.
func readBody(resp *http.Response, limit int64) ([]byte, error) {
	defer resp.Body.Close()
	body, err := io.ReadAll(io.LimitReader(resp.Body, limit+1))
	if err != nil {
		return nil, fmt.Errorf("body cut off after %d bytes: %w", len(body), err)
	}
	if int64(len(body)) > limit {
		return nil, fmt.Errorf("body larger than %d bytes", limit)
	}
	return body, nil
}
```

5. **A server that helps.** Without a `Content-Type`, `net/http` guesses one from the first bytes. `ServeMux` answers `//a` and `/a/../b` with a redirect. `r.Header` has no `Host`: it is `r.Host`. Node joins repeated headers with a comma, Go keeps them as a list.
6. **Custom TLS or dialing switches HTTP/2 off.** A `Transport` you build with `TLSClientConfig` or `DialContext` speaks HTTP/1.1 unless `ForceAttemptHTTP2` is set. A clone of the default has it set.

## Prove it with go-anything

```sh
go-anything app client-check transport --local     # Go's client on this machine: chunked, cut off, header case
go-anything app client-check transport > plan.json
go-anything app client-check transport --original original.json --candidate go.json
go-anything app capture --upstream 127.0.0.1:3000 --listen 8080 --out trace-01 --requests 50
go-anything app inspect trace-01 --min-ms 100
go-anything app record . --http --inputs requests.jsonl -- node server.js
go-anything app replay . --build ./go/app/app
```

The plan has rows for Linux, macOS and Windows: run the client on each and join the arrays. A CI matrix is the easy way.

## Checklist

- [ ] One request of the port was compared with one of the original byte by byte, not through a client library.
- [ ] Compressed answers reach the caller in the form the original gave them, with matching headers.
- [ ] A cut-off body is an error, and every body is read to its end and closed.
- [ ] `HTTP_PROXY`, `NO_PROXY` and the system's certificates are honoured where the original does so.
- [ ] Idle timeouts go down from the server to the client, and a burst reuses its connections.
- [ ] The same checks ran on every platform you ship.

## Does not cover

- Routes, status codes and bodies: see [port-http-service](../port-http-service/SKILL.md).
- Tokens across redirects: see [verify-credential-scope](../verify-credential-scope/SKILL.md).
- When to send a request again: see [port-retries](../port-retries/SKILL.md).
