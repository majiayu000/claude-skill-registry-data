# Motion contract: Gridline Takeover

These rules are fixed for this skill. Check every cut against them before rendering.

1. **One ease family.** Every arrival uses `cubic-bezier(.16,1,.3,1)` (expo); exits use the same curve. No bounce, no elastic, no linear moves except continuous loops (marquee, ambient drift).
2. **One scene transition.** Scenes change with a wipe (left-to-right wipe), 0.3-0.45 s, built into each scene's visibility keyframes. It is an overlap, never a gap: a scene is on stage from its own first frame (its elements still stagger in) and only exits after the next scene has started. Never give a scene a fade-in — two scenes fading past each other leaves blank frames at the cut.
3. **Nothing freezes at a cut.** The ambient layer and the progress line run for the whole film, so motion never stops at a seam.
4. **Durations.** Total 6-12 s, 3-5 scenes of 1.2-4 s.
5. **Staggers.** Elements inside a scene enter 0.08-0.3 s apart, top to bottom, reading order first.
6. **Type minimums.** Headlines at least 54 px, body lines at least 24 px on the 1280x720 stage. Never more than 12 words on screen at once.
7. **Safe area.** Keep text and key shapes 72 px inside every edge.
8. **Color.** `--accent` marks one thing per scene: the key word, the leading bar, the final number.
9. **Truth.** Numbers, names and claims come from the user's brief. Never invent metrics.

Ease family: expo · Transition: wipe · Family: one motion idea (6-12 s).
