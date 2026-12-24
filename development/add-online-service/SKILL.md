---
description: Add a platform online feature to an Unreal C++ game - sign-in, sessions, friends, presence, achievements, leaderboards, stats or cloud saves - for Steam, Epic Online Services, Xbox, PlayStation, Nintendo or mobile, through Unreal's Online Subsystem and behind the game's own subsystem.
argument-hint: "<feature> [service, e.g. Steam or EOS]"
---

# Add an online service feature

Request: `$ARGUMENTS`

Keep platform identity, sessions and platform-managed saves here. For a game-owned inventory or ledger, use `/ecu:add-backend-service` for that part and agree which system owns each value.

1. Find the project and engine (`node "${ECU_ROOT}/scripts/ue-env.mjs"`). Read `${ECU_ROOT}/skills/unreal-standards/references/online-services.md` in full.
2. **Check what's already there:**
   - the online plugins in the project's engine: list `<engineDir>/Engine/Plugins/Online` (console plugins live in the engine's `Platforms/` folders, when the user has them);
   - plugins already enabled in the `.uproject`;
   - `[OnlineSubsystem]` and service sections in `Config/*Engine.ini`;
   - existing online code (search for `IOnlineSubsystem`, `Online::GetSubsystem`, `UE::Online::GetServices`).

   Follow the existing framework. Steps 4–7 describe the Online Subsystem default for a new project. For an existing Online Services integration, verify its interfaces, modules, ID types and test provider against the installed engine first. Adapt those steps to that framework. Do not enable a second stack for the same feature.
3. **Ask before adding anything.** Each service is an outside dependency. Confirm with the user:
   - the service or services, per platform, and whether players on different platforms play together;
   - the app or product IDs. Use Steam's test app 480 until they have their own. Never ask for or write a trusted-server secret;
   - what the feature does on failure: offline, not signed in, cancelled.
4. **Tests first** (`ecu:ue-test-writer`). Test the game's subsystem with a fake behind an interface, or with the Null subsystem. Cover success and every failure path.
5. Write it, following `online-services.md`:
   - enable the plugin, and add `OnlineSubsystem` and `OnlineSubsystemUtils` to `Build.cs`;
   - settings go in `DefaultEngine.ini`, or the platform's own ini;
   - the game's own `UGameInstanceSubsystem` wraps the service, and nothing else calls it;
   - every call is asynchronous, every delegate is removed, and every failure tells the player something;
   - `FUniqueNetIdRepl` for IDs that go over the network;
   - console code only in `Platforms/<Name>/` folders.
6. Build (`${ECU_ROOT}/skills/build/SKILL.md`). Enabling a plugin and adding a subsystem need a full build and an editor restart: from a terminal, or a handoff inside the editor.
7. **Check it:**
   - run the tests in the editor;
   - in Play In Editor confirm the actual provider first. With Null configured, check the flow and the failure messages there;
   - Steam only starts in Standalone Game or a packaged build, with the Steam client running. Give the user the exact steps;
   - read the log for `LogOnline` warnings.
8. **Review** with `ecu:ue-cpp-reviewer`, and fix CRITICAL and HIGH findings. A trusted-server credential in the client, in config or in git is CRITICAL.
9. Report: the service and framework, the plugins and ini settings added, the tests, the steps for the user to test it for real, and anything they must set up on the platform's website (app ID, achievements, leaderboards).
