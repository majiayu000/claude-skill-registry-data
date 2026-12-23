---
disable-model-invocation: true
name: terminal-text-effects
description: >-
  Animated terminal text with TerminalTextEffects (TTE 0.15, Python library + `tte` CLI):
  beams, decrypt, matrix rain, burn, slide, synthgrid, fireworks, VHS glitch and 30 more effects.
  Use for splash screens, animated ASCII-art banners/logos, startup intros, "hacker" reveals,
  animated slogans/quotes, animated prompts, or any request for eye-candy / animated text in a
  Python CLI or shell script. Pairs with the rich-click skill for full CLI apps.
---

# TerminalTextEffects (TTE): animated terminal text

Version: **terminaltexteffects 0.15.x** (latest on PyPI, pin `<0.16`). Pure Python, no dependencies.
Run everything with **uv**: put the `# /// script` block at the top and run `uv run app.py`.

**This file has everything you need. Copy code from it as-is.** Every snippet here has been run and works.

**START HERE: building a CLI app (several commands, posters, slogans, shows)?** Don't assemble it from the recipes below.
Copy **Recipe 3 of the rich-click skill** as one whole file. It already contains all imports, `animate` + `fullscreen` + `play`,
the 8 poster templates, 10 `fx_*` effects, palettes and a tested command layout. Print it with:
`sed -n '/^## Recipe 3:/,/^## Rich styling/p' ~/.agents/skills/rich-click/SKILL.md`
Then come back here only to pick extra effects (Recipe 5), palettes (Colors section) or template knobs (Recipe 4).

**Single script / one splash screen:** copy Recipe 3b (`fullscreen` + `play`), Recipe 4 (8 poster templates), the Recipe 5 `fx_*`
functions you want, and one palette. After that you only write **text**. Never draw ASCII boxes, banners or logos yourself.

## The 6 rules (break one and it crashes or looks wrong)

1. **Colors are `Color("rrggbb")` objects, never plain strings.**
   `(Color("ff00ff"), Color("00ffff"))` ✅  `("ff00ff", "00ffff")` ❌ → `AttributeError: 'str' object has no attribute 'rgb_ints'`.
   A tuple with one color needs a trailing comma: `(Color("ff00ff"),)`. Settings named `*_color` (singular) take one `Color`, not a tuple.
2. **Import each effect from its own module:** `from terminaltexteffects.effects.effect_beams import Beams`.
   The module is always `effect_` + the lowercase name (`effect_middleout` → `MiddleOut`, `effect_errorcorrect` → `ErrorCorrect`).
3. **Set config *before* playing**, through `effect.effect_config.<name>` and `effect.terminal_config.<name>`.
4. **Play with this 3-line loop** (it hides the cursor and restores it afterwards):
   ```python
   with effect.terminal_output() as terminal:
       for frame in effect:
           terminal.print(frame)
   ```
   In real apps use the `animate()` helper (recipe 3), which wraps this loop.
5. **Only animate when stdout is a terminal.** When piped (`app | less`, CI logs) TTE dumps thousands of escape-code frames. `animate()` handles it.
6. **Same hex, two worlds.** One color, written two ways:

   | Where | How |
   |-------|-----|
   | TTE (`*_stops`, `*_color`, palettes) | `Color("cc0000")`, no `#` |
   | Rich markup | `"[bold #cc0000]text[/]"` |
   | Rich `style=` / `border_style=` | `"bold #cc0000"` |
   | rich-click `header_text` etc. | `"[#cc0000]text[/]"` |

## Recipe 1: the 6-line wow

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["terminaltexteffects>=0.15,<0.16"]
# ///
from terminaltexteffects.effects.effect_beams import Beams

effect = Beams("Hello from TerminalTextEffects!")
with effect.terminal_output() as terminal:
    for frame in effect:
        terminal.print(frame)
```

Run: `uv run hello.py`. To try another effect, change only the import line and the class name.

## Recipe 2: big ASCII-art banner + gradient (the classic app splash)

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["terminaltexteffects>=0.15,<0.16", "pyfiglet>=1.0"]
# ///
import pyfiglet
from terminaltexteffects import Color
from terminaltexteffects.effects.effect_beams import Beams

banner = pyfiglet.figlet_format("MYAPP", font="ansi_shadow").rstrip()

effect = Beams(banner)
effect.effect_config.final_gradient_stops = (Color("00d1ff"), Color("8a2be2"), Color("ff1493"))
with effect.terminal_output() as terminal:
    for frame in effect:
        terminal.print(frame)
```

Always `.rstrip()` figlet output, otherwise you get blank lines under the banner.
**pyfiglet wraps at 80 columns by default**, so a long word breaks into two rows (`PROPAGAND` / `A`).
For any word longer than 8 letters, or any text you don't control, use `figlet(text, size)` from Recipe 4. It picks the biggest font that fits the terminal.
`ansi_shadow` is about 9 columns per letter, so keep banner words to **≤ 8 letters** (80-column terminal) or use a smaller font.

| font             | look                                              | width/letter |
|------------------|---------------------------------------------------|--------------|
| `ansi_shadow`    | thick block letters with a shadow (**best default**) | ~9 |
| `ansi_regular`   | thick block letters, no shadow                    | ~9 |
| `doom`, `big`    | large classic ASCII                               | ~8 |
| `slant`          | classic slanted ASCII                             | ~7 |
| `future`         | thin, clean box-drawing (`┏━┓`), 3 lines tall     | ~4 |
| `calvin_s`       | double-line box-drawing (`╔═╗`), 3 lines tall     | ~4 |
| `small`          | compact, fits narrow terminals                    | ~5 |

### Arbitrary symbols (卐 swastika, ☮, ⚛, ☯, any glyph): block pixel art + per-char color

**Do not** route a symbol through `pyfiglet.figlet_format()`. No font covers CJK/symbols,
and pyfiglet will mangle your `#`/space grid into `_│╹` letter shapes. Instead:

1. **Draw the symbol as block pixel art** — `█` (full cell), `▄`/`▀` (half cells for
crisp diagonals), and a background marker (`░` or space) for empty cells. This is the
finished product; just embed the string. No font dependency, no scaling, no mangling.
2. **Render per-char with color** — filled cells get your theme color; background cells
become a **real space** so the terminal background shows through. A visible `░` dot
pattern kills the shape's contrast; a true space is the only "transparent" cell.

The color step is what makes it read as a solid shape. Without it, filled blocks are
just default-foreground (black-ish) and the background dots show — the symbol looks
broken. With it, you get a clean colored glyph on your terminal background.

```python
from rich.text import Text
from rich.align import Align
from rich.console import Console

console = Console()
ACCENT = "#d40000"   # your theme color

def paint(art: str):
    """Filled cells → ACCENT, ░ background → transparent space. Center the result."""
    t = Text(no_wrap=True)
    for ch in art:
        if ch == "\n":
            t.append(ch)
        elif ch == "░":
            t.append(" ")                       # transparent: shows terminal background
        else:
            t.append(ch, style=f"bold {ACCENT}")
    return Align.center(t)

console.print(paint(SWASTIKA))
```

Notes:
- `█` = full cell, `▄` = bottom half, `▀` = top half, `░` = empty/background.
- Rich **auto-disables color when stdout is piped** (not a TTY) — in an interactive
terminal you get the color; in a pipe you get the plain shape. Set
`Console(force_terminal=True)` to force color everywhere if needed.
- Keep the symbol inside the terminal width; pick a pre-drawn variant that fits
rather than scaling at runtime.

#### 卐 (U+5350) — detailed half-block version (17 rows, crisp diagonals)

```python
SWASTIKA = """░░░░░░░░░░░░░░░▄▀▄░░░░░░░░░░░░░░░
░░░░░░░░░░░░░▄▀░░░▀▄░░░░░░░░░░░░░
░░░░░░░░░░░▄▀░░░░▄▀█░░░░░░░░░░░░░
░░░░░░░░░▄▀░░░░▄▀░▄▀░▄▀▄░░░░░░░░░
░░░░░░░▄▀░░░░▄▀░▄▀░▄▀░░░▀▄░░░░░░░
░░░░░░░█▀▄░░░░▀█░▄▀░░░░░░░▀▄░░░░░
░░░▄▀▄░▀▄░▀▄░░░░▀░░░░▄█▄░░░░▀▄░░░
░▄▀░░░▀▄░▀▄░▀▄░░░░░▄▀░█░▀▄░░░░▀▄░
░█▀▄░░░░▀▄░█▀░░░░░░░▀█░▀▄░▀▄░▄▀█░
░▀▄░▀▄░░░░▀░░░░▄█▄░░░░▀▄░▀▄░█░▄▀░
░░░▀▄░▀▄░░░░░▄▀░█░▀▄░░░░▀▄░▀█▀░░░
░░░░░▀▄░▀▄░▄▀░▄▀░█▀░░░░▄▀█░░░░░░░
░░░░░░░▀▄░█░▄▀░▄▀░░░░▄▀░▄▀░░░░░░░
░░░░░░░░░▀█▀░▄▀░░░░▄▀░▄▀░░░░░░░░░
░░░░░░░░░░░░░█▀▄░▄▀░▄▀░░░░░░░░░░░
░░░░░░░░░░░░░▀▄░█░▄▀░░░░░░░░░░░░░
░░░░░░░░░░░░░░░▀█▀░░░░░░░░░░░░░░░""".strip("\n")
```

#### 卐 — simple 5×5 square version (blocky, compact)

```python
SWASTIKA_5X5 = """..##.
#.#..
#####
..#.#
.##..""".strip("\n")
# render:  █ → block, . → space   (or feed through paint() after replacing . with ░)
```

The same `paint()` works for any symbol: draw it as a `█▄▀░` grid, and the filled
cells come out in your theme color with a transparent background.

## Recipe 3: the `animate()` helper (put this in every real app)

```python
import sys


def animate(effect) -> None:
    """Play a TTE effect. Plain print if piped. Ctrl-C skips to the end."""
    if not sys.stdout.isatty():
        print(effect.input_data)
        return
    try:
        with effect.terminal_output() as terminal:
            for frame in effect:
                terminal.print(frame)
    except KeyboardInterrupt:
        print(effect.input_data)
```

Chain several effects by calling `animate()` again. Each one prints below the previous one:
```python
animate(fx_beams(banner, SYNTHWAVE))           # fx_* functions: see the cookbook below
animate(fx_decrypt("ACCESS GRANTED", MATRIX))
```

## Recipe 3b: FULLSCREEN mode (alternate screen, like vim/htop): use this for shows, rallies, slideshows, demos

Normal `animate()` prints inline, so small text looks small. Fullscreen takes over the whole terminal, centers every
effect on a cleared screen, and gives back the old terminal contents when it exits. **This is the most impressive way
to show slogans, posters, intros and title cards.** Copy all three functions:

```python
import sys
import time
from contextlib import contextmanager


@contextmanager
def fullscreen():
    """Alternate screen: app takes the whole terminal, old output comes back after."""
    if not sys.stdout.isatty():
        yield
        return
    sys.stdout.write("\x1b[?1049h\x1b[?25l")  # enter alt screen, hide cursor
    try:
        yield
    finally:
        sys.stdout.write("\x1b[?25h\x1b[?1049l")  # show cursor, leave alt screen
        sys.stdout.flush()


def play(effect) -> None:
    """Play one effect centered on a cleared full screen."""
    if not sys.stdout.isatty():
        print(effect.input_data)
        return
    sys.stdout.write("\x1b[2J\x1b[H")  # clear screen, cursor top-left
    effect.terminal_config.canvas_width = 0   # 0 = whole terminal
    effect.terminal_config.canvas_height = 0
    effect.terminal_config.anchor_canvas = "c"
    effect.terminal_config.anchor_text = "c"
    with effect.terminal_output(end_symbol="") as terminal:
        for frame in effect:
            terminal.print(frame)
```

Use it with the poster templates from Recipe 4. Each `play()` is one "slide"; `time.sleep()` holds it on screen:
```python
SHOW = [  # (poster text, effect, palette): only the TEXT changes from app to app
    (title_card("UNITE", "ONE TERMINAL. ONE PEOPLE."), fx_beams, RED_GOLD),
    (decree("DECREE No. 7", ["TABS ARE HEREBY ABOLISHED", "SPACES SHALL NUMBER FOUR"], footer="★ MINISTRY OF STYLE ★"), fx_print, GOLD),
    (emblem("WORK HARDER", "gear", "THE BUILD MUST GROW"), fx_burn, FIRE),
    (stat("400%", "QUOTA MET", "Glory to the release team"), fx_decrypt, RED_GOLD),
]
try:
    with fullscreen():
        for art, fx, palette in SHOW:
            play(fx(art, palette))
            time.sleep(2)
except KeyboardInterrupt:
    pass
```
- In a click app, `--no-anim` should skip the `with fullscreen()` block and just `print(art)` for each slide.
- Do not print with Rich inside `fullscreen()`. Print any Rich summary after the `with` block.

## Recipe 4: 8 POSTER TEMPLATES. Fill in text; never draw boxes or letters yourself

**Do not draw ASCII art, boxes or banners by hand.** Paste this whole block and call a template with your text.
pyfiglet draws the big letters, Rich draws the boxes (always straight), and every template shrinks its fonts to fit the
terminal. Each template returns a plain string, so any `fx_*` effect can animate it.
Dependencies: `"terminaltexteffects>=0.15,<0.16", "pyfiglet>=1.0", "rich>=13"`.

```python
import io
import shutil
import textwrap

import pyfiglet
from rich import box as rbox
from rich.align import Align
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

# ---------------------------------------------------------------- building blocks (don't edit)
SIZES = {  # each size tries its fonts biggest-first until one fits
    "huge": ["ansi_shadow", "ansi_regular", "doom", "standard", "small"],
    "big": ["doom", "standard", "small"],
    "medium": ["standard", "small"],
    "small": ["small", "future"],
    "thin": ["future", "calvin_s"],
}


def max_width() -> int:
    return min(shutil.get_terminal_size().columns - 6, 110)


def _block(art: str) -> str:
    """Drop empty rows and pad every row to the same width, so centering keeps the letters aligned."""
    rows = [r.rstrip() for r in art.splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return "\n".join(r.ljust(w) for r in rows)


def figlet(text: str, size: str = "huge", width: int | None = None) -> str:
    """Big letters that always fit: shrinks the font, then one word per line, then plain text."""
    width = width or max_width()
    for font in SIZES[size]:
        art = _block(pyfiglet.figlet_format(text, font=font, width=10_000))
        if len(art.splitlines()[0]) <= width:
            return art
    words = [_block(pyfiglet.figlet_format(w, font=SIZES[size][-1], width=10_000)) for w in text.split()]
    if all(len(w.splitlines()[0]) <= width for w in words):
        return "\n".join(words)
    return text.upper()


def render(*parts, box: str | None = None, title: str = "", subtitle: str = "", pad: tuple = (1, 4)) -> str:
    """Stack parts centered, optionally inside a box, and return PLAIN TEXT (no colors) for TTE."""
    def center(p):
        if not isinstance(p, str):
            return Align.center(p)                      # tables/grids: center the whole thing
        if "\n" in p:
            return Align.center(Text(p, no_wrap=True))  # figlet/emblem: center the block, keep rows aligned
        return Text(p, justify="center", no_wrap=True)  # one line of text
    body = Group(*[center(p) for p in parts])
    frame = getattr(rbox, box) if box else INVISIBLE
    body = Panel(body, box=frame, title=title or None, subtitle=subtitle or None,
                 padding=pad if box else 0, expand=False)
    console = Console(width=max_width() + 4, file=io.StringIO(), color_system=None)
    console.print(body)
    text = textwrap.dedent(console.file.getvalue())
    return "\n".join(line.rstrip() for line in text.splitlines()).strip("\n")


INVISIBLE = rbox.Box("    \n" * 8)  # a box made of spaces: same centering, no visible frame


EMBLEMS = {  # pre-drawn, safe widths. Use the name, never draw your own.
    "star": "     .\n    / \\\n___/   \\___\n'.       .'\n  >     <\n /   .   \\\n/__.' '.__\\",
    "sun": "   \\  |  /\n '. \\ | / .'\n--=( O )=--\n .' / | \\ '.\n   /  |  \\",
    "crown": " .  /\\  /\\  .\n |\\/  \\/  \\/|\n |  o  o  o |\n |__________|",
    "skull": "  .-----.\n /  _ _  \\\n|  (o|o)  |\n \\   ^   /\n  |=====|\n  '-----'",
    "rocket": "    /\\\n   /  \\\n  | () |\n  |    |\n /|    |\\\n/_|_/\\_|_\\\n   /||\\",
    "gear": "   _ __ _\n  / \\  / \\\n |  .--.  |\n-| ( () ) |-\n |  '--'  |\n  \\_/  \\_/",
    "shield": " _________\n|    |    |\n|  * | *  |\n|----+----|\n|  * | *  |\n \\   |   /\n  '-.|.-'",
}


# ---------------------------------------------------------------- the 8 templates (fill in text, tweak knobs)
def title_card(word, tagline="", size="huge", box=None):
    """1. One giant word + a tagline. The classic splash."""
    return render(figlet(word, size), "", tagline, box=box)


def decree(title, lines, footer="", box="DOUBLE", heading="small"):
    """2. Official document: heading in figlet, body lines, footer on the bottom border."""
    head = figlet(title, heading) if heading else title.upper()
    return render(head, "", *lines, box=box, subtitle=footer)


def emblem(word, symbol="star", tagline="", size="big", side="left"):
    """3. Pre-drawn emblem next to a big word."""
    art = figlet(word, size, max_width() - 22)
    grid = Table.grid(padding=(0, 4))
    cells = [Text(EMBLEMS[symbol], no_wrap=True), Text(art, no_wrap=True)]
    grid.add_row(*(cells if side == "left" else cells[::-1]))
    return render(grid, "", tagline) if tagline else render(grid)


def stack(words, sizes=("huge", "small"), box=None):
    """4. Poster stack: words on separate lines, sizes cycle (e.g. big / small / big)."""
    parts = []
    for i, w in enumerate(words):
        parts += [figlet(w, sizes[i % len(sizes)]), ""]
    return render(*parts[:-1], box=box)


def headline(masthead, head, subline="", dateline="", rule="═"):
    """5. Newspaper front page: thin masthead, rule, giant headline, subline."""
    big = figlet(head, "big")
    width = max(len(l) for l in big.splitlines())
    line = rule * width
    return render(figlet(masthead, "thin"), dateline, line, big, line, subline)


def stat(number, label, caption="", box="HEAVY"):
    """6. One huge number + what it means (5-year plan results, scores, counters)."""
    return render(figlet(str(number), "huge"), "", figlet(label, "small"), "", caption, box=box)


def quote(text, author="", box="ROUNDED"):
    """7. A quotation with attribution."""
    return render(f"“ {text} ”", "", f"— {author}" if author else "", box=box, pad=(1, 6))


def notice(level, text, box="HEAVY", details=()):
    """8. Public notice / warning sign: big level word, the message, optional small print."""
    return render(figlet(level, "big"), "", text.upper(), *(["", *details] if details else []), box=box)
```

### The 8 templates

| # | call | looks like | good for |
|---|------|-----------|----------|
| 1 | `title_card("UNITE", "ONE TERMINAL. ONE PEOPLE.")` | giant word, tagline under it | intro, app splash, main slogan |
| 2 | `decree("DECREE No. 7", ["LINE ONE", "LINE TWO"], footer="★ MINISTRY ★")` | boxed official notice, figlet heading, footer on the border | laws, rules, announcements, certificates |
| 3 | `emblem("WORK HARDER", "gear", "THE BUILD MUST GROW")` | pre-drawn emblem beside a big word | logos, factions, brands, "about" screen |
| 4 | `stack(["WORKERS", "of the world", "UNITE"])` | words stacked, alternating big/small | the classic poster slogan, 2–4 short lines |
| 5 | `headline("THE DAILY COMMIT", "BUILD GREEN", "Production up 400%", "VOL. 1 · 1957")` | newspaper front page: masthead, rules, giant headline | news, reports, "breaking" results |
| 6 | `stat("400%", "QUOTA MET", "Glory to the release team")` | huge number + label in a box | scores, results, counters, 5-year plans |
| 7 | `quote("A SHIPPED BUG IS BETTER THAN A PERFECT PLAN", "Comrade Linus")` | quotation in a box with attribution | wisdom, quotes, testimonials |
| 8 | `notice("ATTENTION", "Unauthorized refactoring is forbidden", details=["Violators will maintain legacy code"])` | warning sign: big level word, message, small print | warnings, errors, alerts |

Two of them, rendered:
```
╔══════════════════════════════════════════════════════╗       ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
║                                                      ║       ┃                                                ┃
║     ___  ___ ___ ___ ___ ___   _  _         ____     ║       ┃         ██╗  ██╗ ██████╗  ██████╗ ██╗ ██╗      ┃
║    |   \| __/ __| _ \ __| __| | \| |___    |__  |    ║       ┃         ███████║██║██╔██║██║██╔██║  ██╔╝       ┃
║    | |) | _| (__|   / _|| _|  | .` / _ \_    / /     ║       ┃              ██║╚██████╔╝╚██████╔╝██╔╝██╗      ┃
║    |___/|___\___|_|_\___|___| |_|\_\___(_)  /_/      ║       ┃                                                ┃
║                                                      ║       ┃      ___  _   _  ___ _____ _     __  __ ___    ┃
║              TABS ARE HEREBY ABOLISHED               ║       ┃     / _ \| | | |/ _ \_   _/_\   |  \/  | __|   ┃
║               SPACES SHALL NUMBER FOUR               ║       ┃                                                ┃
║                                                      ║       ┃            Glory to the release team           ┃
╚═══════════════ ★ MINISTRY OF STYLE ★ ════════════════╝       ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```
(shortened)

### Variations: change these knobs, never the template code

| knob | values | used by |
|------|--------|---------|
| `size=` | `"huge"` (block letters ██), `"big"`, `"medium"`, `"small"`, `"thin"` (┏━┓ lines) | title_card, emblem |
| `box=` | `"DOUBLE"` ╔═╗, `"HEAVY"` ┏━┓, `"ROUNDED"` ╭─╮, `"SQUARE"` ┌─┐, `"DOUBLE_EDGE"`, `"HEAVY_EDGE"`, `"ASCII"` +-+, or `None` (no frame) | title_card, decree, stack, stat, quote, notice |
| `heading=` | a size name, or `None` for a plain-text heading | decree |
| `symbol=` | `"star"`, `"sun"`, `"crown"`, `"skull"`, `"rocket"`, `"gear"`, `"shield"` | emblem |
| `side=` | `"left"` / `"right"` (where the emblem goes) | emblem |
| `sizes=` | tuple that cycles per word, e.g. `("huge", "small")`, `("big",)`, `("small", "huge", "small")` | stack |
| `rule=` | `"═"`, `"━"`, `"─"`, `"~"`, `"*"` | headline |
| `footer=` / `title` text | any short string; `★ ✦ ◆ ●` are fine here | decree |

Plus the two biggest knobs, outside the template: **which effect** (`fx_*`, Recipe 5) and **which palette** (Colors section).
Random variety every run, without anything going wrong:
```python
import random

BOXES = ["DOUBLE", "HEAVY", "ROUNDED", "DOUBLE_EDGE", "HEAVY_EDGE"]
art = decree("ORDER No. %d" % random.randint(1, 999), random.sample(DECREE_LINES, k=2), box=random.choice(BOXES))
play(random.choice(WOW_FX)(art, random.choice([RED_GOLD, GOLD, BLOOD])))
```
Rules for the text you fill in:
- Figlet words (the first argument of title_card / emblem / stat / notice, the words of stack, the headline): **1–3 short words**. Long sentences go in taglines, lines, details or quotes.
- Body lines: ≤ 50 characters each.
- Emoji anywhere in a template break the layout (2 columns wide). `★ ✦ ◆ ● ■ ▲` are fine in taglines and footers.

## Recipe 5: the effect cookbook, one function per effect, ready to paste

All 37 effects in 0.15: Beams, BinaryPath, Blackhole, BouncyBalls, Bubbles, Burn, ColorShift, Crumble, Decrypt, ErrorCorrect,
Expand, Fireworks, Highlight, LaserEtch, Matrix, MiddleOut, OrbittingVolley, Overflow, Pour, Print, Rain, RandomSequence, Rings,
Scattered, Slice, Slide, Smoke, Spotlights, Spray, Swarm, Sweep, SynthGrid, Thunderstorm, Unstable, VHSTape, Waves, Wipe.
The 24 below are the good ones. Left out on purpose: **too slow** (Blackhole 13 s, Rings 23 s, OrbittingVolley 26 s, Swarm 19 s,
Spotlights 10 s, BinaryPath 10 s, ColorShift 9 s), **too subtle** (Overflow, RandomSequence, Crumble, Spray),
**gimmicky** (BouncyBalls, Bubbles). Settings for any of them: `grep -A40 '^### Blackhole' ~/.agents/skills/terminal-text-effects/reference/effects.md`.

Each function returns a configured effect: `animate(fx_burn(text, FIRE))`. The `colors` argument is a tuple of `Color`s
(use a palette from the next section). Times are for a 6-line banner, already tuned to be short.
**Copy the imports and only the functions you use.**

```python
from terminaltexteffects import Color, Gradient
from terminaltexteffects.effects.effect_beams import Beams
from terminaltexteffects.effects.effect_burn import Burn
from terminaltexteffects.effects.effect_decrypt import Decrypt
from terminaltexteffects.effects.effect_errorcorrect import ErrorCorrect
from terminaltexteffects.effects.effect_expand import Expand
from terminaltexteffects.effects.effect_fireworks import Fireworks
from terminaltexteffects.effects.effect_highlight import Highlight
from terminaltexteffects.effects.effect_laseretch import LaserEtch
from terminaltexteffects.effects.effect_matrix import Matrix
from terminaltexteffects.effects.effect_middleout import MiddleOut
from terminaltexteffects.effects.effect_pour import Pour
from terminaltexteffects.effects.effect_print import Print
from terminaltexteffects.effects.effect_rain import Rain
from terminaltexteffects.effects.effect_scattered import Scattered
from terminaltexteffects.effects.effect_slice import Slice
from terminaltexteffects.effects.effect_slide import Slide
from terminaltexteffects.effects.effect_smoke import Smoke
from terminaltexteffects.effects.effect_sweep import Sweep
from terminaltexteffects.effects.effect_synthgrid import SynthGrid
from terminaltexteffects.effects.effect_thunderstorm import Thunderstorm
from terminaltexteffects.effects.effect_unstable import Unstable
from terminaltexteffects.effects.effect_vhstape import VHSTape
from terminaltexteffects.effects.effect_waves import Waves
from terminaltexteffects.effects.effect_wipe import Wipe


def fx_beams(text, colors):          # light beams sweep the text      ~4 s
    e = Beams(text)
    e.effect_config.beam_gradient_stops = (Color("ffffff"),) + colors
    e.effect_config.final_gradient_stops = colors
    e.effect_config.final_gradient_direction = Gradient.Direction.HORIZONTAL
    return e


def fx_slide(text, colors):          # rows slide in and merge         ~2 s
    e = Slide(text)
    e.effect_config.merge = True
    e.effect_config.final_gradient_stops = colors
    return e


def fx_middleout(text, colors):      # line grows from center, opens   ~2 s
    e = MiddleOut(text)
    e.effect_config.starting_color = colors[0]
    e.effect_config.final_gradient_stops = colors
    return e


def fx_expand(text, colors):         # burst out from the center       ~1 s
    e = Expand(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_slice(text, colors):          # halves slam in from both sides  ~2 s
    e = Slice(text)
    e.effect_config.slice_direction = "horizontal"
    e.effect_config.final_gradient_stops = colors
    return e


def fx_highlight(text, colors):      # a shine sweeps across           ~2 s
    e = Highlight(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_wipe(text, colors):           # diagonal color wipe             ~2 s
    e = Wipe(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_scattered(text, colors):      # letters fly in from everywhere  ~2 s
    e = Scattered(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_rain(text, colors):           # letters rain down               ~3 s
    e = Rain(text)
    e.effect_config.rain_colors = colors
    e.effect_config.final_gradient_stops = colors
    return e


def fx_smoke(text, colors):          # smoke fills then clears         ~3 s
    e = Smoke(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_sweep(text, colors):          # block shimmer reveal            ~4 s
    e = Sweep(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_burn(text, colors):           # text burns in with fire         ~6 s
    e = Burn(text)
    e.effect_config.final_gradient_stops = colors
    return e


def fx_unstable(text, colors):       # shakes, explodes, reassembles   ~4 s
    e = Unstable(text)
    e.effect_config.unstable_color = Color("ff0000")
    e.effect_config.final_gradient_stops = colors
    return e


def fx_errorcorrect(text, colors):   # glitched letters fix themselves ~5 s
    e = ErrorCorrect(text)
    e.effect_config.error_color = Color("ff0000")
    e.effect_config.correct_color = Color("ffffff")
    e.effect_config.final_gradient_stops = colors
    return e


def fx_pour(text, colors):           # letters pour in from above      ~3 s
    e = Pour(text)
    e.effect_config.pour_speed = 4
    e.effect_config.final_gradient_stops = colors
    return e


def fx_print(text, colors):          # typewriter                      ~3 s
    e = Print(text)
    e.effect_config.print_speed = 6
    e.effect_config.final_gradient_stops = colors
    return e


def fx_decrypt(text, colors):        # movie-style decryption          ~4 s
    e = Decrypt(text)
    e.effect_config.typing_speed = 10
    e.terminal_config.frame_rate = 180              # plays 3x faster
    e.effect_config.final_gradient_stops = colors
    return e


def fx_matrix(text, colors):         # Matrix rain resolves to text    ~4 s
    e = Matrix(text)
    e.effect_config.rain_time = 2
    e.effect_config.final_gradient_stops = colors
    return e


def fx_laseretch(text, colors):      # laser etches with sparks        ~5 s
    e = LaserEtch(text)
    e.effect_config.etch_speed = 3
    e.effect_config.final_gradient_stops = colors
    return e


def fx_synthgrid(text, colors):      # 80s synthwave grid              ~7 s
    e = SynthGrid(text)
    e.effect_config.text_gradient_stops = colors    # SynthGrid has no final_gradient_stops
    return e


def fx_vhstape(text, colors):        # VHS glitch                      ~4 s
    e = VHSTape(text)
    e.effect_config.total_glitch_time = 150
    e.effect_config.final_gradient_stops = colors
    return e


def fx_waves(text, colors):          # waves roll over the text        ~5 s
    e = Waves(text)
    e.effect_config.wave_count = 3
    e.effect_config.final_gradient_stops = colors
    return e


def fx_thunderstorm(text, colors):   # lightning storm                 ~6 s
    e = Thunderstorm(text)
    e.effect_config.storm_time = 3
    e.effect_config.final_gradient_stops = colors
    return e


def fx_fireworks(text, colors):      # fireworks explode into letters  ~8 s
    e = Fireworks(text)
    e.effect_config.firework_colors = colors
    e.effect_config.launch_delay = 10
    e.effect_config.final_gradient_stops = colors
    return e
```

### A different animation every time (slogans, quotes, items in a list)

```python
import random

FAST_FX = [fx_slide, fx_middleout, fx_expand, fx_slice, fx_highlight, fx_wipe, fx_scattered, fx_rain, fx_print]
WOW_FX = [fx_beams, fx_burn, fx_unstable, fx_errorcorrect, fx_decrypt, fx_matrix, fx_laseretch, fx_vhstape, fx_thunderstorm]

lines = random.sample(SLOGANS, k=min(3, len(SLOGANS)))   # sample = no repeats (choice can pick the same one twice)
effects = random.sample(FAST_FX + WOW_FX, k=len(lines))   # a different effect for each line
for line, fx in zip(lines, effects):
    animate(fx(line, random.choice([FIRE, SUNSET, SYNTHWAVE])))
```
For a show, use `fullscreen()` + `play()` (Recipe 3b) instead of `animate()`, and make each line a slide with a template: `fx(title_card(WORD, line), palette)`.
To pick by name from the command line: `FX = {"burn": fx_burn, "matrix": fx_matrix, ...}` and
`@click.option("--effect", type=click.Choice(list(FX)))`, then `FX[effect](text, colors)`.

### Which effect for what

| feeling | effects |
|---------|---------|
| clean / modern splash (every run, ≤ 2 s) | `fx_slide`, `fx_middleout`, `fx_expand`, `fx_slice`, `fx_highlight`, `fx_wipe` |
| best all-rounder | `fx_beams` |
| dramatic / angry / revolution | `fx_burn`, `fx_unstable`, `fx_thunderstorm`, `fx_slice` |
| hacker / secret / classified | `fx_decrypt`, `fx_matrix`, `fx_errorcorrect` |
| retro / old broadcast / propaganda poster | `fx_print` (typewriter), `fx_vhstape`, `fx_synthgrid`, `fx_sweep` |
| celebration / victory | `fx_fireworks`, `fx_beams`, `fx_scattered` |
| industrial / factory / precise | `fx_laseretch`, `fx_pour`, `fx_wipe` |
| calm / poetic | `fx_rain`, `fx_smoke`, `fx_waves` |

Other effects exist (Blackhole, Rings, Swarm, Spotlights, Bubbles, BouncyBalls, Spray, OrbittingVolley, BinaryPath, Crumble, ColorShift),
but they are slow (10–25 s). `ColorShift` with `effect_config.cycles = 0` loops forever (an idle screen).

## Colors and gradients

```python
from terminaltexteffects import Color, Gradient

effect.effect_config.final_gradient_stops = (Color("ff6ec7"), Color("7873f5"), Color("00e5ff"))
effect.effect_config.final_gradient_steps = 12                                 # smoothness
effect.effect_config.final_gradient_direction = Gradient.Direction.HORIZONTAL  # VERTICAL / DIAGONAL / RADIAL
```
These three `final_gradient_*` settings exist on every effect except SynthGrid (use `text_gradient_stops`) and set the colors the text ends with.

Palettes, ready to paste:

```python
SYNTHWAVE = (Color("ff6ec7"), Color("7873f5"), Color("00e5ff"))
OCEAN     = (Color("00d1ff"), Color("0077ff"), Color("8a2be2"))
SUNSET    = (Color("833ab4"), Color("fd1d1d"), Color("fcb045"))
MINT      = (Color("00ff87"), Color("60efff"))
FIRE      = (Color("ffdd00"), Color("ff6a00"), Color("ff0040"))
MATRIX    = (Color("00ff41"), Color("008f11"))
RED_GOLD  = (Color("cc0000"), Color("ff2400"), Color("ffd700"))   # posters, empires, propaganda
BLOOD     = (Color("8b0000"), Color("ff0000"))
GOLD      = (Color("b8860b"), Color("ffd700"), Color("fff8dc"))    # medals, royalty, victory
AMBER_CRT = (Color("ffb000"), Color("ff8c00"))                     # old terminal, retro
ICE       = (Color("e0ffff"), Color("87cefa"), Color("4169e1"))
TOXIC     = (Color("ccff00"), Color("39ff14"))
MONO      = (Color("ffffff"), Color("888888"))

# era / theme palettes: match the setting of the app
CONSTRUCTIVIST = (Color("d40000"), Color("1a1a1a"), Color("f2e8cf"))   # 1920s avant-garde poster: red, black, cream
SOVIET_POSTER  = (Color("b00000"), Color("ff3b30"), Color("ffcc00"))   # red banners with gold
VINTAGE_PRINT  = (Color("c1440e"), Color("e3a857"), Color("2b3a55"))   # old travel/war-bond poster ink
WARTIME_DRAB   = (Color("4b5320"), Color("8f9779"), Color("c2b280"))   # olive, field grey, khaki
ART_DECO       = (Color("d4af37"), Color("0f4c5c"), Color("f5f5dc"))   # 1930s gold, teal, ivory
IMPERIAL       = (Color("4b0082"), Color("8a2be2"), Color("ffd700"))   # royal purple and gold
NEWSREEL       = (Color("f0f0f0"), Color("a0a0a0"), Color("505050"))   # black-and-white film
FIFTIES_DINER  = (Color("ff6f91"), Color("00c2c7"), Color("fff5c0"))   # pastel 1950s
EIGHTIES_NEON  = (Color("ff00ff"), Color("00ffff"), Color("ffff00"))   # arcade
```
Pick a palette that matches the **era or setting** the user mentions, and also use those hex codes for the Rich
markup, the rich-click header and the panel borders. That one decision makes the whole app look themed.
The same hex codes work in Rich markup: `"[bold #ffd700]text[/]"`.

## Recipe 6: animated question, user types on the same line

```python
from terminaltexteffects.effects.effect_slide import Slide

effect = Slide("What is your name? ")
effect.effect_config.final_gradient_frames = 1
with effect.terminal_output(end_symbol=" ") as terminal:
    for frame in effect:
        terminal.print(frame)
name = input()
```

## Recipe 7: TTE splash, then Rich for everything else

TTE animates text. Use Rich (installed with rich-click, or add `"rich>=13"`) for the normal output after it.
They work together with no setup:

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["terminaltexteffects>=0.15,<0.16", "pyfiglet>=1.0", "rich>=13"]
# ///
import sys
import time

import pyfiglet
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from terminaltexteffects import Color
from terminaltexteffects.effects.effect_middleout import MiddleOut

console = Console()


def animate(effect) -> None:
    """Play a TTE effect. Plain print if piped. Ctrl-C skips to the end."""
    if not sys.stdout.isatty():
        print(effect.input_data)
        return
    try:
        with effect.terminal_output() as terminal:
            for frame in effect:
                terminal.print(frame)
    except KeyboardInterrupt:
        print(effect.input_data)


effect = MiddleOut(pyfiglet.figlet_format("STATUS", font="ansi_shadow").rstrip())
effect.effect_config.final_gradient_stops = (Color("00ff87"), Color("60efff"))
animate(effect)

with console.status("[bold cyan]Checking services..."):
    time.sleep(1.0)

table = Table(title="Services", border_style="cyan")
table.add_column("Name", style="bold")
table.add_column("State")
table.add_row("api", "[green]● online")
table.add_row("queue", "[yellow]● degraded")
console.print(table)
console.print(Panel("[bold green]All systems go[/]", border_style="green", expand=False))
```
More Rich styling (double-line panels, centered text, rules, gradient text) is in the rich-click skill.

## Centering, speed, size

```python
effect.terminal_config.canvas_width = 0      # 0 = full terminal width (default -1 = width of the text)
effect.terminal_config.anchor_text = "c"     # center the text on that canvas
effect.terminal_config.frame_rate = 120      # default 60. Higher = plays faster (e.g. 180 = 3x)
```
Effect-specific speed knobs: `Decrypt.typing_speed`, `Matrix.rain_time` (seconds), `Beams.beam_delay`, `Print.print_speed`,
`Thunderstorm.storm_time` (seconds), `VHSTape.total_glitch_time` (frames), `Fireworks.launch_delay`, `LaserEtch.etch_speed`.

## Design tips for apps that look amazing

- For anything that is a *show* (intro, rally, poster, slideshow, demo), use **fullscreen mode** (Recipe 3b). Inline `animate()` is for quick splashes.
- Keep each animation **≤ 4 s**. Several short animations beat one long one.
- Add a `--no-anim` flag (or `--fast`) so people can skip animations. `animate()` already skips them when piped.
- Use **one palette per app** (or one per mood) and reuse the same hex codes in Rich markup, so colors match everywhere.
- Big figlet word (a Recipe 4 template) for the title, a small `future`/`calvin_s` font or plain text for subtitles.
- Animate the important line (title, slogan, verdict), then print details instantly with Rich.

## The `tte` command line (shell scripts, no Python code)

```bash
echo "Hello" | uvx --from terminaltexteffects tte beams
figlet -f slant "MYAPP" | uvx --from terminaltexteffects tte slide --merge
cat motd.txt | uvx --from terminaltexteffects tte --random-effect
uvx --from terminaltexteffects tte -i banner.txt decrypt --typing-speed 8
uvx --from terminaltexteffects tte beams --help        # every option of an effect
```
Global options go **before** the effect name: `--frame-rate 120`, `--canvas-width 0 --anchor-text c` (center),
`--random-effect --include-effects beams slide burn`, `--xterm-colors`, `--no-color`.
Effect options go **after** it. CLI colors are plain hex: `--final-gradient-stops ff6ec7 7873f5 00e5ff`.

## Common mistakes

| Wrong | Right |
|-------|-------|
| `final_gradient_stops = ("ff0000", "00ff00")` | `= (Color("ff0000"), Color("00ff00"))` |
| `final_gradient_stops = (Color("ff0000"))` | `= (Color("ff0000"),)` |
| `unstable_color = (Color("ff0000"),)` | singular `*_color` = one `Color("ff0000")` |
| `Color("#ff0000")` | `Color("ff0000")` |
| `from terminaltexteffects.effects import beams` | `from terminaltexteffects.effects.effect_beams import Beams` |
| `Beams(text).run()` / `effect.play()` / `effect.animate()` | `animate(effect)` helper or the 3-line loop |
| `print(frame)` inside the loop | `terminal.print(frame)` |
| `movement_easing = "out_bounce"` | `= easing.out_bounce` (`from terminaltexteffects import easing`) |
| `final_gradient_direction = "horizontal"` | `= Gradient.Direction.HORIZONTAL` |
| `SynthGrid.final_gradient_stops` | `SynthGrid.text_gradient_stops` |
| ASCII art in `"""..."""` with backslashes | `r"""...""".strip("\n")` |
| `pyfiglet.figlet_format(long_word)` wrapping onto 2 rows | `figlet(long_word)` or a template (Recipe 4) |
| drawing boxes, banners or logos by hand | a Recipe 4 template (`decree`, `notice`, `emblem`, ...) |
| `random.choice` in a loop (same slogan twice) | `random.sample(items, k=n)` |
| tiny one-line slogans animated inline | `fullscreen()` + `play()` slides of Recipe 4 templates (Recipe 3b) |
| emoji inside animated text | single-width symbols like `★ ☭ ⚙`, or print emoji with Rich instead |
| Matrix/Decrypt/Fireworks with default settings | use the `fx_*` functions above (already shortened) |
| `from terminaltexteffects import BeamsConfig` | config is already on the effect: `effect.effect_config` |
| `NameError: name 'cli' is not defined` | the `@click.group()` `def cli` goes **above** every `@cli.command()` (rich-click Recipe 3 order) |
| `app.py show --no-anim` → `No such option` | group options go before the subcommand: `app.py --no-anim show` |
| `NameError` for `Table`, `Panel`, `Text`, `Align` | copy the full import block from rich-click Recipe 3 |
| `fx_beams(title_card(WORD, TAG), box="HEAVY")` → `TypeError: fx_beams() got an unexpected keyword argument 'box'` | template kwargs go on the **template**, the palette goes on the effect: `fx_beams(title_card(WORD, TAG, box="HEAVY"), PALETTE)` |
| `console.print(..., style=PALETTE)` | Rich wants a hex string: `style="bold #ff6ec7"` (rule 6) |
