---
name: port-http-service
description: Port an HTTP or REST API service from Python, Node, PHP, Ruby or Java to Go net/http route by route. Use when migrating web endpoints, middleware, status codes, headers or JSON envelopes while keeping the original running behind a front door.
---

# Port an HTTP Service to Go

Move one route family at a time behind a Go front door that proxies unported routes to the original server. Prove every route against recorded HTTP traffic and shadow traffic before lifting the original out.

## When to use

- Migrating an Express, FastAPI, Flask, Laravel, Rails or Spring HTTP server to Go.
- Wiring individual routes into `go/app` while the rest of the service still answers from the original runtime.
- Fixing subtle HTTP diffs: status codes, `Content-Type`, trailing slashes, or body size limits.

## Inspect the original

- List every route, HTTP method, path parameter, query parameter, and default middleware (CORS, auth, compression, error formatting).
- Check how unknown routes vs wrong methods behave (404 vs 405 with `Allow` header) and whether `/users/` redirects or matches `/users`.
- Check body size limits, request timeouts, and exact JSON error shapes (status code, headers, trailing newline).
- Inspect outbound side effects: downstream HTTP calls, emails, and database writes triggered by a request.

## Go traps and fixes

1. **Unbounded request bodies and missing timeouts.** `net/http.Server` defaults to infinite read/idle timeouts, and `io.ReadAll(r.Body)` allows unbounded memory use. Cap bodies with `http.MaxBytesReader` and configure explicit server timeouts.
2. **Header ordering and trailing newlines.** `w.Header().Set(...)` after `w.WriteHeader(...)` is silently ignored, and `json.NewEncoder(w).Encode` always appends `\n`. Marshal first when exact bytes or error handling matter.

```go
func writeJSON(w http.ResponseWriter, status int, v any) {
	body, err := json.Marshal(v)
	if err != nil {
		http.Error(w, "internal error", http.StatusInternalServerError)
		return
	}
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	w.WriteHeader(status)
	_, _ = w.Write(body)
}
```

3. **Request body size guard and explicit server timeouts.**

```go
func decodeLimited(w http.ResponseWriter, r *http.Request, dst any, maxBytes int64) error {
	r.Body = http.MaxBytesReader(w, r.Body, maxBytes)
	dec := json.NewDecoder(r.Body)
	return dec.Decode(dst)
}

func newHTTPServer(addr string, h http.Handler) *http.Server {
	return &http.Server{
		Addr:              addr,
		Handler:           h,
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       30 * time.Second,
		WriteTimeout:      30 * time.Second,
		IdleTimeout:       60 * time.Second,
	}
}
```

## Prove it with go-anything

```sh
go-anything app record --http --ready "GET /health" --normalize timestamps,uuids . -- python3 server.py
go-anything app front-door .
go-anything app wire . users-go --route "GET /users/{id}"
go-anything app replay --http . --build ./go/app/app
go-anything app shadow . --build ./go/app/app --requests 50 --keep
```

Check `obligations` to make sure no route or error path was missed:

```sh
go-anything obligations --evidence .
go-anything obligations --check .
```

## Checklist

- [ ] Every route records at least one happy-path and one error-path HTTP case.
- [ ] `Content-Type`, status code, and error body match the original on 4xx and 5xx responses.
- [ ] Request bodies are capped with `http.MaxBytesReader` and server timeouts are set.
- [ ] `go-anything app replay --http` passes with 0 mismatches and lower fallback rate after each `app wire`.
- [ ] Shadow traffic (`app shadow`) shows zero response-shape mismatches before `app lift`.

## Does not cover

- PATCH tri-state semantics (`null` vs omitted vs zero): see [port-partial-updates](../port-partial-updates/SKILL.md).
- Large 64-bit integer IDs in JSON payloads: see [verify-json-ids](../verify-json-ids/SKILL.md).
- Database transactions and SQL NULL handling: see [port-database-layer](../port-database-layer/SKILL.md).
