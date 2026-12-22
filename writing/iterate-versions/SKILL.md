---
name: iterate-versions
description: Make a view versioned, make its next version from a direction, write directions, change a version's status, delete a version or set up a comparison, in an Endless Prototyping Playground prototype.
---

# Iterate on a view with versions

Versions keep successive attempts at one screen side by side instead of overwriting the view or copying it loose. The [prototypes README](../../README.md), "Versions", is the contract; the Manual's Versions chapter is what the person reads. Writing directions and making versions is the agent's job: the person picks, rejects, compares and comments in the studio, and the page has no button for a new version.

## What a versioned view is

A folder named after the view, with one view file per version beside a `versions.json`:

```
Home/
  v01.vue
  v02.vue
  versions.json
```

```json
{
  "order": ["<ID of v01>", "<ID of v02>"],
  "status": { "<ID of v02>": "picked" },
  "direction": { "<ID of v01>": "What the version after it should change." },
  "next": "The direction for the version not made yet."
}
```

- Each version is an ordinary view with its own `@studio-id`, address, named states and comments. Comments stay on the version they were written on.
- `order` lists permanent IDs, oldest first. `status` holds only `"picked"` or `"rejected"`; a version with no key is in the running. A view has at most one pick.
- `direction` is keyed by the version it was written from and says what the version after it should change. `next` is the brief for the version not made yet.
- The view's row in the file tree opens the picked version, else the newest.
- Use versions for successive attempts at one screen. For variations of one attempt (signed out, empty, an error), make separate views instead.

## Before you start

1. Run `yarn studio context src/prototypes/<contributor>/<folder> --json` and respect `canEdit`. Only the prototype's owner or an Admin may make versions, and never in an archived prototype. Anyone may list them.
2. Find out whether the view is versioned: `yarn studio versions src/prototypes/<contributor>/<folder>/<view> --json` (`<view>` is the folder or any file in it). It answers `{ view, folder, prototype, opens, versions, next }`: every version oldest first with its number, permanent ID, status and direction, the version that opens, and `next`. A plain view answers that it isn't versioned.
3. Read the comments on the version you start from: they are usually the feedback behind the request (follow the comments module's `address-comments` skill to read and answer them).

## Make a view versioned

4. When the person asks for a new version of a plain view, that request is their agreement to make it versioned; say in your reply that you did. For anything less explicit ("try another layout"), ask whether to keep the current one as a version first.
5. Run `yarn studio versions src/prototypes/<contributor>/<folder>/<View>.vue make` to preview, then the same with `--yes`. The view becomes `<View>/v01.vue` and keeps its permanent ID, so its address, comments and named states stay, and links to it are repaired. The person can do the same with **Make versioned** in the view's menu in the file tree. Never move the file into a folder by hand.

## Make the next version

6. **Get the brief.** `next.direction` from step 2 is the brief. When the person's message says what to change and `next` doesn't, write their words into `next` in `versions.json` first (step 10), so the reason stays with the work. When neither says what to change, ask.
7. **Preview.** `yarn studio versions <view> next` shows the number the new version takes, the version it copies (the picked one, else the newest) and the direction it carries. To start from another version, ask the person to pick it first, or say which one the copy starts from and why.
8. **Make it.** The same with `--yes` writes `vNN.vue` with new permanent IDs for the view and each named state, moves `next` onto the copied version's direction and clears `next`. It prints the file and address. Pass its refusals on as they are (not yours, archived). Never copy a version file yourself: two files with one ID stop the build.
9. **Apply the direction** to the new `vNN.vue` only. Leave every other version as it is: they are the record of what was tried. Then check the preview (see "Check it").

To make several alternatives at once, make the versions one after another, writing each one's brief into `next` before its `next --yes`, and tell the person which version follows which direction.

## Directions

10. Directions are text in `versions.json`: `direction` keyed by a version's permanent ID, and `next`. Edit them with your file tools: keep the IDs, the other fields and the file's other lines as they are, and leave out empty text. There is no command for directions. While `yarn dev` runs, the person sees the change in the Versions strip at once (the version's note, and the Next card's "No direction yet" or its text).

## Statuses

11. Never change a status unless the person asks. When they do, edit `status`: `"picked"` or `"rejected"` keyed by the version's permanent ID. Picking another version means removing the old pick's key in the same edit. Removing a key puts a version back in the running. Rejecting never deletes. In the studio the person does this with **Pick** and **Reject** on the open version's card.

## Delete a version

12. Delete a version only when asked. The file tree's Delete also removes its ID from `versions.json`. When you remove the file yourself, remove its ID from `order`, `status` and `direction` too: an ID left behind stops the build, naming the file, and shows the versions as plain views. A view's only version isn't deleted alone: delete the view's folder.

## Compare and review

13. To look at two versions side by side, point the person to **Compare** on the open version's card: it changes no files, and a card clicked in the strip goes to the right side.
14. Make a Review canvas (every version side by side, each linked to its address) only when the person asks, with the [canvas skill](../../../canvas/skills/use-canvas/SKILL.md) and the version files (`<view>/v01.vue`, …).

## Check it

15. Open the new version's address (printed by `next --yes`) in the running studio and read the preview's state as [build-prototype](../build-prototype/SKILL.md) describes in "Check it": `data-preview-state` must be `ready` and `data-preview-freshness` not `stale`.
16. List the versions again (step 2): the new version is in the running, carries the direction it was made from, and `next` is empty unless you wrote the following one.
17. Run `yarn studio check` and `yarn studio identity-audit`; both must pass. If the view comes first in the prototype, refresh the gallery picture with `yarn studio thumbnails src/prototypes/<contributor>/<folder>` and `--yes`.
18. Tell the person the version's number and address, the direction it applied, and anything you decided alone.
