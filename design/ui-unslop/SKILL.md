---
name: ui-unslop
description: Checklist for building or reviewing app UI that looks AI-generated, such as accent stripes on cards, helper text under every field, nested modals, ad-style copy, a badge on every row, layout shift, tiny row buttons and mismatched skeletons. Use when building a product screen or reviewing one for generated-looking defaults.
metadata:
  category: visual-media
---

# Unslop your UI

Run this when building and reviewing a screen. Minimalism is not the goal; every element should be there on purpose. Keep an exception, such as a border that encodes state, only if you can say why in one sentence.

Related: `frontend-design` for visual direction and voice, `better-ui` for exact surface and icon values, `design-taste-frontend` for marketing pages.

## Checklist

1. **No accent stripes on cards.** Drop the colored left bar on rounded cards. Row borders and dividers are fine. If color means something, say it in text or an icon too.
   Before: orders as cards with blue, teal, purple and red stripes. After: plain rows with item, customer, price and time.

2. **Delete extra text.** Cut helper lines that repeat the label or explain the button. Keep hints for facts the user cannot see, such as a limit or format.
   Before: "Clicking this button will start your export." After: title, Account, Dates, Format, controls and one button.

3. **Never nest modals.** One dialog at a time. Do sub-steps inline, and confirm a discard inline or with undo.
   Before: New event → Add guests → Create group → "Discard this group?". After: one New event dialog with guests picked inline.

4. **Write plain copy.** Name things by what they are; label buttons with their action. Cut copy that sells, assumes missing context or tries to be funny.
   Before: "Your files, finally free", "Let's go!", "Sleep well tonight", "Goodbye, clutter!". After: "Files", "Upload files", "Backups", "Deleted files".

5. **Critique it, then delete more.** Once it works, review only to remove: greetings, unrequested stat cards, chips, metadata repeated on every row.
   Before: "Welcome back, Sam", three stat cards, four chips, "Booked 3 days ago on the website" per row. After: title, Add booking, rows with guest, cabin and dates.

6. **Badges are for exceptions.** Show the normal state as text; badge only the row that needs attention.
   Before: Delivered, On time, Delayed, all badged. After: "Arrives Dec 23" as text; only "Arrives Dec 29, was Dec 24" gets Delayed.

7. **No layout shift.** Reserve space for late content with `width` and `height` or `aspect-ratio`.
   Before: the room photo loads above the title and pushes Book room down. After: a fixed-ratio slot from first paint.

8. **Make the whole row clickable.** If a row opens one thing, make the row the target, marked by a chevron or hover.
   - Use one real `<a>` or `<button>`, or stretch the main link, with Tab, Enter and a visible focus ring. No handlers on a bare `div`.
   - Keep checkboxes, menus and copy buttons as separate targets that stop propagation. Never nest interactive elements.
   - If people copy from rows, ignore the click when `window.getSelection()` has text or the pointer moved a few pixels. Otherwise skip the guard.

   Before: a small View button per patient row. After: a chevron and whole-row hover.

9. **Study real apps.** For common screens like checkout or settings, follow how two or three mature apps lay them out unless you have a reason not to.
   Example: a checkout with address, delivery date, card, Total and Place order, arranged like real checkouts.

10. **Use one skeleton.** One loading skeleton shaped like the content, not generic blocks, a spinner and an empty state in turn. Show "No messages yet" only after loading returns nothing.
    Before: grid blocks, then a flash of "No messages yet". After: avatar-and-two-lines rows.

## Before you finish

Walk loading, empty, normal, error and narrow states, and try clickable rows by keyboard. Report findings as check number, element and fix, and name states you could not open.
