---
name: port-editor-behavior
description: Port the text-editing core of an editor or input field to Go - applying several edits, moving selections, grouping undo steps, line endings and composition (IME) input. Use when migrating an editor model, a collaborative document, a code formatter's edits or a terminal line editor.
---

# Port Editor Behavior (Undo Groups, Selections, Line Endings, Composition)

People notice an editor's core by feel. One undo takes back a word, not a letter; the caret stays where the text around it went; Japanese input is not taken for shortcuts. None of it is in a type signature, and all of it is in the original's code.

## When to use

- Porting an editor's document model, a line editor, or code that applies edits from a formatter or a language server.
- Undo takes back too little or too much, or the caret jumps after an edit elsewhere.
- Files come back with other line endings, or the port mixes them.

## Inspect the original

- Find what ends an undo group: a pause (how long?), a caret move, a new line, another kind of edit, a save?
- Find what undo brings back besides the text: the selection before the edit, the scroll position, the "unsaved" mark?
- Find how it applies several edits at once: are their positions all in the old text, or each in the result of the one before?
- Find which side a caret stays on when text is inserted exactly at it. It often differs for the user's own typing and someone else's edit.
- Find what it stores for line endings: the first one, the most frequent one, or one per line? What does a paste do?
- Find what happens between the start and the end of a composition: are shortcuts off, is the text saved, is it one undo step?

## Go traps and fixes

1. **Applying edits from first to last.** After the first one, the positions of the others are wrong. When all positions are in the old text, build the result from left to right and copy what lies between. Refuse edits that overlap instead of guessing.

```go
// TextEdit replaces the bytes From..To of the old text.
type TextEdit struct {
	From, To int
	Text     string
}

// applyEdits applies edits whose positions are all in the old text, and moves the caret with it.
// A caret where text is inserted stays before it, unless after is set.
func applyEdits(old string, edits []TextEdit, caret int, after bool) (string, int, error) {
	sorted := slices.Clone(edits)
	slices.SortStableFunc(sorted, func(a, b TextEdit) int { return cmp.Compare(a.From, b.From) })
	var out strings.Builder
	pos, moved := 0, caret
	for _, e := range sorted {
		if e.From < pos || e.To < e.From || e.To > len(old) {
			return "", 0, fmt.Errorf("edit %d..%d overlaps another one or is outside the text", e.From, e.To)
		}
		out.WriteString(old[pos:e.From])
		switch {
		case caret > e.From && caret >= e.To, caret == e.From && caret == e.To && after:
			moved += len(e.Text) - (e.To - e.From)
		case caret > e.From: // the text around the caret was replaced
			moved += e.From - caret
		}
		out.WriteString(e.Text)
		pos = e.To
	}
	out.WriteString(old[pos:])
	return out.String(), moved, nil
}
```

2. **Grouping undo by time alone.** Two letters typed in two places within the pause become one step. Join an edit to the one before only when it is of the same kind and starts where that one ended. A composition is one step, however long it takes.

```go
type EditRecord struct {
	Kind        string // "type" or "delete"
	Start, End  int    // where the edit began, and the caret after it
	Composition int    // not 0 while an input method composes; the same number until it ends
	At          time.Time
}

func sameUndoStep(prev, next EditRecord, pause time.Duration) bool {
	if prev.Composition != 0 || next.Composition != 0 {
		return prev.Composition == next.Composition
	}
	return prev.Kind == next.Kind && prev.End == next.Start && next.At.Sub(prev.At) <= pause
}
```

3. **`strings.ReplaceAll(text, "\r\n", "\n")` on load, and nothing on save.** The user's version control then shows every line as changed. Keep the ending that was found, also for the text of a paste, and the missing newline at the end of the file.
4. **A redo list that outlives a new edit.** Clear it on every edit that is not itself an undo or redo.

## Prove it with go-anything

A document with undo is a state machine. Let `explore` reach its states with short sequences of calls (TypeScript, JavaScript and Python classes), and record longer ones:

```sh
go-anything explore ./go/document-go --states 200 --depth 6
go-anything record ./go/document-go --explore-states 200 --pin-clock --inputs typing.jsonl
go-anything diff ./go/document-go
go-anything mutate ./go/document-go
go-anything gate ./go/document-go
```

## Checklist

- [ ] Type, move, type, undo takes back what the original takes back.
- [ ] Two edits at once, touching and at the same place, give the original's text and caret.
- [ ] A file with `\r\n`, one with mixed endings and one without a last newline come back byte for byte.
- [ ] A composition is one undo step, and one that is cancelled leaves none.
- [ ] After an undo and a new edit there is nothing to redo.

## Does not cover

- UTF-16, byte and rune offsets: see [verify-text-positions](../verify-text-positions/SKILL.md).
- Bringing drafts back after a crash: see [verify-session-restore](../verify-session-restore/SKILL.md).
