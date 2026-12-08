---
name: playtest-screenshots
description: Load before you enter Play mode in this project's Editor from the shell to take in-game screenshots, run a world tour, build a shot sheet for the owner, or move the player or camera to a spot. It covers spectator mode (G), teleporting, the in-game console (`tp`, `locate`, `goto`), hiding the HUD, freezing daylight, `unity cmd capture game_view`, and finding biome spots. For new voxels and the in-game test wall, use `new-voxel`.
---

# Play-tests and screenshots

You need your own Editor and an Editor slot (`editor-queue-timing`), and the `unity-cli` rules apply. Take shots
**after** the test tiers (`unity-tests`), because a Play session before a test run has led to crashes. UI and
in-game behaviour are the owner's to judge. List what they should look at, and never claim that something works
in the game.

## The loop

Start `watch-editor.ps1 -Mode health` in the background before Play mode (`unity-cli`, "Fail fast"), and wrap
every call below in `timeout 60` (`timeout 20` for evals), so a frozen Play session trips within minutes.

```bash
cd "<worktree>"
E() { unity cmd eval -- "$1" 2>&1 | grep -viE 'token|bearer|authorization' | tail -1 | cut -c1-200; }
unity cmd scene open --path Assets/Scenes/SampleScene.unity > /dev/null 2>&1   # a fresh Editor may show an empty scene
unity cmd editor.playmode start > /dev/null 2>&1      # also turns Run In Background on until Play mode ends
sleep 25                                              # first chunks
E 'var h = UnityEngine.GameObject.Find("HUD"); if (h != null) h.SetActive(false);
   var d = UnityEngine.Object.FindFirstObjectByType<Engine.Scripts.Render.DayNightCycle>(); if (d != null) { d.Speed = 0; d.TimeOfDay = 12.5f; }
   var m = UnityEngine.Object.FindFirstObjectByType<Player.PlayerControllerManager>();
   m.SwitchMovementMode(Player.PlayerControllerManager.MovementMode.Spectator, true); return "setup ok";'
# per shot: x y z yaw pitch
E 'var m = UnityEngine.Object.FindFirstObjectByType<Player.PlayerControllerManager>();
   m.transform.position = new UnityEngine.Vector3(190, 232, 880); m.transform.rotation = UnityEngine.Quaternion.Euler(0, 270, 0);
   UnityEngine.Object.FindFirstObjectByType<Player.LookController>().SetPitch(8); return "posed";'
sleep 22                                              # chunks around the new spot
unity cmd capture game_view --source camera --width 1920 --height 1080 --output-path "Temp/shots/s01.png" > /dev/null 2>&1
unity cmd editor.playmode stop > /dev/null 2>&1
cp Temp/shots/*.png "<notes folder or scratchpad>/"   # Temp/ is wiped when the Editor restarts
git checkout -- ProjectSettings/                      # Play mode rewrites some ProjectSettings files
```

- **Spectator mode** flies through blocks and has no CharacterController that snaps back. In the game, **G**
  cycles walking → flying → spectator. From the shell, use `SwitchMovementMode(Spectator, true)` as above.
  Teleporting a *walking* player without it makes the body snap back or fall through colliders that are not
  built yet, and logs "Move called on inactive controller".
- **Pose:** the position goes on the `PlayerControllerManager` transform and the yaw on its rotation. Yaw 0
  looks to +z (north), 90 to +x (east). Pitch goes through `LookController.SetPitch(deg)`, and positive looks down.
  Write the pose into the file name or the sheet: `s01_<what>_from<x>_<y>_<z>_look<dir>.png`.
- **Daylight:** freeze it (`Speed = 0`, `TimeOfDay = 12.5`), otherwise shots go dark during a tour. For a
  lighting-neutral look the V6a tours disabled `DayNightCycle` and called
  `Engine.Scripts.Render.VoxelLightingGlobals.Set(1f, UnityEngine.Color.white, 0.75f)`.
- **Fog** limits the view to about 200–300 blocks, so stand 20–60 blocks above the ground you want to show. Liquid
  fog comes from `UnderwaterFogFeature` (a URP renderer feature), not from RenderSettings.
- **Exit Play mode** restores every runtime change (HUD, time, player). Never recompile C# during Play mode.
- Keep each eval short (5 s main-thread limit), with one pose per eval.

## Capture commands (pipeline 1.0.0)

| Want | Command |
|---|---|
| Clean world shot, no HUD | `unity cmd capture game_view --source camera --width 1920 --height 1080 --output-path <path>` |
| What the Game window shows | `unity cmd capture game_view --output-path <path>` (source `screen`, the default) |
| Shot with the UI Toolkit HUD | in Play mode, eval `UnityEngine.ScreenCapture.CaptureScreenshot("<abs path>")`. For the inventory, `SendMessage("SetInventory", true)` on the UIDocument object |

- `--output-path` is absolute or relative to the project root. Keep it **outside `Assets/`** (use `Temp/shots/`)
  so no `.meta` is made and nothing is imported. Never write shots into `Assets/` or a tracked `Screenshots/`
  folder.
- `unity cmd screenshot` (which wrote to `Temp/pipeline-screenshots/`) and `capture_game_view` were 0.8.0 names.
  Pipeline 1.0.0 has neither.
- A Play session in an unfocused Editor can freeze (`Time.frameCount` stops) and return a stale frame.
  `editor.playmode start` turns Run In Background on, which fixes that. An older package needs the eval
  `UnityEngine.Application.runInBackground = true;` once after entering Play mode.

## Finding spots

The old Forest (216, 424) and Plains (4, 140, 562) spots come from the v1 generator and are stale. Find spots on
the current master:

- **Sample the biome map** in one eval, for example a 49 × 49 grid at stride 96 (under 5 s):
  `Engine.Scripts.World.VoxelWorld.Instance.TrySampleColumn(x, z, out var s)` gives the hard biome, the height and
  the climate values of a column.
- **World report:** the explicit report tests write tour lists, for example
  `unity cmd test run --mode editor --filter Engine.Tests.EditMode.WorldReportTests.RiverReport_FiveSeeds --include-explicit true`
  writes `Temp/world-report/rivers.txt`.
- **In-game console** (for the owner, or for checking a target name): **T** or **/** opens it. Commands: `help`,
  `clear`, `teleport x y z` (alias `tp`, `~` means relative), `setvoxel x y z std:Name`, `locate <target>` and
  `goto <target>` (nearest biome, river, cave mouth or highest peak; `help locate` lists the targets). Agents
  cannot type into it: neither simulated text nor `KeyDownEvent` reaches the UI Toolkit TextField. Set the pose by
  eval as above, or teleport with
  `new Player.PlayerCommands(UnityEngine.Object.FindFirstObjectByType<Player.PlayerManager>()).Teleport(new UnityEngine.Vector3(x, y, z))`.
- Spawn (0, 0) is under water with the shipped settings.

## Handing shots to the owner

- Put the PNGs in the coordinator notes folder of your task (for example `overnight-2026-11-29/<topic>/`), with a
  short `.md` table: file, pose, what it shows, and what the owner should judge.
- Say what is not in the picture and why (no flora yet, fog, time of day), so the owner does not judge a missing
  feature as a bug.
- A screenshot is evidence for the owner's review. It is not a sign-off.
