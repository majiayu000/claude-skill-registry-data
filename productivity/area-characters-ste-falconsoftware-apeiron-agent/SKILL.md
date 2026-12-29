---
name: area-characters
description: "Apeiron Engine, Characters & animation: importing, rigging, skinning, posing and animating characters, attaching props, and verifying a bind with numbers."
---

# Characters & animation (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/characters"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/character-from-prompt` | A rigged, animated character from a prompt, end to end: generate or import, rig, bind, clips, anim graph. |
| `authoring/character-rig` | Import, rig, skin, pose and animate a character and attach a hand prop, with numeric readback. |
| `authoring/rig-verify-fix` | Judge a finished bind by numbers and repair it: the five rig judges, their blind spots, the fix verbs. |
| `authoring/pose-by-text` | Pose any rig by numbers, not screenshots - read and write bend/side/twist, reach, grip, limit, diff, then look. |
| `authoring/take-polish` | Polish a hand-keyed take to shippable, gated by the motion judge: contacts first, then body, feet, arcs, hands. |

## Ops it names

`asset.import`, `rig.fit`, `scene.bind_skin`, `rig.check`, `rig.pose`, `rig.inspect`, `anim.clip`, `scene.attach_to_bone`, `anim.inspect`, `scene.screenshot_clip`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
