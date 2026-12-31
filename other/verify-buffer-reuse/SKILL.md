---
name: verify-buffer-reuse
description: Verify a Go port that reuses frames and byte buffers - sync.Pool, slices that share memory, row stride and stale pixels. Use when porting image, video, audio or network code whose output shows parts of an earlier frame, changes after it was returned, or is right with one worker only.
---

# Verify Buffer Reuse (sync.Pool, Aliasing, Stale Pixels)

The original made a new buffer for each frame, or its library cleared it. A port that reuses memory is faster and can show yesterday's pixels: a buffer from a pool holds whatever the last user left, and a slice handed to somebody else still points into it.

## When to use

- Adding `sync.Pool` or a reused `[]byte` to a port, for speed or against garbage collection.
- An output has a strip of another frame at its edge, or is right alone and wrong in parallel.
- A cached or queued result changes after it was stored.

## Inspect the original

- Find who owns each buffer: does a function return new memory, a view (`subarray`, `memoryview`, a NumPy slice) or the same object each time?
- Find what is in a new buffer: zeros (`Buffer.alloc`, `np.zeros`) or anything (`Buffer.allocUnsafe`, `np.empty`)?
- Find the row length in memory. Images often have padding at the end of each row, so it is more than width times 4.
- Find every place that keeps a frame after the call: a cache, a queue, an encoder that works in the background, a preview.

## Go traps and fixes

1. **A pool gives back dirty memory.** Code that draws only part of a frame, or a frame smaller than the last one, leaves old pixels. Clear the part you hand out, not only the first time.
2. **`Put` before the last reader is done.** Returning `buf.Bytes()` after `Put(buf)`, or giving a frame to an encoder and putting it back at once, lets the next user write into it. The one who reads last puts it back. Whatever is stored gets its own copy.

```go
type Frame struct {
	Width, Height int
	Pix           []byte // 4 bytes per pixel, rows without padding
}

type FramePool struct{ frames sync.Pool }

// Get returns a frame of zeros, in used memory when there is enough of it.
func (p *FramePool) Get(width, height int) *Frame {
	f, _ := p.frames.Get().(*Frame)
	if f == nil {
		f = &Frame{}
	}
	size := width * height * 4
	if cap(f.Pix) < size {
		f.Pix = make([]byte, size)
	}
	f.Width, f.Height, f.Pix = width, height, f.Pix[:size]
	clear(f.Pix)
	return f
}

// Put gives the memory to the next Get. The caller must not touch the frame again.
func (p *FramePool) Put(f *Frame) { p.frames.Put(f) }

// Keep is a copy for a cache, a queue or a caller.
func (f *Frame) Keep() *Frame {
	return &Frame{Width: f.Width, Height: f.Height, Pix: bytes.Clone(f.Pix)}
}
```

3. **`append` to a part of a buffer writes over the next part.** `row := pix[0:16]` has the capacity of everything after it. Cut the capacity too, `pix[0:16:16]`, before giving a part away.
4. **Copying rows as one block.** When the two sides have different padding, each row starts a little further off and the picture leans. Copy row by row.

```go
func copyRows(dst []byte, dstStride int, src []byte, srcStride, rowBytes, rows int) {
	for y := range rows {
		copy(dst[y*dstStride:][:rowBytes], src[y*srcStride:][:rowBytes])
	}
}
```

5. **`image.RGBA.SubImage` shares pixels** and keeps the big image's `Stride`; its `Pix` does not end where the part ends. Walk it with `PixOffset`.
6. **C code keeps the pointer.** Memory passed over cgo may be used by C only during the call. For longer use it has to be C memory, or be pinned with `runtime.Pinner`.

## Prove it with go-anything

A case that runs alone in a fresh process cannot show reuse. Record a sequence of frames of different sizes in one call, and run the port in parallel under the race detector:

```sh
go-anything record ./go/frames-go --inputs frame-sequences.jsonl
go-anything diff ./go/frames-go
go-anything fuzz ./go/frames-go --cases 300
go-anything explain slice-aliasing
go-anything bench ./go/frames-go
go-anything gate ./go/frames-go
go test -race ./...
```

Measure with `bench` before you add a pool. If it does not show a gain, a new buffer per frame is the better port.

## Checklist

- [ ] A small frame after a large one has no old pixels.
- [ ] No slice of a pooled buffer is returned, cached or queued without a copy.
- [ ] Each `Put` has one place, after the last reader, on the error path too.
- [ ] Images with row padding and odd widths were recorded.
- [ ] The results are the same with 1 and with 16 goroutines.

## Does not cover

- Order and errors of background writes: see [verify-async-writes](../verify-async-writes/SKILL.md).
- Honest timings: see [verify-benchmarks](../verify-benchmarks/SKILL.md).
- Several exports at once: see [port-parallel-exports](../port-parallel-exports/SKILL.md).
