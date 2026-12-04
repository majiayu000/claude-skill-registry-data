---
name: opengame
description: Build, remix, validate, playtest, and publish playable 2D, 3D, and 9:16 browser games with OpenGame. Search for reusable 2D sprites and 3D models, or retrieve models from a local game. Preview existing game assets in Studio conversations, including models, animations, sprite atlases, maps and sounds. Set up the local OpenGame Studio and stdio MCP connection when missing. Repository development does not trigger game production.
---

# OpenGame

Turn a brief or built-in template into a verified, playable single-player browser game in the local OpenGame Studio, with headless playtesting, cover capture, trailers, and local or web publishing through the same workspace.

## Connect once

Discover the current host's OpenGame MCP tools first: **OpenDesign Kernel v2** (`opendesign_*`, such as `opendesign_discover`, `opendesign_project_read`, or `opendesign_project_write`, passing `studio="game"`), or legacy `openmotion_game_*` (`openmotion_game_get`, `openmotion_game_create`) on bare source checkouts without `OPENDESIGN_MCP_KERNEL=v2`. Preserve existing games, credentials, `MOTION_DATA_DIR`, and unrelated host settings. Do not reinstall a working connection.

If OpenGame is missing or disconnected, read the maintained [OpenGame setup guide](https://github.com/nexu-io/opengame/blob/main/docs/opengame-setup.md) and follow its local source-checkout and MCP instructions. Skip the guide's Skills CLI step when this `opengame` Skill is already installed from `nexu-io/opengame`.

Installing this Skill with Skills CLI installs instructions only. Complete the local source checkout, Studio build, MCP registration, and browser/media prerequisites in the setup guide before claiming production readiness. Use actual startup URLs and transport settings: the Studio UI route (`/game`) is not an MCP endpoint. This version provides local stdio MCP and authenticated local HTTP MCP at the Studio server's `/mcp` endpoint, not a hosted cloud MCP endpoint. Native tools must be discovered and verified against the intended workspace before claiming the host is connected. Report concrete blockers when host recovery is needed.

With OpenDesign Kernel v2 enabled (default in `openmotion setup` or with `OPENDESIGN_MCP_KERNEL=v2`), use the 15 `opendesign_*` tools and `opendesign://workflow/*` resources (with `studio="game"`). Bare source checkouts without `OPENDESIGN_MCP_KERNEL=v2` still expose legacy `openmotion_game_*` tools, the `openmotion-game` Skill, and `openmotion://workflow/*` URIs.

Installation alone does not request creating a game, editing a project, publishing, or paid media generation. If the user only asked to install or connect, finish setup, report the live Game Studio URL (`/game`), and wait. If they already supplied a game brief or template remix request, continue with it after setup.

## Continue with the matching workflow

Read the selected installed Skill, or its full MCP resource through `resources/read` (or `opendesign_catalog(kind="workflows", action="get", id="<domain>/<section>")` in Kernel v2). Resources remain available when only this entry Skill was installed; do not depend on sibling files in a standalone Skills CLI copy.

| User intent | Kernel v2 MCP resource (`opendesign_*`) | Legacy v1 Skill & URI (`openmotion_game_*`) |
| --- | --- | --- |
| Find or extract a model from an installed game or find 2D sprites, tiles, UI art and 3D models in the public catalog | `opendesign://workflow/game/sourcing` | `openmotion-game` / `openmotion://workflow/game/sourcing` |
| Show an existing game asset or link several files for the user to inspect in a Studio conversation | `opendesign://workflow/game/start` | `openmotion-game` / `openmotion://workflow/game/start` |
| Build, remix, re-style, validate, simulate, playtest, capture cover, export a playable ad or WeChat Mini Game, or publish a playable browser game | `opendesign://workflow/game/start` | `openmotion-game` / `openmotion://workflow/game/start` |
| Generate standalone game art, textures, sprites, 3D assets, BGM, SFX, or voice via configured BYOK providers or an OpenDesign account | `opendesign://workflow/media/start` | `openmotion-media` / `openmotion://workflow/media/start` |

Continue directly in that workflow, preserving the user's brief and existing decisions. These are instructions for the same Agent, not recursive tasks or a new intake. The selected workflow owns planning, 3C controls, asset generation, validation, playtesting, and delivery. Read its conditional references only as needed. Technical validation, automated playtesting, and human gameplay acceptance remain separate.
