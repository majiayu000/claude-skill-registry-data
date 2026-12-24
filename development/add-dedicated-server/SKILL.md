---
description: Set up a dedicated server for an Unreal C++ game - a Server build target, server-only code kept out of the client, Windows and Linux server builds and packaging - after verifying server support for the target.
argument-hint: "[platform, e.g. Linux]"
---

# Add a dedicated server

Request: `$ARGUMENTS`

1. Run `node "${ECU_ROOT}/scripts/ue-env.mjs"`. Read `${ECU_ROOT}/skills/unreal-standards/references/networking.md`.
2. **Check the engine first.** `engineBuild` in the output says `installed` or `source`.
   - Missing or unknown engine type — resolve the engine with `/ecu:doctor` before generating targets.
   - For a team installed build, verify server support for the selected platform with its build manifest or maintainer. Proceed only if confirmed.
   - **`installed` without verified server support:** the Epic Games Launcher engine can't build `Server` targets; Epic's dedicated server guide requires a source build. Stop and tell the user. Their options are to get the engine source from Epic's GitHub and build it, or to use a team installed build that was made with server support. Meanwhile they can still test multiplayer with the editor as a server (step 7).
   - **`source`:** carry on.
3. **Agree the setup** with the user:
   - the server platforms: Windows (`Win64`) and/or Linux. Building Linux servers on Windows needs Epic's Linux cross-compile toolchain, for the engine version, with `LINUX_MULTIARCH_ROOT` set;
   - the map the server starts on, and the port (Unreal's default is 7777);
   - whether the project also needs a `Client` target, so server-only code is left out of what players download.
4. **Add the target.** Copy the project's `Source/<Project>.Target.cs` to `Source/<Project>Server.Target.cs`, rename the class to `<Project>ServerTarget`, and set `Type = TargetType.Server;`. Keep everything else from the game target, so build settings stay the same. Add `Source/<Project>Client.Target.cs` the same way with `TargetType.Client`, if agreed. Never edit the engine's own targets.
5. **Keep server code out of the client:**
   - code only a server should have (admin tools, anti-cheat checks, backend credentials handling) goes inside `#if WITH_SERVER_CODE` or in a module with `"Type": "ServerOnly"` in the `.uproject` or `.uplugin`;
   - cosmetic code checks `GetNetMode() != NM_DedicatedServer`, because a dedicated server has no screen;
   - server credentials come from a server-side secret store or the server environment at startup, never from files in the project (see `online-services.md`).
6. **Build:**
   - `"<tools.build>" <Project>Server <Platform> Development -Project="<uproject>"`, with the platform `Win64` or `Linux`;
   - for a packaged server: `"<tools.runUat>" BuildCookRun -project="<uproject>" -server -noclient -serverplatform=<Platform> -build -cook -stage -pak -archive -archivedirectory="<folder>"`;
   - building in the editor's own session isn't possible: from inside the editor, hand these commands to the user, as the build skill says.
7. **Test:**
   - follow **Multiplayer evidence** in the networking guide. Keep editor results separate from packaged executable checks.
   - **with any engine:** in the editor, set Play In Editor's net mode to "Play As Client" with 2 or more players, which starts a dedicated server in the background. Or start one by hand: `"<tools.editor>" "<uproject>" <MapName> -server -log`, and join with `"<tools.editor>" "<uproject>" 127.0.0.1 -game -log`;
   - **with the server build:** run `<Project>Server` with `-log`, then join from the game;
   - check the server log for `LogNet` warnings, and that nothing cosmetic or UI-related runs on the server.
8. **Review** with `ecu:ue-cpp-reviewer`. Report: the targets added, the exact build and run commands for the user's shell, and what's next (hosting, matchmaking or a backend, if the user wants them).
