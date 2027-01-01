---
name: minecraft-shorts
description: Write ~30-60 s Minecraft short scripts (narration EN + ID, fact check, in-game test list, footage prep) with five formats including explainers and mod reviews - "What happens if...?" rule-collision test, Formula C "How you built X" evolution ladder (ends "Congratulations, you have built a ___"), and the "How to stop X" defense cascade. Script-only by default (the user records and voices); optional in-game mode where Claude records the footage itself (bot + ServerReplay + Flashback). Use when the user asks for a Minecraft short/idea/script, "formula minecraft", "what happens if minecraft", "formula trident", "formula C minecraft", "how you invented minecraft", "minecraft ladder", "how to stop X minecraft", or asks Claude to make the in-game footage ("mode in-game", "render pakai flashback").
---

# Minecraft shorts

## Pick the formula and the mode
| Formula | When | File |
|---|---|---|
| **What-if** (rule-collision test) | one surprising game behaviour you can test in an hour | `references/formula-what-if.md` |
| **Ladder** (Formula C "How you built X") | a known build that can be shown growing in 4-6 stages | `references/formula-ladder.md` |
| **Stop-X** (defense cascade, a ladder variant) | a real-world threat, each fix causes the next problem, the threat ends up helping | `references/formula-stop-x.md` |
| **Explainer** | show one mechanic step by step | `references/formula-explainer.md` |
| **Mod review** | compare a mod to vanilla or test a rule collision | `references/formula-mod-review.md` |

If unsure, offer one idea of each. For an explainer or mod review, use the selected format’s checklist in the review step.

| Mode | Who makes the picture | Camera | Output |
|---|---|---|---|
| **Script-only** (default) | the user records in-game | Replay Mod (Java) camera paths | `SCRIPT.md` |
| **In-game** (only when asked) | Claude: bot take → Flashback render | `references/camera-ingame.md` | draft + final mp4, see `references/mode-ingame.md` |

The picture rules in each formula file (literal picture per word, one set that grows, top-down + arrow) hold in both modes.

## Visual clarity for tutorials and builds
For every explainer and any build that teaches a mechanism, read [Visual storytelling](references/visual-storytelling.md) before planning shots and again at review. Pair every narrated action with visible evidence. Check the sequence muted, from the first failure through the verified result.
Use the project’s language-to-skin mapping when provided. Export separate picture passes when the skin differs by language.

## Pace (one table; formula files and the critic use these numbers)
| Formula | Words/s | 30-40 s version | 55-65 s version | Cuts |
|---|---|---|---|---|
| What-if | ~4.0 | 115-130 words | - | < 1 s in the first 3 s, then on each line |
| Ladder | ~3.2 | 95-120 words, 4-5 rungs | 160-200 words, 6-7 rungs | on each rung (failure shot + build shot) |
| Stop-X | ~4.1 | 130-160 words | 230-280 words | every clause, ~1.9 s average |

## Workflow
1. **Gold loop:** `python ~/.claude/skills/minecraft-shorts/scripts/gold_check.py due` (from your project folder), then read `gold/LESSONS.md` + `gold/ANTI.md` (skip if `gold/` is empty or missing).
2. **Idea:** agent `mc-idea-scout` (novelty check + idea gate, ranked list). The user picks one.
3. **Fact check:** every game claim ([T] lines, rung rules, numbers) is asked to Google Gemini (gemini.google.com in
   the browser): one question per claim, naming edition + version ("Minecraft Java 1.21.4: ..."). Write each answer to
   `FACTS.md` (claim · Gemini answer · source it names · version). If Gemini is unsure or the answer conflicts with the
   Minecraft Wiki, mark the line [T] with a fallback line. The in-game test still decides: a result you haven't seen
   is never final.
4. **Script:** `SCRIPT.md` from `templates/SCRIPT.md`. EN first, then ID per beat.
5. **Critic:** agent `mc-script-critic` (rubric `references/critic.md`). Fix and re-run until it passes, max 3 rounds,
   then show the user what is left. The user's edits win.
6. **Length check:** `python scripts/syllables.py SCRIPT.md --wps <pace>`.
7. Script-only: hand over. In-game: continue at S3 of `references/mode-ingame.md`.

## Script-only scope (user decision 2026-11-12)
The user records the footage and does the voice-over by hand. Claude delivers ONE `SCRIPT.md` per short (template:
`templates/SCRIPT.md`): full narration EN + ID on top, narration table, test table with fallback lines, footage prep.
No voice generation, captions or render steps unless the user asks for them. Info is straight to the point; the
script itself keeps curiosity going (every fix → a new "But/Except", false reliefs, numbers answered one line later,
a running gag).

## Two languages: every short in English AND Indonesian (user decision 2026-11-12)
- **When both versions use the same skin and visuals, share one picture edit.** Record and cut once, timed to the EN VO, then fit the ID VO to the same beats.
- Keep ID at **≤ ~1.3× the EN syllables per beat** (`scripts/syllables.py`), then read both aloud.
- ID register: casual gamer Indonesian (kamu, nggak, bikin, ngejar). Keep the community's English game terms
  (spawning floor, mob farm, XP, creeper, villager); don't translate them.
- **No words in the picture.** On-screen overlays are numbers/icons only (block counters, hearts), so one edit works
  for both. Chat/death messages are the game's own text, and they stay as recorded.
- Each language gets its own title (EN title + ID title written together).
- If a joke only works in one language, find an equal one for the other (same beat length), don't translate it word for word.

## Shared rules (every formula)
- **Voice:** every script (EN + ID) passes `~/.claude/skills/minecraft-story/VOICE.md`: delivery may be borrowed from
  reference channels, topic/premise/payoff/punchlines stay ours; max one of each AI trick; ID written fresh, not translated.
- **No slop:** every line gives the viewer something new: a mechanic, a number or a result. Cut what every player
  already knows ("creepers explode"), a line that repeats an earlier one, size words without the number ("super
  strong", "tons of"), and hype with no fact behind it. VOICE.md asides stay short and never replace a fact.
- **Test in-game before the script is final.** Note edition + version. Never script a result you haven't seen.
- **Novelty:** a topic already done is allowed only with our own angle, twist and payoff; the same premise with the
  same twist/payoff is dropped.
- **Anti-template:** read `~/.claude/skills/minecraft-story/SERIES_LOG.md`; situation + outcome and the hook/closing
  sentence frame must differ from the last 3 shorts of the same format; append a row when the script is locked.
- Every line's picture lands on its word; two identical skins when two players are needed.
- Narration flows with no pauses.
- Edit notes only if asked: recorded SFX only, one intrigue music bed (license checked), final named by the title.
  Captions (green-screen clip, `captions` skill) only when the user asks or in in-game mode.
- Ideas and scripts live in your project's `stories/minecraft-what-if/`, `stories/minecraft-ladder/` and
  `stories/minecraft-stop-x/`.

## Gold loop (learn from the channel)
When the user says a short is uploaded: `python ~/.claude/skills/minecraft-shorts/scripts/gold_check.py register <slug> <url> <date> minecraft-shorts`.
7 days later: `gold_check.py ingest <channel Shorts table>` (vidIQ channel_analytics or a free Studio CSV export).
GOLD → ≤ 3 lines in `gold/LESSONS.md`, ANTI → 1 line in `gold/ANTI.md` (create them if missing). The registry is
`./gold/published.json` of the project you run it from (or `$GOLD_REGISTRY`).

## Agents (copy `agents/*.md` to `~/.claude/agents/`, then start a new session)
| Agent | Step | Job |
|---|---|---|
| `mc-idea-scout` | 2 | idea candidates, novelty check on YouTube, idea gate, ranked list |
| `mc-script-critic` | 5 | scores SCRIPT.md against `references/critic.md`, returns the 3 best fixes |
