---
name: build-godot-game
description: "Design, build, test, and ship a video game in Godot 4 as a professional studio does, from an approved design and a playable prototype to tested exports."
argument-hint: "[a game idea; a feature, system, or milestone of the game here; or empty to continue its plan]"
disable-model-invocation: true
license: MIT
metadata:
  author: "Joseph Abbott III"
  version: "1.0.0"
---

# Build a Godot game

Requested: `$ARGUMENTS` (empty means continue the game in this repository from its plan).

This skill makes video games in Godot Engine the way a professional studio does. It starts from a
design the user approves, and proves that the core loop is fun with a rough prototype before it
builds any content. Then it builds the game in vertical slices: one feature at a time, each one
playable, tested, and tuned before the next starts. It measures performance on the weakest
hardware the game targets, and exports builds from the command line. This skill is the workflow;
`godot.md` holds the standards for the code, scenes, and files it writes. You design and build;
the user owns the game's creative vision and makes its business decisions.

Bold names are values from the "Project details" of the adopted rules:

- **Engine version**, **Godot command**, **Scripting languages**, **Platforms**,
  **Renderer and physics**, **Project layout**, **Autoloads**, **Design documents**,
  **Check commands**, **Lint configuration**, **Dependency policy**, **Test layout**,
  **Performance targets**, **Input**, **Save data**, **Accessibility**, **Localization**, and
  **Release** from `godot.md`;
- **Where text lives**, **Project name**, and **Names to spell exactly** from `writing.md`;
- **Git access**, **Done checks**, **Never commit**, **Scopes**, and
  **Changes that travel together** from `commits.md`;
- **CI** from `testing.md`, where it is adopted;
- the **Docs folder** and the **Decision log** from `roadmap-and-docs.md`, where it is adopted.

If the repository hasn't adopted `godot.md`, say so and stop, because every step builds on it.
In a new game, its values can still read `[FILL IN: …]`: step 2 fills them in from the approved
design. The design documents, code comments, in-game text in the source language, and the report
follow `writing.md`. Where `pair-programming.md` is adopted, work with the user as it describes.

## Ground rules

These hold for the whole run, and override anything a later step seems to allow:

- **The user owns the game.** The genre, story, characters, art and audio direction, target
  platforms, price and business model, and what to cut are the user's decisions. Propose each one
  with a reason, and build nothing that depends on it until the user approves.
- **Find the fun first.** Prove the core loop with a prototype made of placeholder shapes and
  sounds, and have people play it, before you build levels, art, or story on it. Content built on
  a loop that isn't fun gets thrown away.
- **Keep the game playable.** End every change with the game starting from its main scene, and
  each changed scene running on its own, with no errors in the output. A broken build stops
  everyone who plays or tests the game.
- **Make original work.** Design the game's own mechanics, names, characters, levels, art, and
  music. Use a genre's conventions freely, but never recreate a specific existing game, or copy its
  name, characters, art, music, or levels, even renamed. Use someone else's asset only under its
  license, and record it in the credits (step 6).
- **Ask before every decision that `godot.md` reserves for the user,** in its "Decisions that are
  the user's": among them the engine version, every addon, software development kit (SDK), and
  service, and anything that could lose players' saves.
- **Respect the players.** Add no mechanic meant to pressure or trick players into spending money
  or time, such as hidden costs or paid random rewards with undisclosed odds, and collect no
  player data without their consent.

## 1. Read the project, and set the scope

1. Run `git status`. If the tree has uncommitted changes you didn't make, leave them alone and
   tell the user, because work mixed into them can't be reviewed or reverted on its own.
2. Read the Project details of `godot.md`, and note each value that still reads `[FILL IN: …]`.
3. Look for `project.godot`. If there is none, this is a new game: check the tools (item 4), then
   go to step 2. If there is one, read:
   - `project.godot`: the `config/features` line in its `[application]` section, which names the
     engine version that last saved the project, such as `"4.8"`; the main scene
     (`run/main_scene`); the `[autoload]` and `[input]` sections; and the rendering, physics, and
     GDScript warning settings. Where they disagree with the Project details, tell the user.
   - `export_presets.cfg`, which lists the platforms the game exports to.
   - Any `.csproj` file (C# scripts), `.gdextension` file (native code), the `addons/` folder
     (third-party plugins), and the tests in the **Test layout**.
   - The **Design documents**, and the **Docs folder** and **Decision log** where
     `roadmap-and-docs.md` is adopted.
4. Check the tools. Run the **Godot command** with `--version`, whose output must match the
   **Engine version**; if the value isn't filled in, look for `godot`, `godot4`, the Flathub build
   (`flatpak run org.godotengine.Godot`), or a downloaded file such as
   `Godot_v4.8-stable_linux.x86_64`, and ask the user if you find none. A C# game
   needs the .NET build of the editor and SDK that `godot.md` names. Exports need the export
   templates for exactly the same version, installed from **Editor > Manage Export Templates**.
   Don't download or install any of these without asking.
5. If the project is on an older version than the newest in `godot.md`'s "Godot versions", read
   the rows from its version on. Upgrading is the user's decision.
6. Settle the scope from `$ARGUMENTS`:

   | Argument | What you do |
   | --- | --- |
   | A game idea, such as "a cozy fishing game for phones" | Design it (step 2), then build the prototype |
   | A feature or system, such as "wall jump" or "save system" | Spec it against the design, and build it as a slice (step 4) |
   | A milestone: `prototype`, `vertical slice`, `alpha`, `beta`, or `release candidate` | Build what the milestone still lacks, then evaluate its gate (step 2) |
   | `ship`, with or without platforms | Export and check the builds (step 7) |
   | Empty, in a game with a plan | Continue from the plan's first unticked line |
   | Empty, with no game yet | Ask for the idea |

Then tell the user in two or three sentences what you will build and in what order, and make a
task list whose last item is "Verify and report".

## 2. Design the game, and get it approved

A game design document (GDD) is a studio's shared description of a game: what the player does, why
it's fun, and what will and won't be built. For a new game, or one with no GDD, write one before
any code, and keep it short and current; a page that everyone reads beats fifty that nobody does.

First ask, in one message, only the questions whose answers change the design, each with a
proposed default the user can accept in a word:

- who plays, on which devices, and with which input: keyboard and mouse, gamepad, or touch;
- 2D or 3D, and the art style's constraints, such as pixel art or low-polygon models;
- how long a session lasts, and whether it is single player or multiplayer. Online multiplayer
  adds networking, servers, cheating, and matchmaking to every feature, so say what it costs;
- the team's size and the time available, which set how big the game can be;
- the business model and the stores it sells in.

Then propose the GDD:

1. **Pitch:** one or two sentences with the genre, the player fantasy (what the player gets to be
   or feel), and the hook that sets the game apart.
2. **Pillars:** three to five statements of what the game must feel like, such as "every jump is
   readable". Judge every feature, and every cut, against them.
3. **Core loop:** what the player does from second to second, minute to minute, and session to
   session, and what rewards each loop.
4. **Mechanics:** each action the player can take, its rules, and its tunable numbers, with
   starting values and units.
5. **Content:** the levels, enemies, items, and story beats, with counts, because the counts set
   the schedule.
6. **Art and audio direction,** described in words and with the game's own reference sheets.
7. **Technical plan:**
   - the Godot version, 2D or 3D, and each platform's target frame rate, minimum hardware, and
     budgets for memory, loading times, and download size;
   - the language: GDScript by default, because it is built into the engine, needs no extra SDK,
     and exports to every platform Godot supports. Propose C# only when the team knows it or needs
     a .NET library, because it needs the .NET build and SDK, can't export to the web, and exports
     to Android and iOS only experimentally. Use C++ through GDExtension only for a hot path a
     profiler found, or to bind a native library;
   - the renderer, from the table below, and the physics engine;
   - the resolution and stretch settings, the input devices, and what the game saves.
8. **Accessibility:** the commitments, starting from the baseline in `godot.md`.
9. **Scope:** the features as must, should, and could have, and the order to cut them in, decided
   now rather than in a crunch.
10. **Risks:** the riskiest assumptions, such as "steering a boat with a gamepad is fun", and how
    the prototype tests each one.

| Renderer | `rendering_method` | Use it for |
| --- | --- | --- |
| Forward+ | `forward_plus` | 3D on desktop computers, with the most lighting features |
| Mobile | `mobile` | 3D on phones and tablets, and simpler 3D on desktop computers |
| Compatibility | `gl_compatibility` | The web, old or low-end hardware, and 2D games that must run everywhere |

Plan the work as the industry's milestones, each ending at a gate the user confirms:

| Milestone | What it proves | Its gate |
| --- | --- | --- |
| Prototype | The core loop is fun | Players who haven't seen the game play it without help and want to keep going; each risk in the GDD has an answer |
| Vertical slice | The game can be built at final quality | One complete section at shipping quality, with every core system working together and the **Performance targets** met on the minimum hardware; its cost becomes the cost per level in the schedule |
| Alpha | The game is feature complete | Every feature playable from start to end, with placeholder content allowed; no new features after this gate |
| Beta | The game is content complete | All content in; the work left is fixing bugs, tuning, performance, and polish |
| Release candidate | The game is ready to ship | No known crash, blocker, or save corruption; targets met on every platform; store and platform requirements met; credits and licenses complete (step 7) |

Ask the user to approve the GDD or change it. Then:

1. **Save it.** Where `roadmap-and-docs.md` is adopted, put the GDD in the **Docs folder** and the
   milestones in its roadmap, as that rule describes, and record each design decision in the
   **Decision log**. Otherwise, save the GDD and a plan where the **Design documents** say, or
   `design/GDD.md` and `design/PLAN.md` while that value isn't filled in. Give the plan the date,
   what the user decided, and a checklist for each milestone: one line for each feature or piece
   of content, ticked when it passes its checks (step 5). A later run continues from the first
   unticked line.
2. **Fill in `godot.md`.** Propose a value for each of its Project details that the GDD settles
   and that still reads `[FILL IN: …]`: the **Engine version**, **Scripting languages**,
   **Platforms**, **Renderer and physics**, **Performance targets**, **Input**, **Save data**,
   **Accessibility**, **Localization**, and **Design documents**. Write them once the user
   approves, so every later run and every other agent uses the same values. The other values
   follow from the setup in step 3.

## 3. Set up the project

For a new game, create the project with the editor's Project Manager, choosing the Git option,
which writes `.gitignore` and `.gitattributes`. Without the editor's interface, write
`project.godot` yourself, with the settings below, and import it, with the **Godot command** in
place of `godot` in this and every later command:

```text
config_version=5

[application]

config/name="<Game title>"
```

```bash
godot --headless --path . --import
```

`--import` starts the editor without a window, imports every asset, fills the `.godot/` cache
folder, and quits. Then set up:

1. **Version control,** as "Version control" in `godot.md` describes, and ignore the folder that
   exports go to, as **Never commit** says. For large binary assets, Git Large File Storage (LFS)
   keeps the repository small, but it must be set up before the first commit of those files, and
   hosts limit LFS storage and bandwidth, so it is the user's decision.
2. **Project settings,** with **Advanced Settings** on in the Project Settings window:
   - the name, version (`application/config/version`), icon, and main scene;
   - the **Renderer and physics**;
   - the base viewport size, and the stretch mode and aspect: `canvas_items` and `expand` suit
     most games, and pixel art uses `viewport` mode, the scale mode `integer`, and the
     **Nearest** default texture filter for 2D, so pixels stay square and sharp;
   - **Physics > Common > Physics Interpolation** on;
   - the GDScript warnings that `godot.md` sets to **Error**, recorded in the
     **Lint configuration**;
   - the Input Map: one action for each thing the player means to do, bound to every device in
     the **Input**;
   - names for the physics layers, such as `player`, `enemies`, and `world`.
3. **Folders,** grouped by feature, so a scene's script and assets sit together, and recorded in
   the **Project layout**. For example:

   ```text
   project.godot
   export_presets.cfg
   design/              GDD.md, PLAN.md, CREDITS.md
   autoload/            global systems: settings.gd, save_game.gd, music.gd
   characters/player/   player.tscn, player.gd, movement_stats.gd, player.tres, sprites
   levels/level_01/
   ui/                  menus, the HUD, theme.tres
   common/              small scenes that many features use, such as hurtbox.tscn
   tests/               run_tests.tscn, run_tests.gd, and the *_test.gd suites
   addons/              third-party plugins only
   ```

4. **Tests:** use the framework the **Test layout** names. Without one, a runner needs no
   dependency, so propose this one rather than an addon, which the **Dependency policy** governs.
   Attach this script to the root `Node` of `res://tests/run_tests.tscn`. Run the tests as a scene,
   because a script run with `--script` compiles before the autoloads exist, so it can't name them.
   The runner needs Godot 4.5 or later for `Logger`, which it uses to fail a test that causes an
   error: a script error ends only the function it happens in, so without the count, a test that
   crashes would pass. A file that doesn't load fails, and the run goes on, so it always ends:

   ```gdscript
   extends Node
   ## Runs each test_*() method of every *_test.gd script in res://tests/.
   ## A test returns "" when it passes, or a message that says what went wrong. A test that
   ## causes an error, such as a script error, fails too. A suite that extends Node joins the
   ## tree, so its tests can add scenes and await physics frames.

   const SUITES_DIR := "res://tests/"

   var _errors := ErrorCounter.new()


   func _ready() -> void:
   	OS.add_logger(_errors)
   	var count := 0
   	var failures := 0
   	for file: String in DirAccess.get_files_at(SUITES_DIR):
   		if not file.ends_with("_test.gd"):
   			continue
   		var script := load(SUITES_DIR + file) as GDScript
   		if script == null or not script.can_instantiate():
   			failures += 1
   			printerr("FAIL %s: the script doesn't load" % file)
   			continue
   		var suite: Object = script.new()
   		var suite_node := suite as Node
   		if suite_node:
   			add_child(suite_node)
   		for method: Dictionary in suite.get_method_list():
   			var test_name: String = method["name"]
   			if not test_name.begins_with("test_"):
   				continue
   			count += 1
   			var errors_before := _errors.get_count()
   			var message: String = await suite.call(test_name)
   			if message.is_empty() and _errors.get_count() > errors_before:
   				message = "it caused the error above"
   			if not message.is_empty():
   				failures += 1
   				printerr("FAIL %s %s: %s" % [file, test_name, message])
   		if suite_node:
   			suite_node.queue_free()
   	OS.remove_logger(_errors)
   	print("%d tests, %d failed" % [count, failures])
   	get_tree().quit(1 if failures > 0 else 0)


   ## Counts the errors Godot reports. Godot can report errors from any thread.
   class ErrorCounter extends Logger:
   	var _count := 0
   	var _mutex := Mutex.new()


   	func _log_error(_function: String, _file: String, _line: int, _code: String,
   			_rationale: String, _editor_notify: bool, error_type: int,
   			_script_backtraces: Array[ScriptBacktrace]) -> void:
   		if error_type == ERROR_TYPE_WARNING:
   			return
   		_mutex.lock()
   		_count += 1
   		_mutex.unlock()


   	func get_count() -> int:
   		_mutex.lock()
   		var count := _count
   		_mutex.unlock()
   		return count
   ```

   A unit test, `res://tests/damage_rules_test.gd`:

   ```gdscript
   extends RefCounted
   ## Tests for DamageRules.


   func test_armor_never_reduces_damage_below_one() -> String:
   	var damage := DamageRules.apply_armor(5, 99)
   	return "" if damage == 1 else "expected 1, got %d" % damage
   ```

5. **Checks:** record the three commands in step 5 as the **Check commands**, and, where the
   **CI** value or the user asks for it, run them in continuous integration (CI) on every push.

Propose each Project details value that the setup settles, the **Godot command**,
**Project layout**, **Autoloads**, **Check commands**, **Lint configuration**, and
**Test layout**, and write them once the user approves. In an existing project, follow its layout
and conventions, and propose any reorganization as a change of its own.

## 4. Build one vertical slice at a time

Build each feature through to the end before you start the next, in the plan's order, and follow
`godot.md` in every script, scene, and resource:

1. **Spec it** from the GDD: what the player does and sees, its tunable numbers with starting
   values, and its edge cases. Think of two inputs at once, a pause in the middle, death during a
   transition, and a save and load in the middle of it. If the GDD doesn't say something a player
   would notice, ask.
2. **Graybox it:** build it from plain shapes and placeholder sounds, wired to real input, so it
   can be played before any art exists.
3. **Make it work, then test it:** unit tests for its rules, and a scene test for its behavior, in
   the **Test layout**.
4. **Tune the feel.** Put every number in an `@export` property or a resource, and tune it with
   the game running: the debugger's **Remote** scene tree edits the running game's properties.
   Add the techniques that fit the game:

   | Technique | What it does |
   | --- | --- |
   | Input buffering | Remembers a press made a few frames too early, such as a jump pressed shortly before landing |
   | Coyote time | Allows a jump for a moment after the character runs off a ledge |
   | Acceleration and friction | Makes movement start and stop over a few frames instead of instantly |
   | Hit stop | Freezes the action for a few frames on a hit, so the hit feels heavy |
   | Anticipation and follow-through | Animates a short windup before an action and a settle after it |
   | Feedback on every action | A sound, particles, a flash, or a camera shake, each with a setting that reduces or turns it off |
   | Camera smoothing and look-ahead | Moves the camera ahead of the player, toward where they are going |

   For example, a platformer's movement, with its numbers in a resource that designers tune in the
   Inspector, and with coyote time and a jump buffer:

   ```gdscript
   class_name MovementStats
   extends Resource
   ## How a character moves. Saved as a .tres file and tuned in the Inspector.

   ## Top running speed, in pixels per second.
   @export var run_speed: float = 220.0
   ## Change in speed, in pixels per second squared.
   @export var acceleration: float = 1800.0
   ## Upward speed at the start of a jump, in pixels per second.
   @export var jump_speed: float = 420.0
   ## Seconds after leaving a ledge during which a jump still works.
   @export_range(0.0, 0.3, 0.01) var coyote_time: float = 0.1
   ## Seconds before landing during which a jump press is remembered.
   @export_range(0.0, 0.3, 0.01) var jump_buffer_time: float = 0.12
   ```

   ```gdscript
   class_name Player
   extends CharacterBody2D
   ## The player character. Reads Input Map actions, never raw keys.

   signal jumped

   @export var stats: MovementStats

   var _coyote_left: float = 0.0
   var _jump_buffer_left: float = 0.0

   @onready var _sprite: AnimatedSprite2D = %Sprite


   func _physics_process(delta: float) -> void:
   	var direction := Input.get_axis("move_left", "move_right")
   	velocity.x = move_toward(velocity.x, direction * stats.run_speed, stats.acceleration * delta)

   	if is_on_floor():
   		_coyote_left = stats.coyote_time
   	else:
   		_coyote_left -= delta
   		velocity += get_gravity() * delta

   	if Input.is_action_just_pressed("jump"):
   		_jump_buffer_left = stats.jump_buffer_time
   	else:
   		_jump_buffer_left -= delta

   	if _jump_buffer_left > 0.0 and _coyote_left > 0.0:
   		velocity.y = -stats.jump_speed
   		_jump_buffer_left = 0.0
   		_coyote_left = 0.0
   		jumped.emit()

   	move_and_slide()
   	if direction != 0.0:
   		_sprite.flip_h = direction < 0.0
   ```

   And a scene test for it, `res://tests/player_test.gd`, which presses the action and waits for
   physics frames:

   ```gdscript
   extends Node
   ## Tests for the player scene.

   const PLAYER_SCENE := preload("res://characters/player/player.tscn")


   func test_jump_on_the_floor_moves_up() -> String:
   	var ground := StaticBody2D.new()
   	var ground_shape := CollisionShape2D.new()
   	ground_shape.shape = WorldBoundaryShape2D.new()
   	ground.add_child(ground_shape)
   	add_child(ground)
   	var player: Player = PLAYER_SCENE.instantiate()
   	player.position.y = -20.0
   	add_child(player)
   	for _frame: int in 20:
   		await get_tree().physics_frame
   	var landed := player.is_on_floor()
   	Input.action_press("jump")
   	await get_tree().physics_frame
   	Input.action_release("jump")
   	await get_tree().physics_frame
   	var rising := player.velocity.y < 0.0
   	ground.queue_free()
   	player.queue_free()
   	if not landed:
   		return "the player never landed"
   	return "" if rising else "expected the player to move up after a jump"
   ```

5. **Connect it** to the rest of the game: save data, settings, pause, button prompts, audio buses,
   translation keys, and the **Accessibility** options.
6. **Replace placeholders** with final art and audio once the user approves the slice's play.
7. **Playtest it** (step 5), and tick its line in the plan.

## 5. Test and measure

### Checks

Run the checks from the project's folder, in this order:

```bash
godot --headless --path . --import
```

```bash
godot --headless --path . --fixed-fps 60 tests/run_tests.tscn
```

```bash
godot --headless --path . --fixed-fps 60 --quit-after 600 2>&1 \
  | awk '/^(SCRIPT )?ERROR:/ { print; failed = 1 } END { exit failed }'
```

The first imports the assets, and registers the global class names that `class_name` declares,
which a fresh clone or a CI runner needs before anything else. The second runs the tests, and
exits with status 1 when one fails. The third runs the main scene for 600 frames and quits.
`--fixed-fps 60` turns off real-time synchronization, so each frame advances the game by exactly
1/60 of a second, and 600 frames are 10 seconds of play however fast the machine runs them; it
also makes the scene tests faster and the same on every run. A script error while the game runs
doesn't change Godot's exit status, so `awk` prints each line that starts with `ERROR:` (which
engine errors and `push_error()` print) or `SCRIPT ERROR:`, and exits with status 1 if there was
one. A test that awaits a signal that never comes keeps the run going forever, so give the CI job
a time limit. `--headless` skips drawing, so check what the game looks like in a normal run.

### Performance

Measure the **Performance targets** at each milestone's gate, and after any change that could
affect them, as `godot.md` describes: in an exported build, on each platform's minimum hardware,
at the busiest moment of play. Record each measurement in the plan, with the build, the hardware,
and the scene. If you can't reach the hardware, say so; never report a target as met from a
measurement in the editor.

### Playtests

Playtests are the test that matters most for a game. Watch people play without helping them, and
note where they get stuck, what they miss, and when they smile or stop; ask questions only
afterward. Each person can play the game for the first time only once, so test the first minutes
with new players. Record the build version, the platform, and the input device. Turn what you see
into tuning changes and bug reports, and bring design changes to the user.

### Bugs

Give every bug the build version, the platform, the steps to reproduce it, what was expected and
what happened, and a severity: crash or lost save, blocker, major, minor, or cosmetic. Fix crashes
and save corruption first, and give each fix a regression test, a test that fails without the fix.

## 6. Credits and licenses

- Record every asset you didn't make, with its source, author, license, and any attribution its
  license requires, in the credits that the **Design documents** name, and in the game's credits:
  art, fonts, music, sounds, addons, and code. Leave out any asset whose license is unclear, and
  tell the user.
- Show Godot's license notice, and its third-party components, as "Export and release" in
  `godot.md` describes.

## 7. Export and ship

- Export each platform with its preset from the **Platforms**, by the **Release** process.
  Create the output folder first:

  ```bash
  mkdir -p build/linux
  ```

  ```bash
  godot --headless --path . --export-release "Linux" build/linux/game.x86_64
  ```

  `--export-debug` makes a build with debugging on, for testers. `--export-pack` writes only a
  PCK or ZIP file of the game's data, for downloadable content, and `--export-patch` with
  `--patches` writes a pack with only what changed since the packs it names.
- Number every build in `application/config/version`, and tag each release in Git.
- Where the user wants CI, run the checks and each platform's export on every push, with the Godot
  binary and export templates pinned to the **Engine version** and checked against their
  published checksums. `/set-up-github` sets up the workflow's security where it is installed.

Each platform adds its own requirements, which take time to meet, so start them early:

| Platform | What it needs |
| --- | --- |
| Windows | A code-signing certificate, without which Windows SmartScreen warns players before the game runs |
| macOS | Signing and notarization by Apple to distribute outside the Mac App Store, or Gatekeeper blocks the game; macOS 11 or later from Godot 4.7 |
| Linux | Builds for x86_64 and arm64 where the game targets both, tested on Steam Deck if the game targets it |
| Web | The Compatibility renderer, GDScript only, and a check of the download size. With **Thread Support** on in the preset, the server must send the `Cross-Origin-Opener-Policy` and `Cross-Origin-Embedder-Policy` headers; without it, any static host works |
| Android | A release keystore, kept out of Git and backed up, since losing it can block updates; an Android App Bundle (AAB) for Google Play; the editor's Android SDK Manager sets up the SDKs from Godot 4.8 |
| iOS | Xcode on a Mac to build and sign, and an Apple Developer Program membership |
| Consoles | A developer account approved by Nintendo, Sony, or Microsoft, and a console port: W4 Games sells official middleware for Nintendo Switch, Xbox Series X\|S, and PlayStation 5, and Godot's [console support page](https://godotengine.org/consoles/) lists porting companies. In December 2026 that page said the Godot Foundation's donated console porting technology would roll out in 2027 |

Before the release candidate gate, check that:

- every build comes from a clean checkout of a tagged commit;
- the checks pass, and the **Performance targets** are met on each platform's minimum hardware;
- a save from the previous released version loads;
- no debug-only feature or cheat is reachable, with each one behind `OS.is_debug_build()`;
- the credits and licenses are complete (step 6);
- the user has the store pages, the age ratings (such as the International Age Rating Coalition's
  questionnaire, which many digital stores use), and a privacy policy where the game collects
  data. Godot writes a log under `user://logs/` on desktop computers, which players can attach to
  bug reports.

## 8. Commit only as the project allows

Follow the **Git access** level in `commits.md`, and leave the changes uncommitted unless the user
asked for a commit and that level allows it. Either way, end the report with copy-ready commit
messages, as `commits.md` describes, using the **Scopes**, in this order:

1. the GDD, the plan, and the filled-in values of `godot.md`;
2. the project's setup: settings, version control files, export presets, and the test runner;
3. one `feat` for each slice, with its scenes, scripts, resources, assets, tests, and their `.uid`
   and `.import` files in the same commit, because a commit without them breaks references on a
   fresh clone;
4. a `fix` for each bug, with its regression test;
5. an engine upgrade, which the user approved, as a `build` commit of its own, with every file
   the upgrade tool resaved.

Never commit `.godot/`, exported builds, credentials, or the **Never commit** paths.

## 9. Report

End with a summary that contains:

- **Game:** its title, the **Engine version**, the **Platforms**, and where the GDD and the plan
  are.
- **Built:** each slice or piece, with its line in the plan.
- **Not built yet:** the unticked lines, which `/build-godot-game` continues.
- **Checks:** each of the **Check commands**, with its real result; the **Performance targets**
  measured, with the hardware and the build; and each check you couldn't run, and why.
- **Playtests:** who played, what they found, and what changed.
- **Project details:** the values of `godot.md` you filled in, and those still missing.
- **Decisions waiting:** each question for the user, such as a design choice, an addon, a
  platform account, or an engine upgrade.
- **Commit messages:** in `text` blocks, as `commits.md` describes, with no attribution lines.
