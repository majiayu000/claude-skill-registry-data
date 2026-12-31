---
name: verify-text-positions
description: Convert text positions correctly between UTF-16 units, UTF-8 bytes, code points and graphemes in a Go port. Use when porting a language server, linter, formatter, parser, editor or highlighter whose offsets, columns or ranges come from JavaScript, Python, Java or LSP.
---

# Verify Text Positions (UTF-16, UTF-8, Runes, Graphemes)

"Column 5" has four meanings. JavaScript, Java and LSP count UTF-16 units, Python counts code points, Go counts bytes, and a user counts what they see as one character. All four agree on ASCII, so the tests pass, and the first emoji in a comment moves every squiggle after it.

## When to use

- Porting a linter, parser, formatter, highlighter or LSP server, or anything that prints `line:column`.
- An edit lands inside a character, or an underline is shifted on lines with accents or emoji.
- Go code panics with "slice bounds out of range" on an offset that came from an editor.

## Inspect the original

- For each number that leaves the program, write down its unit, whether it starts at 0 or 1, and whether the end is included.
- For LSP: the unit is UTF-16 unless client and server agreed on another one (`positionEncoding`).
- Find what ends a line. LSP takes `\n`, `\r\n` and a lone `\r`; JavaScript's own lines also end at U+2028 and U+2029; other tools split on `\n` only.
- Find what an offset past the end of the line, or in the middle of a surrogate pair, does: is it clamped, moved or refused?
- Find whether a byte order mark counts, and what a tab counts in a printed column.

## Go traps and fixes

1. **Indexing a Go string with a foreign offset.** `line[:5]` is five bytes. Convert at the border, once, and use bytes everywhere inside.

```go
// byteOffset turns a UTF-16 position in a line into a byte offset. A position past the end is the
// end, and one inside a surrogate pair is the start of its character.
func byteOffset(line string, units int) int {
	for i, r := range line {
		size := utf16.RuneLen(r)
		if units < size {
			return i
		}
		units -= size
	}
	return len(line)
}

// utf16Column is the other way: the UTF-16 position of a byte offset in a line.
func utf16Column(line string, offset int) int {
	units := 0
	for i, r := range line {
		if i >= offset {
			break
		}
		units += utf16.RuneLen(r)
	}
	return units
}
```

2. **`[]rune` is not the answer for JavaScript or LSP.** It counts code points, which is what Python does. An emoji is 1 rune, 2 UTF-16 units and 4 bytes.
3. **Splitting on `\n` only.** A `\r` stays at the end of each line and counts as a column, and a lone `\r` does not end a line at all. Find the line starts by the original's rule.

```go
// lineStarts gives the byte offset of each line, ended as LSP says: \n, \r\n or a lone \r.
func lineStarts(text string) []int {
	starts := []int{0}
	for i := 0; i < len(text); i++ {
		if text[i] == '\r' && i+1 < len(text) && text[i+1] == '\n' {
			i++
		} else if text[i] != '\n' && text[i] != '\r' {
			continue
		}
		starts = append(starts, i+1)
	}
	return starts
}
```

4. **The standard library has no graphemes.** A flag, a family emoji or `e` with a combining accent is several runes and one step of the cursor. If the original uses `Intl.Segmenter` or a library, use a Go package made for the same Unicode version, and record the clusters you care about; do not write the rules yourself.
5. **Invalid UTF-8.** `range` gives U+FFFD and moves one byte. A string that came through JavaScript has U+FFFD in it already, three bytes long, so offsets differ after it. Decide where the text is repaired, and count after that.

## Prove it with go-anything

Give each function lines with one, two, three and four byte characters, and ask for every column, past the end too:

```sh
go-anything record ./go/positions-go --inputs positions.jsonl
go-anything coverage ./go/positions-go --interval at:1:0:8
go-anything diff ./go/positions-go
go-anything fuzz ./go/positions-go --cases 500
go-anything explain bytes-vs-runes
go-anything gate ./go/positions-go
```

`--interval` names the function (`at`), its argument and the range of columns that matters, and lists what the recording leaves out.

## Checklist

- [ ] Every offset in the code has a unit in its name or its type.
- [ ] Lines with an accent, a CJK character, an emoji and a joined emoji each have a case.
- [ ] Converting there and back gives the same offset at every character's start.
- [ ] `\r\n`, a lone `\r` and a last line without an end were recorded.
- [ ] A position past the end of the line or the file does what the original does, without a panic.

## Does not cover

- Characters cut between two reads: see [port-streams](../port-streams/SKILL.md).
- Moving positions through edits: see [port-editor-behavior](../port-editor-behavior/SKILL.md).
- Upper case, sorting and other rules of a language: see [verify-cache-locale](../verify-cache-locale/SKILL.md).
