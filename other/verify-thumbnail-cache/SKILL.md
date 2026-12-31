---
name: verify-thumbnail-cache
description: Verify the thumbnail or preview cache of a Go port - what belongs in the key, when an entry is dropped, and why an old picture stays after an edit. Use when porting image resizers, video preview strips, document previews or any cache of rendered files.
---

# Verify Thumbnail Cache (Keys, Invalidation, Stale Images)

A cache is wrong in one way that matters: it answers with the picture of something else. Either the key leaves out something that changes the picture, or the file changed between the moment the key was made and the moment it was read.

## When to use

- Porting a resizer with a disk or memory cache, a preview strip, or `next/image`-like handlers.
- After an edit the old thumbnail stays until the cache is deleted by hand.
- A picture shows up in the size, crop or format of another request.

## Inspect the original

- List everything that changes the pixels: the source's bytes, width, height, fit, crop, quality, format, device scale, rotation from EXIF, background, the time in a video, the renderer's version.
- Find how it notices a changed source: a hash of the bytes, size and modification time, an ETag, or never?
- Find how the parts are joined into a key, and whether two different lists can give the same text.
- Find whether the port may use the entries that the original wrote. Then the key must be equal byte for byte, and so must the pictures.
- Find what it stores for a source that cannot be read, how long, and what limits the size of the cache.

## Go traps and fixes

1. **Modification time as the identity of the source.** A copy that keeps times, a restore from version control or two saves within the clock's step leave the same time and often the same size. `ModTime().Unix()` makes the step a whole second. Use the bytes when they are read anyway.
2. **Making the key first and reading the file later.** An edit between the two stores the new picture under the old key, or the old one under the new key, and that entry stays. Read once, then make the key and the picture from the same bytes.
3. **Joining the parts without a rule.** `fmt.Sprintf("%d%d", w, h)` is the same for 1 and 11 as for 11 and 1. Encode a struct: field names and quotes keep the parts separate, and a field added later changes every key.

```go
type ThumbSpec struct {
	Width, Height int
	Fit, Format   string
	Quality       int
	Renderer      int // raise it when the same input gives other pixels
}

func thumbKey(source []byte, spec ThumbSpec) (string, error) {
	parts, err := json.Marshal(struct {
		Source [sha256.Size]byte
		Spec   ThumbSpec
	}{sha256.Sum256(source), spec})
	if err != nil {
		return "", err
	}
	sum := sha256.Sum256(parts)
	return hex.EncodeToString(sum[:]), nil
}

type ThumbCache struct {
	mu      sync.Mutex
	entries map[string][]byte
}

// Load reads the source once: the key and the picture come from the same bytes.
func (c *ThumbCache) Load(read func() ([]byte, error), spec ThumbSpec, render func([]byte, ThumbSpec) ([]byte, error)) ([]byte, error) {
	source, err := read()
	if err != nil {
		return nil, err
	}
	key, err := thumbKey(source, spec)
	if err != nil {
		return nil, err
	}
	c.mu.Lock()
	defer c.mu.Unlock()
	if thumb, ok := c.entries[key]; ok {
		return thumb, nil
	}
	thumb, err := render(source, spec)
	if err != nil {
		return nil, err // a failure is not stored
	}
	if c.entries == nil {
		c.entries = map[string][]byte{}
	}
	c.entries[key] = thumb
	return thumb, nil
}
```

The lock is held during the render, so one picture is made at a time and never twice. For more at once, keep one lock per key.

4. **Reading every source to save a render.** Hashing a large video on each request costs more than it saves. Then compare size, modification time in nanoseconds and inode first, and read again when the file is so new that its time could still repeat.
5. **The browser has its own copy.** A right answer from the server changes nothing while the page asks for the same URL with a long `max-age`. Put a piece of the key in the URL, as the original does.

## Prove it with go-anything

```sh
go-anything record ./go/thumbkey-go --inputs specs.jsonl
go-anything fuzz ./go/thumbkey-go --cases 500
go-anything app record --http --fresh images --inputs edit-then-get.jsonl . -- node server.js
go-anything app replay . --build ./go/app/app
go-anything gate ./go/thumbkey-go
```

One server gets the requests in the order of their names, so call them `1-get`, `2-edit`, `3-get`. Change the picture without changing its size.

## Checklist

- [ ] Every option that changes the pixels changes the key; each has a test that changes it alone.
- [ ] An edit that keeps size and modification time gives a new picture.
- [ ] A file replaced during a render does not leave an entry under the wrong key.
- [ ] A new version of the renderer does not show the old one's pictures.
- [ ] A broken source is tried again as soon as it was fixed.

## Does not cover

- HTTP validators and `Vary`: see [verify-cache-locale](../verify-cache-locale/SKILL.md).
- Which file a path names: see [verify-file-identity](../verify-file-identity/SKILL.md).
- Which frame of a video is grabbed: see [verify-video-seeking](../verify-video-seeking/SKILL.md).
