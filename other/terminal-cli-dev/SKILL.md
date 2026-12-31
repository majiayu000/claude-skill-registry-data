---
name: terminal-cli-dev
description: "Design terminal UIs and CLI commands, flags and help. Triggers: TUI, 终端界面怎么做, 子命令, flag, help 文案, 退出码, 进度, 快捷键, 命令面板. Coding the tool → its language's dev skill."
---

# Terminal CLI Dev

Use this skill for everything a user sees or types in a terminal: command-line tools, console workflows and full-screen text interfaces (TUIs). It covers two things:

- **The contract with the user.** This skill owns the whole command/subcommand/flag/default/help/output/exit/action/confirmation/progress/recovery contract.
- **How to build it.** ANSI output, PTYs, keyboard input, terminal capabilities, and tests in a real terminal.

A command is a terminal surface even when it emits only plain text and never enters an alternate screen.

After you change code or tests, check your own work, then invoke `code-review` automatically before completion.

## Which other skills to load

- **The language of the tool.** The skill for the language owns the parser, the libraries and the internals. Skip only parser/library/tooling internals owned by a language skill ("用 Python 写个命令行工具" → python-service-dev, Go CLI → go-microservice-dev, Node.js CLI → nodejs-service-dev) that provably preserve every user-facing command tree, default/action path, help/output/exit behavior, confirmation, progress, and recovery path. If user-visible semantics change, load both skills. That includes exit codes, defaults and recovery, not only what is printed.
- **Design** → `product-ui-ux-design`, before or while you write code for the terminal surface. It covers hierarchy, density, interaction, copy, states, accessibility, consequences, recovery and acceptance.
- **Work that spans product intent, design, implementation, testing, release or a postmortem** → `product-rd-workflow` first.
- **A defect** → `defect-diagnosis` first: broken rendering, input bugs, flicker, problems with selection, copying or resizing, unreadable colors, flaky terminal tests.
- **Test layers** → `testing-strategy` decides between unit, snapshot, PTY, integration and real-terminal tests. How to do them in a terminal stays here.
- **Telemetry and log schemas** → `platform-observability`.
- **Rollout** of changed defaults, migrations of saved settings, or capability fallbacks → `platform-release-engineering`. Do not assume that it covers installers, updaters or package distribution for CLIs, unless it says so explicitly.

Web browsers, mobile apps, mini-programs, backend services and product design judgment are out of scope.

## Before you edit

Plan first, so that somebody can review the change. How much depends on the risk:

- **A small copy or formatting change:** a short note is enough.
- **A new command, subcommand or flag path, a changed default, an interactive surface, a renderer, an input mode, a change in terminal capabilities, a high-risk action, release behavior or a bug fix:** write down the scenarios, the target terminals, the verification commands and the stop conditions.

The repository's `AGENTS.md` files are part of the deliverable. If a change moves a stable boundary, a generated surface, a workflow or a directory convention, update the nearest `AGENTS.md` in the same MR and keep `AGENTS.md` coverage up to date. The spec / repo-contract sync gate in `product-rd-workflow` describes how.

## Core Workflow

### 1. Classify the surface

- **Kind:** one-shot output, interactive prompt, full-screen TUI, embedded terminal panel, log or status stream, diff or code viewer, installer or updater, or the display of a background task
- **Input:** output only, keyboard input, mouse and selection, PTY-backed, or a mix
- **Output:** plain text, ANSI styles, hyperlinks, alternate screen, preserved scrollback, or dependent on terminal queries

### 2. Define the contract before you code

- **Environments:** supported terminals, shells and operating systems, behavior over a remote connection, when headless (without a TTY) and in CI, and the fallback mode.
- **Capabilities:** whether the feature needs a TTY, raw mode, cursor control, bracketed paste, mouse or focus reporting, hyperlinks, truecolor or control over scrollback. Also say what happens if a capability is missing, turned off by the user, blocked by a multiplexer, passed through a remote shell or unavailable in CI.
- **State:** what owns the input focus, modal overlays, the selection, the scroll position, unseen output, pending operations and recovery after a resize.

**The design record.** For every user-facing terminal/CLI contract change—including command tree, subcommand, flag/default/action path, help/output/exit behavior, confirmation, progress, or recovery—load `../product-ui-ux-design/references/delivery-contract.md` before you code. It defines the Design brief and the test phases, and you need one of its two records:

- the full Design brief + Phase 0. Risky copy or behavior changes always need this one. Map its structure, state and adaptation matrices, behavior and criteria to the screen buffer and its lifecycle. Record the terminal classes, dimensions, input and capability modes, resize, scrollback and selection behavior, and the state that is preserved.
- a valid low-risk copy-only record + lightweight Phase 0. It checks the meaning, accessible text, localization and width, cell extent, and how it renders in the target terminal. It does not need unrelated matrices.

Only parser/library internals that preserve all of those user-visible semantics may mark UI/UX `not-applicable`, and the evidence for that has to be recorded.

Before the first implementation edit, add the canonical `client_entry` defined there: local rule identifier or short quote and implementation decision, target surface/runtime, planned run/capture command, and behavior that must remain unchanged.

### 3. Lay out by terminal cells, not by string length

- Strip ANSI codes, then measure the display width with Unicode-aware logic. Cover combining marks, emoji, East Asian width, zero-width code points, variation selectors and control characters.
- Never cut a grapheme or a wide character in half when you wrap, truncate, slice, highlight, copy or move the cursor. The trailing cell of a wide character must never show up as visible content of its own.
- For interactive surfaces, keep a model of the screen buffer: for each cell the character, style, width, hyperlink, whether it can be selected and whether it continues a soft-wrapped line, plus the damage bounds.
- Treat soft-wrapped rows differently from hard newlines, so that copying returns the logical text and not padded screen rows.

### 4. Handle color and ANSI state deliberately

- Respect settings for no color or reduced color.
- Choose between truecolor, 256 colors and plain text by the actual capability and the user's preference. Environment variables do not tell the whole truth.
- Color must never be the only sign of a state. Important states also need text, a symbol, an underline, inverse video or another readable fallback.
- For overlays such as a selection or search highlights, deliberately strip or replace background and inverse styles. Otherwise, syntax or status colors can make the current target unreadable.
- Reset styles cleanly. They must not leak into other lines, prompts, streamed chunks or restored parts of the screen.

### 5. Treat input, focus and selection as state

- Parse keys and terminal responses separately, so that a response is never mistaken for a keypress.
- Let the active mode govern shortcuts, mouse events, paste, focus, modal priority and text input.
- **Pasting and any other input from the clipboard, configurable keybindings, and modal (vi-like) editing** are state machines, not ordinary text handling or independent shortcuts. Load `references/input-state-machines.md` before you touch any of them. Its rules are obligations, not advice: the parser state for bracketed paste, keymaps bound to a schema and a generation, the semantics of operators, motions and registers, and bounded diagnostics.
- Model a selection as an anchor and a focus, not as a temporary highlight. Preserve the text to be copied even if scrolling moves the selected rows out of the visible buffer.
- Where it applies, select words and lines by Unicode boundaries. Mark gutters, borders, status bars and generated line numbers as not selectable.
- Ignore stale callbacks after a mode change, a resize, an unmount, the end of a stream, an interrupted prompt or a replaced screen.

### 6. Lay out for small terminals

- Define how it behaves at the minimum width and height, how it truncates, the order in which parts collapse, and the non-interactive fallback.
- The main content must be readable before decorative status, help text or side panels get space.
- After a resize, compute the layout again and clamp the scroll position, selection and cursor to valid bounds.
- Clear only the region you mean to clear. Keep the scrollback unless the contract of the command says otherwise, and be careful with clear operations that differ between platforms.
- While output streams, do not move the view of a user who is reading history. Show that there is new output and offer a jump to it.

**Streaming rich text or Markdown into append-only scrollback.** A later token can change how earlier output should look, and scrollback cannot be un-printed. So split the stream into a committed *stable* region and a mutable *tail*, and follow two rules:

- **Never commit content that may still change to an irreversible surface.** Keep it mutable until it is stable.
- **Sanitize streamed content before you render it.** Strip terminal control sequences or show them as visible text. This is a security boundary: untrusted content must not be able to deceive the user through the terminal.

Load `references/streaming-rich-output.md` before you implement or review such output. It has the full contract: where to commit, what to hold back, limits on the tail and the cost of rendering, the final flush, the defenses against control sequences, imitated interface elements and Trojan-source text, the pacing, and why width must not be baked in.

**Side channels.** Tips, nudges and notices, custom status lines and footers, progress indicators and notifications, terminal and tab titles and other metadata around the output, leases that keep the host awake (wake locks), delay and polling commands, automatic backgrounding of other commands, and shortcuts that send a session to the background are never primary stdout, protocol output, transcript content or proof that something is complete. Load `references/terminal-side-channels.md` before you touch one. It says when each may be used, when it is stale, that it must not steal the focus or pollute copied text, and when to involve `llm-inference-integration`, `platform-observability`, `platform-release-engineering` or `defect-diagnosis`. Diagnostics there contain only categories and counts, never raw content, paths or credentials.

### 7. Optimize without changing behavior

- Use damage bounds, scroll hints, reused buffers, lazy loading of syntax highlighting and bounded caches only if the visible output, the selection, the copied text and the terminal state stay the same.
- Performance shortcuts must not skip marks for non-selectable cells, soft-wrap metadata, style resets, hyperlink state or the spacer cells of wide characters.
- Limit queue sizes, redraw cost and memory growth for long sessions and large output.

### 8. Verify in a real terminal

**Which tests**

- Unit tests for width, wrapping, truncation, ANSI and key parsing, state transitions and capability fallbacks.
- Snapshots of cells or the screen buffer where possible. Snapshots of raw strings alone are not enough for interactive behavior.
- A PTY test, or an equivalent, for raw mode, resizing, key, mouse and paste sequences, terminal responses and the process lifecycle.
- At least one smoke test in a real terminal for visible interactive changes, if lower layers cannot prove color, cursor, scrollback, focus, selection or resizing.

For how to write the test code, choose the matching section from the decision table in `testing-strategy/references/test-code-authoring-patterns.md`. Enable the lint rules that find conditional logic, sleeps and missing assertions in tests: see `testing-strategy/references/fitness-functions.md` §4.1.4, and use the row for your language (Go, Python, JS). In Rust, `clippy::disallowed_methods` can ban sleeps; the other two need a review by an agent.

**Evidence**

- Record the command, terminal class, size, color mode, a screenshot, transcript or PTY recording from before and after, and every unavailable capability with the remediation you attempted.
- **For a UI/UX redesign,** also cover a very narrow or short terminal, the no-color fallback, the keyboard-only path, empty, loading, error and final states, scrollback, what can and cannot be selected and copied, and resizing. Mark each of these as covered or `N/A`. `N/A` needs a one-line reason: a verifiable structural fact, why it makes this dimension unreachable or unchanged, and a pointer that a reviewer can check, such as a file path, a config key or a commit.
- Store evidence where reviewers can open it. First remove tokens, credentials, private paths, secrets in commands and personal data. Remove temporary smoke files and PTY capture helpers before you commit, unless they are intentionally part of the repository.
- Return the complete canonical client-record member defined in `../product-ui-ux-design/references/delivery-contract.md` for testing Phase 1 and the design verdict. It includes the applied rule/decision, affected files/components, preserved behavior, exact command, immutable candidate binding, producer member/version actually exercised, artifacts, tested terminal classes/dimensions/states/input/capability modes, criterion-mapped observations, coverage boundary, and gaps.
- A terminal capture proves only the states it shows. It cannot stand in for a producer member that is not bound. `testing-strategy` first records whether the evidence is sufficient as a whole; then the design owner records the verdict for this candidate.

## Checking a project against a team standard

Report what a tool can check separately from what needs a review.

**A tool can check:**

- Exit codes: 0 on success, non-zero on failure. `os.Exit`, `process.exit` and `sys.exit` only in the entry point, never in the library.
- Streams: primary and machine-readable output on stdout; logs, diagnostics, progress and prompts on stderr.
- `--help`, `--version` and `--json` (or `--plain`) in the parser tree.
- Registered signal handlers, and handling of `NO_COLOR` and `isatty`.
- No hardcoded ANSI escapes outside the rendering module.

**An agent has to review:**

- whether the terminal state is restored on every exit path
- whether capability fallbacks are complete
- whether color is off with `NO_COLOR`, without a TTY, with `TERM=dumb` and with `--no-color`
- whether prompts appear only on a TTY, and `--no-input` is honored
- whether every error says its kind, place, cause and next step (the hard rule below), and whether an unknown cause is reported as unknown
- whether the tests prove behavior in a real terminal, not only string snapshots

Few off-the-shelf linters understand CLIs, so most of this is review plus a few repository checks. `testing-strategy/references/fitness-functions.md` §4.1.3 lists the tools for each language (Go `errcheck` and `forbidigo`, Rust Clippy `print_stdout`, `exit` and `unwrap_used`, Ruff `T201` and `PLR1722`) and the script `client-terminal-ansi-check.py` (rule CB-1), which finds hardcoded ANSI escapes outside an allowlisted rendering module. Prefer a capability-aware terminal library to handwritten escape sequences.

## Hard rules

- Layout is measured in terminal cells, never in string length.
- Do not ship a terminal UI that works in only one color depth, one width or one local shell, unless the product explicitly limits it to that.
- Do not rely on color alone for warnings, errors, the selection, the current match, a disabled state or the confirmation of a destructive action.
- If a change affects the cursor, focus, raw mode, resizing, scrollback, selection or color, do not claim that it is verified by reading the code or by string snapshots.
- Generated decoration, gutters, hidden prompts and status lines must not end up in text that the user copies.
- A refresh must not destroy the scrollback or clear the screen, unless the contract of the command says so and there is a fallback.
- **Always restore the terminal.** It must never stay in raw mode, on the alternate screen, with a hidden cursor, with mouse reporting, bracketed paste, focus reporting or a modified keyboard mode on, or with a changed style. This holds after a normal exit, an error, an interrupt, a termination signal, a crash of a child process, a race during a resize, an unmount, a cancellation by the parent, and recovery from a crash.
- **An error must leave nothing to guess.** Scripts and AI agents act on it without seeing your code, and an agent that gets only "invalid" or "failed" tries changes at random. Every failure, in the text and in the JSON output, gives:
  - a stable code from one list that the tool documents, and whether running the same command again can help;
  - where it failed: the step, and the field, file or outside call;
  - what was wrong: the value found and the value expected. For another program or a service, give its exit code or status together with its own error text, shortened;
  - the next step, as a command that works when copied, if there is one. Quote every value in it for the shell, and make sure that none can be read as an option.

  Never print a secret or personal data, also not from outside error text: name the field and say what is wrong with it. Show control characters and invisible formatting characters as visible text. Where another rule limits what a diagnostic may show, that rule wins, and the error still gives its code. A check reports all the problems it finds in one run; a command that changes something stops at the first failed precondition. If the cause is unknown, say that and name the log; never present a guess as the cause. A catch-all code is a gap in the list: add the code when a real case shows up.
- **Exit quietly if the reader closes the pipe early,** for example with `head` or when the user quits a pager. A write to a closed stdout or stderr raises `EPIPE` or `BrokenPipeError`. Exit with the conventional status and never show a stack trace. In Python, restore the default `SIGPIPE` handling (`signal(SIGPIPE, SIG_DFL)`) or catch `BrokenPipeError` at the top level. In Node.js, catch `EPIPE` or `ERR_STREAM_DESTROYED` from the stream write; resetting the signal is not portable there.
- **Write durable files atomically.** An interrupt (Ctrl-C or `SIGTERM`) or a crash in the middle of a write must not leave a truncated or corrupt file. Write to a temporary file **in the same directory**, flush and close it, then `rename(2)` it onto the target. Across file systems, `rename` fails with `EXDEV`, and a copy is not atomic. On Windows, use `MoveFileEx(..., MOVEFILE_REPLACE_EXISTING)` or the runtime's atomic-replace API. Readers then see either the old file or the complete new one. This rule is about files that the command promises to produce, not about output streamed to stdout.

## References

- `references/input-state-machines.md`: pasting and other clipboard input, configurable keybindings and modal editing. Load it before you touch any of them (step 5).
- `references/streaming-rich-output.md`: streaming rich text or Markdown into scrollback, with the security boundary for untrusted content. Load it before you implement or review such output (step 6).
- `references/terminal-side-channels.md`: tips and notices, status lines, progress and notifications, titles and other metadata around the output, sleep leases, delay and polling commands, automatic backgrounding, and shortcuts that send a session to the background. Load it before you touch any of them (step 6).
