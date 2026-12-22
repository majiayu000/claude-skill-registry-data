---
name: port-streams
description: Port streaming parsers, chunked byte/UTF-8 decoders, NDJSON/SSE/CSV pipelines and incremental writers to Go io.Reader and io.Writer. Use when data arrives in arbitrary chunks or must not be buffered whole in memory.
---

# Port Streams (UTF-8 Across Chunks and Partial Writes)

Streaming code breaks in Go when a multi-byte UTF-8 sequence lands across a chunk boundary, when `io.Reader.Read` returns both `n > 0` and `io.EOF` on the same call, or when `bufio.Scanner` silently stops at its 64 KiB token limit.

## When to use

- Porting Node `Transform` streams, Python generators/iterators, or chunked HTTP/SSE/NDJSON readers to Go.
- Processing files or network bodies too large to hold in memory with `io.ReadAll`.
- Debugging corrupted replacement characters (`\uFFFD`) or truncated trailing bytes in Go ports.

## Inspect the original

- Check chunk boundaries: does the original decode UTF-8 incrementally (like Node `StringDecoder` or Python `codecs.getincrementaldecoder`)?
- Check invalid UTF-8 policy: replace with U+FFFD, pass raw bytes through, or return an error?
- Check line/record limits, delimiter rules (`\n` vs `\r\n`), and whether a final record without a trailing newline is emitted.
- Check flush semantics: does the original flush after every record (e.g. SSE/NDJSON) or only on close?

## Go traps and fixes

1. **Decoding `string(buf[:n])` splits multi-byte UTF-8 runes across reads.** A 3-byte rune like `€` (`E2 82 AC`) or 4-byte emoji split across two `Read` calls turns into corrupted bytes if decoded per chunk. Carry trailing incomplete UTF-8 bytes (`utf8.UTFMax - 1` at most) into the next read, and process `n > 0` **before** checking `err == io.EOF`.

```go
func streamValidUTF8(r io.Reader, emit func(string) error) error {
	var buf [4096]byte
	var carry []byte
	for {
		n, err := r.Read(buf[:])
		if n > 0 {
			chunk := append(carry, buf[:n]...)
			cut := len(chunk)
			// Back up over a trailing incomplete UTF-8 sequence (at most 3 bytes).
			for i := 1; i <= 3 && i <= len(chunk); i++ {
				tail := chunk[len(chunk)-i:]
				if utf8.RuneStart(tail[0]) {
					if !utf8.FullRune(tail) {
						cut = len(chunk) - i
					}
					break
				}
			}
			if cut > 0 {
				if emitErr := emit(string(chunk[:cut])); emitErr != nil {
					return emitErr
				}
			}
			carry = append(carry[:0], chunk[cut:]...)
		}
		if err == io.EOF {
			if len(carry) > 0 {
				return emit(string(carry))
			}
			return nil
		}
		if err != nil {
			return err
		}
	}
}
```

2. **Partial writes and unflushed buffers.** Always check the error from `bufio.Writer.Flush()` before closing, and use `io.WriteString` / `w.Write` (Go's `io.Writer` contract requires returning a non-nil error if `n < len(p)`).
3. **`bufio.Scanner` fails on lines > 64 KiB.** For unbounded lines, use `bufio.Reader.ReadBytes('\n')` or raise `scanner.Buffer` to the original's documented max line size.

## Prove it with go-anything

Feed 1-byte and 2-byte chunked readers with multi-byte UTF-8 and lines exceeding 64 KiB, then prove parity:

```sh
go-anything record ./go/stream-go --inputs utf8-chunks.jsonl
go-anything diff ./go/stream-go
go-anything fuzz ./go/stream-go --cases 300
go-anything gate ./go/stream-go
```

## Checklist

- [ ] Every `Read` loop handles `n > 0` before checking `err == io.EOF`.
- [ ] Multi-byte UTF-8 runes split at 1-, 2-, and 3-byte boundaries decode identically to the original.
- [ ] `bufio.Scanner` either has an explicit `Buffer` matching the original's limit or is replaced with `bufio.Reader`.
- [ ] `bufio.Writer.Flush()` error is checked and returned; never discarded in a `defer`.
- [ ] `go-anything diff`, `fuzz`, and `gate` pass with zero mismatches.

## Does not cover

- CLI pipe exit codes and stdin `-` handling: see [port-cli](../port-cli/SKILL.md).
- Atomic file persistence on disk: see [verify-file-state](../verify-file-state/SKILL.md).
