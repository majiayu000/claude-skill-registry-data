---
name: collection-view-accessibility
description: Diagnose and fix Hosanna CollectionView audio-guide and Roku screen-reader behavior. Use for missing item titles, missing first-item announcements, stale speech during focus movement, incorrect row/item positions, or changes to CollectionViewFocusManager speech lifecycle.
---

# CollectionView Accessibility

Trace speech through `src/hosanna-list/CollectionViewFocusManager.ts` before changing screen-level code.

## Item speech contract

`speakAudioGuideItemForCurrentFocus()` reads the focused data-source item's `title` field and constructs the item position itself. It does not consume an `audioGuideItem` property from ordinary CollectionView data items.

When an API model uses another display field, map it while building the row:

```ts
return {
  ...item,
  title: item.label,
};
```

Do not add item-level `audioGuideItem` as a substitute unless CollectionViewFocusManager is explicitly changed to support it.

## Focus lifecycle

- Item-to-item animations announce from `setFocusComplete()`.
- Initial CollectionView focus does not pass through animation completion.
- Announce focus entry explicitly from `CollectionView.onFocus()` after correcting indices and synchronizing focus info.
- Do not call `setFocusComplete()` merely to trigger speech; it also commits animation state, focused indices, cell status, and row focus.
- Force an entry announcement so returning to the same selected item speaks again.
- Keep `flushPrevious: true` for directional navigation so stale speech is interrupted.
- Let `CustomViewRow` handle its own audio guide.

## Verification

Add tests covering:

1. API display fields are mapped to `title` in row items.
2. Focus entry announces title, item position, and row context.
3. Re-entering on the same item announces again.
4. Internal CollectionView refocusing does not produce duplicate speech.
5. Item animation completion retains its normal deduplication behavior.

Run the focused Vitest files, lint changed files, and build Roku output when application code is affected.
