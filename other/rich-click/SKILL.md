---
disable-model-invocation: true
name: rich-click
description: >-
  Beautiful, themed --help output and error messages for Python CLIs with rich-click 1.9
  (drop-in replacement for click: `import rich_click as click`). Covers themes
  (nord-modern, dracula-nu, ...), option/command panels, rich markup in help, aliases,
  header/footer text, env vars, and the `rich-click` CLI for previewing themes or exporting help as SVG.
  Use whenever building or prettifying a Python command-line tool, or when the user mentions click,
  rich-click, CLI flags/subcommands, or a stylish/modern terminal app.
---

# rich-click 1.9: pretty CLIs with one import change

Version: **rich-click 1.9.x** (pulls in click 8 and rich). Run with **uv** (see the `uv-python` skill).
Everything you know about click still works. You change one import and get colored, boxed help.
**Everything you need is in this file, so copy code from it as-is.** Every snippet has been run and works.
Only for a rare config key, see `~/.agents/skills/rich-click/reference/config.md`.

**START HERE for any app with animations, posters, slogans or a "show":** copy **Recipe 3** as one whole file and
rewrite only its section 2 (settings + text lists) and section 7 (commands). It already contains every import,
`animate`/`fullscreen`/`play`, the 8 poster templates, 10 effects and palettes, in the order that works.

## The 6 rules

1. **Import it as click:** `import rich_click as click`. Then use `@click.command()`, `@click.option()`, `click.echo()` etc. exactly like click. Never also `import click`.
2. **Set the look with one decorator** next to `@click.command()` / `@click.group()` (put it directly below):
   `@click.rich_config({"theme": "nord-modern"})`. Subcommands inherit it.
3. **Rich markup (`[bold red]...[/]`) in help text only works with `"text_markup": "rich"`** in `rich_config`. Without it you will see `[bold]` printed literally.
4. **Arguments can have `help=`** in rich-click 1.9 (plain click can't): `@click.argument("src", help="File to read.")`.
5. **Help text comes from the docstring.** The first line is the summary shown in command lists, so keep it short.
6. Always end the file with `if __name__ == "__main__": cli()`.
7. **Order in the file: imports → helpers → `def cli` (the group) → every `@cli.command()` → `if __name__`.**
   `@cli.command()` uses the name `cli`, so the group must be defined above it, or you get `NameError: name 'cli' is not defined`.
8. **Group options go before the subcommand:** `app.py --no-anim show` ✅  `app.py show --no-anim` ❌ (`No such option`).
   Say so in `footer_text`/`errors_suggestion` (Recipe 3 does).

## Recipe 1: the minimum (copy this to start any CLI)

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["rich-click>=1.9,<2"]
# ///
import rich_click as click


@click.command()
@click.rich_config({"theme": "nord-modern"})
@click.option("--name", "-n", default="World", show_default=True, help="Who to greet.")
@click.option("--count", "-c", type=int, default=1, show_default=True, help="How many times.")
@click.option("--shout", is_flag=True, help="Print in UPPERCASE.")
def hello(name: str, count: int, shout: bool) -> None:
    """Greet someone in style.

    A tiny example showing that rich-click is a drop-in replacement for click.
    """
    message = f"Hello, {name}!"
    for _ in range(count):
        click.echo(message.upper() if shout else message)


if __name__ == "__main__":
    hello()
```

Run: `uv run hello.py --help`

## Themes: the biggest visual win for one line

Theme name = `{palette}-{format}`. Any palette works with any format.

**Palettes:** `default`, `solarized`, `nord`, `dracula`, `star`, `quartz`, `quartz2`, `forest`, `cargo`,
`red1` `green1` `yellow1` `blue1` `magenta1` `cyan1` (colored section headers),
`red2` `green2` `yellow2` `blue2` `magenta2` `cyan2` (colored command/option names), `mono`, `plain`.

**Formats:**

| format   | look |
|----------|------|
| `box`    | classic rounded boxes (default) |
| `modern` | clean, no boxes, a line under each section title (**recommended modern look**) |
| `nu`     | compact and stylish, a good balance |
| `slim`   | minimal, very compact |
| `robo`   | spacious, sharp corners |

**Good picks:** `nord-modern`, `dracula-modern`, `quartz2-modern`, `star-nu`, `forest-robo`, `cargo-slim`, `magenta2-modern`, `solarized-nu`.

Preview any theme on your script without editing it:
```bash
uvx --from 'rich-click>=1.9,<2' rich-click --themes                    # list all themes
uvx --from 'rich-click>=1.9,<2' rich-click -t dracula-nu hello.py --help
```
End users can override the theme of any rich-click app: `RICH_CLICK_THEME=forest-robo mytool --help`.

## Recipe 2: a multi-command app (group, panels, aliases, header/footer)

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["rich-click>=1.9,<2"]
# ///
import rich_click as click


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.rich_config(
    {
        "theme": "dracula-modern",
        "text_markup": "rich",
        "header_text": "[bold magenta]⚡ deployctl[/]  [dim]ship code without fear[/]",
        "footer_text": "[dim]Docs: https://example.com/docs[/]",
        "errors_suggestion": "Try [bold]deployctl --help[/] for a list of commands.",
    }
)
@click.option("--verbose", "-v", is_flag=True, help="Show debug output.")
@click.option("--config", type=click.Path(dir_okay=False), default="deploy.toml", show_default=True,
              envvar="DEPLOYCTL_CONFIG", show_envvar=True, help="Path to the config file.")
@click.version_option("1.4.0", "--version", "-V", prog_name="deployctl")
@click.command_panel("Deploy", commands=["deploy", "rollback"], help="Ship and undo releases.")
@click.command_panel("Inspect", commands=["status"])
@click.pass_context
def cli(ctx: click.Context, verbose: bool, config: str) -> None:
    """[bold]deployctl[/] deploys your app to [cyan]any[/] environment."""
    ctx.obj = {"verbose": verbose, "config": config}


@cli.command(aliases=["d", "ship"])
@click.argument("env", type=click.Choice(["dev", "staging", "prod"]), help="Target environment.")
@click.option("--tag", "-t", default="latest", show_default=True, help="Image tag to deploy.")
@click.option("--replicas", "-r", type=click.IntRange(1, 50), default=2, show_default=True, help="Number of replicas.")
@click.option("--dry-run", is_flag=True, help="Show what would happen.", panel="Safety")
@click.option("--yes", "-y", is_flag=True, help="Skip the confirmation prompt.", panel="Safety")
@click.pass_obj
def deploy(obj: dict, env: str, tag: str, replicas: int, dry_run: bool, yes: bool) -> None:
    """Deploy a release to an environment."""
    if env == "prod" and not (yes or dry_run):
        click.confirm("Deploy to PRODUCTION?", abort=True)
    click.echo(f"Deploying {tag} to {env} with {replicas} replicas")


@cli.command()
@click.argument("env", type=click.Choice(["dev", "staging", "prod"]), help="Target environment.")
@click.option("--to", "version", required=True, help="Version to roll back to.")
def rollback(env: str, version: str) -> None:
    """Roll an environment back to an earlier version."""
    click.echo(f"Rolling {env} back to {version}")


@cli.command(aliases=["st"])
def status() -> None:
    """Show the status of every environment."""
    click.echo("all good")


if __name__ == "__main__":
    cli()
```

What you get for free: aliases are shown next to command names (`deploy  d, ship`), typos get
"Did you mean 'deploy'?", and errors appear in a red **Error** box with your `errors_suggestion`.

## Panels: group options and commands under titles

The easiest way is to add `panel="Title"` to any option or argument. A panel is created automatically:
```python
@click.option("--dry-run", is_flag=True, help="...", panel="Safety")
```
For panel help text or styles, also add a panel decorator. **Panels appear in the order of the decorators, top to bottom:**
```python
@click.option_panel("Archive", help="How the backup file is built.")
@click.option_panel("Security", title_style="bold red", panel_styles={"border_style": "red"})
@click.command_panel("Deploy", commands=["deploy", "rollback"], help="Ship and undo releases.")
```
`option_panel` can also list members itself: `@click.option_panel("Main", options=["src", "--env"])`.
Options are referenced by their flag (`"--env"`) or parameter name (`"src"`).

⚠️ If you put every option into your own panels, `--help` is left alone in an "Options" panel.
Fix: `@click.help_option("--help", "-h", panel="Output")` (and the same `panel=` on `version_option`).

## Rich markup in help text

Needs `"text_markup": "rich"`. Use it in docstrings, `help=`, `epilog=`, `header_text`, `footer_text`, `errors_suggestion`.
```python
"""Deploy to [bold cyan]production[/] safely. Use [green]--dry-run[/] first! :rocket:"""
```
- Styles: `bold`, `dim`, `italic`, `underline`, `red`, `#ff6ec7`, `bold magenta on black`. `[/]` closes the last style.
- For a literal `[` in rich mode, write `\\[` (in a normal string) or use a raw docstring.
- `"text_markup": "markdown"` lets you write `**bold**` and `` `code` `` instead.
- Docstring formatting: a blank line starts a new paragraph. A line with only `\b` before a block keeps its line breaks. `\f` cuts off everything after it (good for hiding notes).

## Other useful click options (they all render nicely)

```python
@click.option("--level", type=click.IntRange(1, 9), default=6, show_default=True, help="...")   # shows range + default
@click.option("--fmt", type=click.Choice(["json", "table"]), default="table", show_default=True)
@click.option("--token", envvar="API_TOKEN", show_envvar=True, help="...")                      # shows [env=API_TOKEN]
@click.option("--password", prompt=True, hide_input=True)
@click.option("--exclude", "-x", multiple=True, metavar="GLOB", help="Can repeat.")
@click.option("--color/--no-color", default=True, help="...")                                   # on/off pair
@click.option("--old", is_flag=True, deprecated="Use --new instead.", help="...")               # dimmed + warning
@click.option("--debug", is_flag=True, hidden=True)                                             # not in help
@cli.command(aliases=["ls"], deprecated=False)
@click.group(invoke_without_command=True)    # group runs its own body when no subcommand is given
```

## Recipe 3: the complete stylish app (rich-click + Rich + TerminalTextEffects): **start here for any "nice/modern CLI"**

One file, 8 numbered sections. **Copy all of it. Rewrite section 2 (text and colors) and section 7 (commands). Leave 1, 3, 4, 5, 6, 8 as they are.**

- **rich-click** = `--help`, errors, flags. **Rich** = tables, panels, spinners, progress (printed while running).
  **TTE** = the animations. **Poster templates** = big figlet letters, boxes and emblems built for you (no hand-drawn ASCII).
- `show` = fullscreen slideshow (alternate screen, like vim), then back to the normal terminal for a Rich table + panel ("receipt").
- `poster KIND` = one template inline, with `--effect`, `--palette`, `--box`. `say TEXT` = your words in giant letters. `report` = spinner + progress + table.
- `--no-anim` (or env var) and piped output print plain text. `--seed` makes random picks repeatable. Ctrl-C ends a show cleanly.
- Tested: `--help`, every poster kind × box, every effect, piped, `--no-anim`, fullscreen in a real terminal, typos, widths 50 to 160 columns.

```python
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "rich-click>=1.9,<2",
#     "terminaltexteffects>=0.15,<0.16",
#     "pyfiglet>=1.0",
# ]
# ///
"""hype: animated poster machine. The complete rich-click + Rich + TTE template."""
# ============================================================ 1. IMPORTS (keep all of them, even if unused)
import io
import random
import shutil
import sys
import textwrap
import time
from contextlib import contextmanager

import pyfiglet
import rich_click as click                      # NEVER `import click`
from rich import box as rbox                    # box styles: rbox.DOUBLE, rbox.ROUNDED, ...
from rich.align import Align
from rich.console import Console, Group
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich.text import Text
from terminaltexteffects import Color, Gradient, easing
from terminaltexteffects.effects.effect_beams import Beams
from terminaltexteffects.effects.effect_burn import Burn
from terminaltexteffects.effects.effect_decrypt import Decrypt
from terminaltexteffects.effects.effect_laseretch import LaserEtch
from terminaltexteffects.effects.effect_matrix import Matrix
from terminaltexteffects.effects.effect_middleout import MiddleOut
from terminaltexteffects.effects.effect_print import Print
from terminaltexteffects.effects.effect_slide import Slide
from terminaltexteffects.effects.effect_unstable import Unstable
from terminaltexteffects.effects.effect_vhstape import VHSTape

# ============================================================ 2. SETTINGS + TEXT (this is the part you rewrite)
APP = "hype"
VERSION = "1.0.0"
TAGLINE = "POSTERS FOR PEOPLE WHO SHIP"
PALETTE = (Color("ff6ec7"), Color("7873f5"), Color("00e5ff"))   # TTE wants Color objects
ACCENT = "#ff6ec7"                                                # Rich wants the same hex as a "#rrggbb" string
ACCENT2 = "#00e5ff"
THEME = "dracula-modern"                                          # rich-click --help look

WORDS = ["SHIP IT", "FOCUS", "NO BUGS", "DEPLOY", "CAFFEINE"]     # 1-3 words: shown in giant letters
SLOGANS = [                                                       # one line, <= 50 chars
    "THE BUILD IS GREEN. THE PEOPLE ARE HAPPY.",
    "EVERY COMMIT A STEP FORWARD",
    "TESTS ARE A LOVE LETTER TO THE FUTURE",
    "READ THE ERROR MESSAGE. ALL OF IT.",
    "SMALL PRS. BIG DREAMS.",
]
DECREES = [("DECREE No. 1", ["MEETINGS SHALL HAVE AN AGENDA", "OR SHALL NOT HAVE A MEETING"]),
           ("DECREE No. 2", ["TABS ARE HEREBY ABOLISHED", "SPACES SHALL NUMBER FOUR"])]
STACKS = [["WORK", "smart, not", "HARD"], ["CODE", "review", "SHIP"]]
HEADLINES = [("THE DAILY COMMIT", "BUILD GREEN", "Team celebrates first passing CI in weeks")]
STATS = [("99.9%", "UPTIME", "Glory to the on-call engineer"), ("0", "BUGS", "That we know of")]
QUOTES = [("A SHIPPED BUG IS BETTER THAN A PERFECT PLAN", "Every startup ever"),
          ("IT WORKS ON MY MACHINE", "Famous last words")]
NOTICES = [("ATTENTION", "Friday deploys are forbidden", ["Violators will be on call all weekend"])]
EMBLEM_WORDS = [("ROCKET TEAM", "rocket"), ("LONG LIVE", "crown")]

console = Console()


# ============================================================ 3. PLAYBACK HELPERS (don't edit)
def animate(effect) -> None:
    """Play an effect inline (below the prompt). Plain print if piped. Ctrl-C skips to the end."""
    if not sys.stdout.isatty():
        print(effect.input_data)
        return
    try:
        with effect.terminal_output() as terminal:
            for frame in effect:
                terminal.print(frame)
    except KeyboardInterrupt:
        print(effect.input_data)


@contextmanager
def fullscreen():
    """Alternate screen (like vim): the app takes the whole terminal, old output comes back after."""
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
    """Play one effect centered on a cleared full screen (use inside `with fullscreen():`)."""
    if not sys.stdout.isatty():
        print(effect.input_data)
        return
    sys.stdout.write("\x1b[2J\x1b[H")  # clear screen, cursor top-left
    effect.terminal_config.canvas_width = 0
    effect.terminal_config.canvas_height = 0
    effect.terminal_config.anchor_canvas = "c"
    effect.terminal_config.anchor_text = "c"
    with effect.terminal_output(end_symbol="") as terminal:
        for frame in effect:
            terminal.print(frame)


def show(ctx: click.Context, effect) -> None:
    """Inline animation that respects --no-anim."""
    if ctx.obj["no_anim"]:
        console.print(effect.input_data, style=f"bold {ACCENT}", highlight=False)
    else:
        animate(effect)


def slideshow(ctx: click.Context, slides: list) -> None:
    """Fullscreen show of (text, fx, palette) slides that respects --no-anim. Ctrl-C ends it early."""
    if ctx.obj["no_anim"] or not sys.stdout.isatty():
        for art, _fx, _palette in slides:
            console.print(art, style=f"bold {ACCENT}", highlight=False)
            console.print()
        return
    try:
        with fullscreen():
            for art, fx, palette in slides:
                play(fx(art, palette))
                time.sleep(2)
    except KeyboardInterrupt:
        pass


# ============================================================ 4. POSTER TEMPLATES (don't edit; call them with text)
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


# ============================================================ 5. EFFECTS (paste more fx_* from the terminal-text-effects skill)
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

def fx_burn(text, colors):           # text burns in with fire         ~6 s
    e = Burn(text)
    e.effect_config.final_gradient_stops = colors
    return e

def fx_unstable(text, colors):       # shakes, explodes, reassembles   ~4 s
    e = Unstable(text)
    e.effect_config.unstable_color = Color("ff0000")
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

def fx_vhstape(text, colors):        # VHS glitch                      ~4 s
    e = VHSTape(text)
    e.effect_config.total_glitch_time = 150
    e.effect_config.final_gradient_stops = colors
    return e


FX = {name[3:]: fn for name, fn in globals().items() if name.startswith("fx_")}   # {"beams": fx_beams, ...}
PALETTES = {
    "synthwave": PALETTE,
    "fire": (Color("ffdd00"), Color("ff6a00"), Color("ff0040")),
    "gold": (Color("b8860b"), Color("ffd700"), Color("fff8dc")),
    "ice": (Color("e0ffff"), Color("87cefa"), Color("4169e1")),
}


def make_poster(kind: str, box: str | None = None) -> str:
    """Build one poster of the given kind from the text lists in section 2."""
    if kind == "title":
        return title_card(random.choice(WORDS), random.choice(SLOGANS), box=box)
    if kind == "decree":
        title, lines = random.choice(DECREES)
        return decree(title, lines, footer=f"★ {APP.upper()} ★", box=box or "DOUBLE")
    if kind == "emblem":
        word, symbol = random.choice(EMBLEM_WORDS)
        return emblem(word, symbol, random.choice(SLOGANS))
    if kind == "stack":
        return stack(random.choice(STACKS), box=box)
    if kind == "headline":
        return headline(*random.choice(HEADLINES), dateline=time.strftime("%d %B %Y").upper())
    if kind == "stat":
        return stat(*random.choice(STATS), box=box or "HEAVY")
    if kind == "quote":
        return quote(*random.choice(QUOTES), box=box or "ROUNDED")
    level, text, details = random.choice(NOTICES)
    return notice(level, text, details=details, box=box or "HEAVY")


KINDS = ["title", "decree", "emblem", "stack", "headline", "stat", "quote", "notice"]
BOXES = ["DOUBLE", "HEAVY", "ROUNDED", "SQUARE", "DOUBLE_EDGE", "HEAVY_EDGE", "ASCII"]


# ============================================================ 6. THE CLI GROUP (must come BEFORE every @cli.command)
@click.group(invoke_without_command=True, context_settings={"help_option_names": ["-h", "--help"]})
@click.rich_config(
    {
        "theme": THEME,
        "text_markup": "rich",
        "header_text": f"[bold {ACCENT}]★ {APP}[/] [dim]v{VERSION}[/]  [{ACCENT2}]{TAGLINE.lower()}[/]",
        "footer_text": f"[dim]Global options go [bold]before[/] the command: [bold]{APP} --no-anim show[/][/]",
        "errors_suggestion": f"Global options go before the command ([bold]{APP} --no-anim show[/]). Try [bold]{APP} --help[/].",
    }
)
@click.version_option(VERSION, "--version", "-V", prog_name=APP)
@click.option("--no-anim", is_flag=True, envvar="HYPE_NO_ANIM", show_envvar=True, help="Skip all animations.")
@click.option("--seed", type=int, default=None, help="Random seed (same seed = same posters).")
@click.pass_context
def cli(ctx: click.Context, no_anim: bool, seed: int | None) -> None:
    """[bold]hype[/] prints animated motivational posters."""
    ctx.obj = {"no_anim": no_anim}
    if seed is not None:
        random.seed(seed)
    if ctx.invoked_subcommand is None:
        show(ctx, fx_beams(title_card(APP.upper(), TAGLINE), PALETTE))
        console.print(f"\n Run [bold {ACCENT}]{APP} --help[/] to see the commands.\n")


# ============================================================ 7. COMMANDS (each one: @cli.command, then the function)
@cli.command("show", aliases=["rally"])
@click.option("--count", "-n", type=click.IntRange(1, 8), default=4, show_default=True, help="How many posters.")
@click.pass_context
def show_cmd(ctx: click.Context, count: int) -> None:
    """Fullscreen slideshow of posters, then a summary."""
    kinds = random.sample(KINDS, k=count)                                  # sample = no repeats
    effects = random.sample(list(FX), k=count)
    slides = [(make_poster(k), FX[e], random.choice(list(PALETTES.values()))) for k, e in zip(kinds, effects)]
    slideshow(ctx, slides)

    # after the show: back in the normal terminal, print the "receipt" with Rich
    table = Table(title="Tonight's programme", title_style=f"bold {ACCENT}", box=rbox.SIMPLE_HEAVY,
                  row_styles=["", "dim"])
    table.add_column("#", justify="right", style="bold")
    table.add_column("Poster")
    table.add_column("Effect", style=ACCENT2)
    for i, (k, e) in enumerate(zip(kinds, effects), 1):
        table.add_row(str(i), k, e)
    console.print(table)
    console.print(Panel.fit(f"[bold green]Show complete.[/] {random.choice(SLOGANS).capitalize()}", border_style="green"))


@cli.command()
@click.argument("kind", type=click.Choice(KINDS), help="Which poster template.")
@click.option("--effect", "-e", type=click.Choice(list(FX)), default=None, help="Animation (default: random).")
@click.option("--palette", "-p", type=click.Choice(list(PALETTES)), default="synthwave", show_default=True, help="Colors.")
@click.option("--box", "-b", type=click.Choice(BOXES), default=None, help="Frame style (where the poster has one).")
@click.pass_context
def poster(ctx: click.Context, kind: str, effect: str | None, palette: str, box: str | None) -> None:
    """Show one poster inline."""
    fx = FX[effect] if effect else random.choice(list(FX.values()))
    show(ctx, fx(make_poster(kind, box), PALETTES[palette]))


@cli.command(aliases=["s"])
@click.argument("text", nargs=-1, required=True, help="1-3 words for the giant letters.")
@click.option("--tagline", "-t", default="", help="Small line under the big text.")
@click.option("--effect", "-e", type=click.Choice(list(FX)), default="slide", show_default=True, help="Animation.")
@click.pass_context
def say(ctx: click.Context, text: tuple[str, ...], tagline: str, effect: str) -> None:
    """Show your own TEXT in giant letters."""
    show(ctx, FX[effect](title_card(" ".join(text).upper(), tagline.upper()), PALETTE))


@cli.command()
@click.option("--fast", is_flag=True, help="Skip the dramatic pauses.")
def report(fast: bool) -> None:
    """Fake team report: spinner, progress bars and a table."""
    with console.status(f"[bold {ACCENT2}]Counting commits...", spinner="dots"):
        time.sleep(0.2 if fast else 1.0)
    metrics = ["morale", "coffee", "tests", "uptime"]
    with Progress(SpinnerColumn(), TextColumn("[bold]{task.description}"), BarColumn(complete_style=ACCENT),
                  TextColumn("{task.percentage:>3.0f}%"), console=console) as progress:
        for m in metrics:
            task = progress.add_task(m, total=20)
            for _ in range(20):
                time.sleep(0.003 if fast else 0.02)
                progress.advance(task)
    table = Table(box=rbox.ROUNDED, border_style="bright_black", header_style=f"bold {ACCENT}")
    table.add_column("Metric")
    table.add_column("Score", justify="right")
    for m in metrics:
        table.add_row(m, f"[green]{random.randint(80, 100)}%[/]")
    console.print(table)


# ============================================================ 8. RUN
if __name__ == "__main__":
    cli()
```

Run it: `uv run app.py`, `uv run app.py --help`, `uv run app.py show`, `uv run app.py --no-anim show -n 3`,
`uv run app.py poster decree -e burn -p fire -b HEAVY`, `uv run app.py say ship it -t "friday is fine"`, `uv run app.py report`.

How to adapt it (in this order):
1. **Section 2:** rename `APP`, `TAGLINE`, `THEME`, set `PALETTE` + `ACCENT` (same hex twice: `Color("ff6ec7")` for TTE, `"#ff6ec7"` for Rich).
   Replace the text lists with your own jokes/slogans. Keep the list shapes: `DECREES` = `(title, [lines])`, `STATS` = `(number, label, caption)`, etc.
   Short text looks best: giant words 1-3 words, slogans ≤ 50 chars.
2. **Theme**: red/aggressive `red1-modern` or `red2-nu`, calm `nord-modern`, retro `yellow1-robo`, neon `dracula-modern`, gold `star-modern`.
3. **Palettes**: replace `PALETTES` with era palettes from the terminal-text-effects skill (`CONSTRUCTIVIST`, `VINTAGE_PRINT`, `ART_DECO`, ...).
   Use the same hex codes in `ACCENT`/`ACCENT2`.
4. **More effects**: paste extra `fx_*` functions from the terminal-text-effects skill into section 5 and add their import to section 1.
   `FX` picks up every `fx_*` function automatically.
5. **New command**: add it in section 7 below the group: `@cli.command()` + `@click.pass_context` + `def name(ctx: click.Context, ...)`,
   then `show(ctx, fx_x(template(...), PALETTE))` for one poster or `slideshow(ctx, [(poster, fx, palette), ...])` for a show.
   Python names that clash (`show`, `list`, `print`) get an explicit command name: `@cli.command("show")` on `def show_cmd`.
6. **Never** draw boxes/banners by hand and never call `pyfiglet.figlet_format` directly: use the 8 templates
   (`title_card`, `decree`, `emblem`, `stack`, `headline`, `stat`, `quote`, `notice`). Knobs (`size`, `box`, `symbol`, `side`, `sizes`, `rule`, `footer`)
   are documented in Recipe 4 of the terminal-text-effects skill.

## Rich styling toolkit (copy for great-looking output)

```python
from rich import box
from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

console = Console()


def gradient_text(text: str, start: str = "ff0000", end: str = "ffd700") -> Text:
    """Rich Text that fades from one hex color to another, letter by letter."""
    a = [int(start[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(end[i:i + 2], 16) for i in (0, 2, 4)]
    out = Text()
    for i, ch in enumerate(text):
        f = i / max(len(text) - 1, 1)
        r, g, bl = (round(x + (y - x) * f) for x, y in zip(a, b))
        out.append(ch, style=f"bold #{r:02x}{g:02x}{bl:02x}")
    return out


console.print(Rule("[bold red]★ BULLETIN ★[/]", style="red"))
console.print(Align.center(gradient_text("THE FUTURE IS NOW")))
console.print(
    Panel(
        Text.from_markup("[bold yellow]Line one, centered.[/]\n[dim]Line two, also centered.[/]", justify="center"),
        title="[bold]TITLE[/]",
        subtitle="[dim]subtitle[/]",
        box=box.DOUBLE,
        border_style="red",
        padding=(1, 4),
    )
)
console.print(Columns([Panel("[bold]42[/]\n[dim]tasks[/]", border_style="red"), Panel("[bold]7[/]\n[dim]errors[/]", border_style="yellow")]))
table = Table(box=box.SIMPLE_HEAVY, header_style="bold yellow", row_styles=["", "dim"])
table.add_column("#", justify="right")
table.add_column("Name")
table.add_row("1", "first")
table.add_row("2", "second")
console.print(table)
```

- `box.` styles: `ROUNDED` (soft), `DOUBLE` (official/formal), `HEAVY` (bold), `SIMPLE_HEAVY` (clean tables), `MINIMAL`, `ASCII`.
- **Center multi-line text in a panel** with `Text.from_markup(..., justify="center")`. `Align.center` centers a single line or whole block.
- `Rule("title")` = a full-width divider line with a title.
- Spinner names for `console.status(..., spinner=...)`: `dots`, `line`, `bouncingBar`, `earth`, `moon`, `clock`, `aesthetic`, `star`.
- Pause for drama: `time.sleep(0.4)` between prints. `console.print(..., style="bold red")` styles the whole line.
- Emoji are fine in Rich (`console.print("🚀 done")`), but not inside TTE animations.

## Export help as SVG/HTML (for READMEs and docs)

```bash
uvx --from 'rich-click>=1.9,<2' rich-click -o svg  mycli.py --help > help.svg
uvx --from 'rich-click>=1.9,<2' rich-click -o html mycli.py --help > help.html
uvx --from 'rich-click>=1.9,<2' rich-click mypackage.cli:main --help   # module:function also works
```

## Make an existing click app pretty without editing it

```python
from rich_click.patch import patch
patch()                       # must run BEFORE the third-party CLI is imported
from some_tool.cli import main
main()
```
Or from the shell: `uvx --with flask --from 'rich-click>=1.9,<2' rich-click -t star-slim flask --help`.

## Common mistakes

| Wrong | Right |
|-------|-------|
| `import click` + `import rich_click` | only `import rich_click as click` |
| `[bold]` shows up literally | add `"text_markup": "rich"` to `rich_config` |
| `@click.rich_config(theme="nord-modern")` | `@click.rich_config({"theme": "nord-modern"})` (a dict) |
| `"theme": "nord"` or `"theme": "modern"` | full name `"nord-modern"` |
| theme names like `"monokai"`, `"dark"` | only the palettes and formats listed above |
| `from rich_click import RichCommand` + `cls=RichCommand` | not needed. `import rich_click as click` does it |
| `click.rich_click.OPTION_GROUPS = {...}` (old dict API) | use `panel="..."` / `@click.option_panel(...)` |
| `--help` stuck alone in "Options" | `@click.help_option("--help", "-h", panel="...")` |
| `typer` + `rich_click.patch.patch_typer()` | typer already has rich help. Don't mix them |
| `NameError: name 'cli' is not defined` | define `def cli` (the group) **above** every `@cli.command()` |
| `app.py show --no-anim` → `No such option` | group options go first: `app.py --no-anim show` |
| `NameError: name 'Table'` / `Panel` / `Text` | copy the whole import block of Recipe 3, even unused lines |
| `def show_cmd` shows up as `show-cmd` | `@cli.command("show")` |
| Rich `style=Color("ff0000")` / TTE `Color("#ff0000")` mixups | Rich takes `"#ff0000"` strings, TTE takes `Color("ff0000")` |
| `ctx.obj["no_anim"]` → `TypeError: 'NoneType'` | the group must set `ctx.obj = {...}` and commands need `@click.pass_context` |
| `fx_beams(title_card(WORD, TAG), box="HEAVY")` → `TypeError: fx_beams() got an unexpected keyword argument 'box'` | template kwargs go on the **template**, the palette goes on the effect: `fx_beams(title_card(WORD, TAG, box="HEAVY"), PALETTE)` |
