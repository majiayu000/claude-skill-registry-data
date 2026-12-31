---
name: verify-cache-locale
description: Verify HTTP and data caches together with language and region rules in a Go port - ETag, Vary, time zones, sorting and upper or lower case by locale. Use when porting a localized site or API, a cached renderer, search and sort code, or when one user sees another one's language, date or cached page.
---

# Verify Caches and Locales (ETag, Vary, Time Zones, Sorting, Case)

A localized answer depends on more than its URL: the language, the zone, the encoding. A cache that does not know this gives a Turkish page to a German reader. The rules themselves differ too, because JavaScript asks ICU and Java brings its own tables, while Go's standard library knows almost no locale.

## When to use

- Porting a site or API that answers in several languages or zones behind a cache or CDN.
- A list is sorted differently after the port, or a search misses names with `I`, `ı`, `ß` or accents.
- Clients download everything again, or keep an old answer.

## Inspect the original

- List what each cached answer depends on: language, zone, currency, login, encoding, feature flags. Compare that with the cache key and the `Vary` header.
- Find how the ETag is made (from the body, a version, a date), whether it is weak (`W/`), and whether the compressed answer has its own.
- Find which locale each call uses: the user's, the server's, or the runtime's default (`toLocaleString()` without arguments)?
- Record the original's order for one list that has upper and lower case, accents, digits and an empty name.
- Find the zone of "today", "this week" and midnight. Is it the user's, the server's or UTC?

## Go traps and fixes

1. **`header == etag`.** `If-None-Match` may hold several tags, `*`, or a weak tag, and it compares weakly: `W/"a"` matches `"a"`. A comma may stand inside a tag. `http.ServeContent` does all of this when `ETag` is set before the call; for your own answers:

```go
func etagMatches(ifNoneMatch, etag string) bool {
	if strings.TrimSpace(ifNoneMatch) == "*" {
		return true
	}
	want := strings.TrimPrefix(etag, "W/")
	for rest := ifNoneMatch; ; {
		_, tag, ok := strings.Cut(rest, `"`)
		if !ok {
			return false
		}
		if tag, rest, ok = strings.Cut(tag, `"`); ok && `"`+tag+`"` == want {
			return true
		}
	}
}
```

2. **A key without what `Vary` names.** Add the value of each named header in a fixed order. `Vary: *` means: do not store. Reduce `Accept-Language` to the language you will answer in first, or every browser gets its own entry.

```go
func variantKey(url, vary string, request http.Header) (key string, store bool) {
	names := strings.Split(strings.ToLower(vary), ",")
	for i := range names {
		names[i] = strings.TrimSpace(names[i])
	}
	sort.Strings(names)
	key = strconv.Quote(url)
	for _, name := range names {
		if name == "*" {
			return "", false
		}
		if name != "" {
			key += " " + name + "=" + strconv.Quote(strings.Join(request.Values(name), ","))
		}
	}
	return key, true
}
```

3. **`strings.ToUpper` knows no language.** In Turkish and Azeri `i` becomes `İ` and `I` becomes `ı`. Go also leaves `ß` as it is, where JavaScript and Python write `SS`. Never use a locale's rules for keys, protocol words or file names.

```go
func upperFor(language, s string) string {
	switch base, _, _ := strings.Cut(strings.ToLower(language), "-"); base {
	case "tr", "az":
		return strings.ToUpperSpecial(unicode.TurkishCase, s)
	}
	return strings.ReplaceAll(strings.ToUpper(s), "ß", "SS") // as JavaScript and Python do
}
```

4. **`sort.Strings` sorts bytes.** `Zebra` comes before `apple`, and `Äpfel` after both. For `localeCompare` or `Intl.Collator` use `golang.org/x/text/collate`, and record the lists that matter: its tables may be of another version than the original's ICU.
5. **`time.LoadLocation` needs a zone database.** A minimal container has none, and the call fails there only. Import `time/tzdata`. Do not cache "today" without the zone in the key.

## Prove it with go-anything

```sh
go-anything app record --http --inputs languages.jsonl . -- node server.js
go-anything app replay . --build ./go/app/app
go-anything record ./go/labels-go --pin-clock --inputs names.jsonl
go-anything explain time-zones
go-anything diff ./go/labels-go
go-anything gate ./go/labels-go
```

Send the same URL with two languages, and the ETag of the first answer with the second request. One server gets the requests in the order of their names.

## Checklist

- [ ] Each header or setting that changes the body is in `Vary` and in the key of every cache.
- [ ] A request with several tags, a weak tag and `*` gets the original's 304 or 200.
- [ ] Names with `i`, `I`, `ı`, `İ`, `ß` and accents were recorded for each language you serve.
- [ ] The port ran once with `TZ` and `LANG` set to other values and gave the same answers.
- [ ] It ran in the container it ships in, with zones other than UTC.

## Does not cover

- Status codes, headers and bodies in general: see [port-http-service](../port-http-service/SKILL.md).
- Days with 23 or 25 hours: see [port-scheduled-jobs](../port-scheduled-jobs/SKILL.md).
- Keys of rendered pictures: see [verify-thumbnail-cache](../verify-thumbnail-cache/SKILL.md).
