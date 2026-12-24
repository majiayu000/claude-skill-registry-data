---
name: gamedev-craft-concept
description: "Write a game's concept and design bible before building: pitch, audience, pillars, core loop, story, characters, world, look and sound, with concept art the owner picks. Use before scoping a prototype, when starting a new game or when a game has no agreed direction, story or art reference."
---

# Agree on the game before building it

A concept is the recommended first step for a new game. It gives every later decision something to serve, and it gives art, sound and code a shared target. Keep it short enough that the team rereads it. Write it, show it to the owner and change it with them. The owner decides; record each decision with its date.

**New game.** Start from the owner's idea, references and constraints: platform, input, session length, team, deadline and budget. Draft the overview first and confirm it before writing anything else. Make art only after the overview and the look page have a direction.

**Existing game.** Reconstruct the bible from the build, the code and any design notes. Mark what the game already does, what was planned and what contradicts the stated direction. Ask the owner about every conflict instead of resolving it yourself.

## Write the bible

Use one page per topic, so each can change on its own. Save the pages where the project keeps design documents, or ask where. Skip a page the game does not need.

- **Overview.** The game in one sentence. Who it is for, as two or three named groups with what each wants. Three pillars that every decision serves, phrased as rules a feature can pass or fail. The loop the player repeats, then a minute-by-minute walk through the first session. What people would tell a friend. What exists and what is needed. The three biggest risks, each with the cheapest test that could prove it wrong. Open questions, with the owner's answer once given. What was learned from which references, as techniques, never as borrowed content.
- **Story.** What the player is told, and what really happened. A spine of beats in which each beat changes or costs something. Scene by scene, what the player does, not only what they see, so information arrives through action. Each character's want, wound, voice in one line of dialogue and role in play. An ending that resolves the promise, if the game has one, and what continues after it.
- **World.** Give each place something that changes how it plays and a landmark that orients. If the game has opponents, give them families with clear roles, and let each major opponent teach one rule, then break it.
- **Look and sound.** The style described in plain visual terms, never by an artist's, studio's or game's name. Once the owner picks a style target image, add it beside the words, and reuse the words in every image prompt. A color law that reserves colors for meanings, such as danger and objectives. A lighting plan per area that reads as one arc across the game. Silhouettes that tell families apart before faces. A short list of checks every asset passes at play size. How the interface relates to the world. A sound and music concept, including where silence is used.
- **Systems.** A page for each system the game leans on, such as combat, rewards, co-op or the endgame. Say what it must feel like and what it must never do. Hand the details to the matching gamedev-craft specialist skill if it is installed.

## Make concept art

- Use only image tools and services the owner has approved. If none is available, write the briefs and prompts for the owner instead. Never install image software, download models or create accounts without asking. Ask before using a paid service or uploading the owner's material. State the number of takes and any cost before generating, then let the owner pick. On a local GPU, queue takes and run one job at a time after freeing memory held by other GPU programs. A good measurement or a model's preference never stands in for the owner's choice.
- Fix the style target first. Then paint the scenes that carry the most risk, such as the hub, the first area, a major opponent and one interface screen.
- For each character, make a sheet with front, side and back views in a neutral pose under flat, even light. Dramatic light and glow in a reference get baked into textures and sprites made from it. Keep the expressive key art separate.
- Keep a record beside every image: source, tool, model and version, prompt, seed, license, parents, who picked it and why, and a hash. Keep earlier versions. Generate any asset list or credits from these records.
- Read any text inside generated images. Image models invent names and words; the bible wins.
- Concept art is reference. Ship it only when its license and the owner allow it. Keep everything original: never imitate an existing game's names, characters, art, logos or music.

## Hand off and keep it alive

Choose the first playable slice from the overview, using gamedev-craft-vertical-slice if installed. Turn the look page into asset and performance budgets. Compare each finished asset with its reference, side by side at play size. Update the bible when the game changes, and date each change.

## Check

Ask a fresh agent, or a person the owner chooses, who has not seen the bible to state the game, the loop and the pillars after reading the overview. Test every planned feature against a pillar and cut or rethink the ones that serve none. Confirm every image has a complete record. Return the bible's outline, the decisions taken, the owner's open questions and anything still undecided. In planning mode, return the bible in the reply, leave files untouched and generate no images.
