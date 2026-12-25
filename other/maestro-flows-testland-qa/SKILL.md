---
name: maestro-flows
description: "Use for any question or task about Maestro, even writing one short flow, or a mobile UI test format that product managers and other non-engineers can read and edit: .maestro/*.yaml with tapOn, inputText, assertVisible and swipe, for iOS, Android, Flutter, React Native and web, with nested flows and JavaScript hooks."
---

# maestro-flows

## Overview

[mae]: https://docs.maestro.dev/
[mae-install]: https://docs.maestro.dev/maestro-cli/how-to-install-maestro-cli
[mae-gh]: https://github.com/mobile-dev-inc/maestro
[mae-test]: https://github.com/mobile-dev-inc/maestro/blob/main/maestro-cli/src/main/java/maestro/cli/command/TestCommand.kt
[mae-env]: https://github.com/mobile-dev-inc/maestro/blob/main/maestro-orchestra-models/src/main/java/maestro/orchestra/util/Env.kt
[mae-zip]: https://github.com/mobile-dev-inc/maestro/blob/main/scripts/install.sh

Maestro automates mobile and web UI from declarative YAML flows (per
[maestro-docs][mae]). The flow file is the artifact - no compile step, no
language runtime to set up.

## When to use

- A team needs cross-platform mobile UI tests with the lowest
  setup ceremony.
- Non-engineers (PMs, designers) need to write or read tests - 
  YAML is more accessible than Swift / Kotlin / JS.
- The product spans iOS + Android (and optionally Flutter / RN /
  web).
- Existing Detox / Appium suites would be overkill for the test
  count (5-30 critical flows).

If the team needs deep gray-box hooks (per-component intercepts),
`detox-testing` (RN) or framework-specific
unit/widget tests cover that better.

## Step 1 - Install Maestro CLI

Maestro needs Java 17 or later. Install the CLI as the official
[install page][mae-install] describes for macOS, Linux or Windows (the
[Maestro README][mae-gh] links it, accessed 2026-12-19), then check it:

```bash
java -version      # 17 or later
maestro --version
```

Cross-platform: macOS, Linux, Windows (WSL recommended).

## Step 2 - Author a flow

```yaml
# .maestro/cart-flow.yaml
appId: com.example.app
---
- launchApp
- tapOn: "Sign in"
- inputText: "qa-test@example.com"
- tapOn: "Password"
- inputText: "test-password"
- tapOn: "Continue"
- assertVisible: "Welcome"
- tapOn: "Add to cart"
- assertVisible:
    text: "Cart"
    enabled: true
- tapOn: "Cart"
- assertVisible: "1 item"
- tapOn: "Checkout"
```

The file is YAML with `appId` declaration + `---` separator + a
list of commands. Commands map directly to user actions.

## Step 3 - Common commands

| Command           | Purpose                                                     |
|-------------------|-------------------------------------------------------------|
| `launchApp`       | Start the app fresh                                          |
| `tapOn: "<text>"` | Tap an element with visible text                             |
| `tapOn: { id: "..." }` | Tap by accessibility ID                                |
| `inputText: "..."`| Type text into the focused field                             |
| `assertVisible: "..."` | Assert element is visible                              |
| `assertNotVisible: "..."` | Assert element is NOT visible                       |
| `swipe: { direction: UP }` | Swipe                                              |
| `scrollUntilVisible: { element: { text: "..." } }` | Scroll until found |
| `back`            | Press back / navigate back                                   |
| `pressKey: ENTER` | Synthesize a hardware key                                    |
| `takeScreenshot`  | Capture screenshot to artifact dir                            |
| `runFlow: "<other.yaml>"` | Compose flows                                       |
| `evalScript: "<js>"` | Run JavaScript for complex conditions                    |

## Step 4 - Flow modularity

```yaml
# .maestro/login.yaml
appId: com.example.app
---
- launchApp
- tapOn: "Sign in"
- inputText:
    text: ${EMAIL}     # parameter, passed at run time with -e EMAIL=...
- tapOn: "Password"
- inputText: ${PASSWORD}
- tapOn: "Continue"
- assertVisible: "Welcome"
```

```yaml
# .maestro/cart-flow.yaml
appId: com.example.app
---
- runFlow: "login.yaml"
- tapOn: "Add to cart"
- assertVisible: "1 item"
```

The `runFlow` composition keeps shared paths (login, navigation)
DRY across the test suite.

## Step 5 - JavaScript hooks for complex conditions

```yaml
- evalScript: |
    output.timestamp = new Date().toISOString();

- inputText: ${output.timestamp}
- tapOn: "Save"

# Conditional flow
- runFlow:
    when:
      visible: "Onboarding"
    file: "skip-onboarding.yaml"
```

`evalScript` reads + writes to an `output` object that subsequent
commands can reference. `when` makes commands conditional.

## Step 6 - Run

```bash
# Single flow
maestro test .maestro/cart-flow.yaml

# Whole directory
maestro test .maestro/

# With parameters for ${EMAIL} / ${PASSWORD}
maestro test -e EMAIL=qa-test@example.com -e PASSWORD="$QA_PASSWORD" .maestro/
```

Maestro passes only `-e KEY=VALUE` values, and shell variables whose
names start with `MAESTRO_` (read as `${MAESTRO_EMAIL}`), into a flow.
A plain `EMAIL=... maestro test` leaves `${EMAIL}` unset
([TestCommand.kt][mae-test], [Env.kt][mae-env] `withInjectedShellEnvVars`,
accessed 2026-12-19).

Verify: `maestro test` exits non-zero if any command fails. If it does,
Maestro writes a screenshot of the failing screen to its output dir - use it
to fix the failing `tapOn` / `assertVisible` target, then re-run before
moving on.

## Step 7 - Studio for visual authoring

```bash
maestro studio
```

Opens a desktop app showing the connected device + an inspector for
each tapped element. Click an element → Studio generates the
corresponding YAML command. For non-engineers, this dramatically
shortens the authoring loop.

## Step 8 - CI integration

Run `maestro test .maestro/` in an Android emulator job and an iOS
simulator job. Install the pinned CLI release in its own step and add
its `bin/` to `$GITHUB_PATH`: the emulator action runs each `script`
line as a separate command, so an `export PATH=...` line there doesn't
reach the next line. The full GitHub Actions workflow is in
[references/ci-workflow.md](references/ci-workflow.md).

Verify: `maestro test` exits non-zero on any flow failure, so a failing flow
fails the job. Upload Maestro's screenshot output as a build artifact (e.g.
`actions/upload-artifact`) so batch failures are debuggable without a local
re-run.

For matrix runs across N devices in parallel, use Maestro Cloud
(per [maestro-docs][mae]) - handles farm-side parallelism without
local emulator orchestration.

## Anti-patterns

| Anti-pattern                                                         | Why it fails                                                              | Fix |
|----------------------------------------------------------------------|---------------------------------------------------------------------------|-----|
| `tapOn` text that's translated                                        | Tests fail in non-English locales.                                        | Use `tapOn: { id: "..." }` for stable lookups. |
| One mega-flow with 100 steps                                          | Failure mid-flow obscures cause; reruns repeat all 100 steps.            | Modularize via `runFlow` (Step 4). |
| Hard-coded credentials in YAML                                        | Secrets in git.                                                           | `-e VAR=...` parameters (or `MAESTRO_`-prefixed env vars) + `${VAR}` interpolation (Steps 4 and 6). |
| `evalScript` for everything (writing tests in JS via YAML)            | Defeats Maestro's YAML simplicity.                                        | Use `evalScript` only for genuinely complex conditions. |
| `swipe` without direction / verification                              | Swipes vary per platform; visible state may not change.                   | `assertVisible` after swipe to confirm state changed. |
| Skipping `appId` declaration                                          | Maestro can't tell which app to drive; ambiguous failures.               | Always declare `appId` (Step 2). |

## Limitations

- **No deep state inspection.** Maestro is UI-level; for assertions
  on app internals (Redux state, network calls), gray-box frameworks
  (`detox-testing`) fit better.
- **Per-platform UI quirks.** Same YAML may behave differently
  iOS vs Android (toast positioning, keyboard interaction);
  per-platform branching via `evalScript` may be needed.
- **Limited debugging tools.** Failure debugging relies on
  screenshots + studio replay; less rich than IDE-debugger
  integration.
- **Cloud features behind Maestro Cloud.** Parallel matrix runs +
  per-device farms are paid (per [maestro-docs][mae]).

## References

- [mae][mae] - Maestro overview: YAML flows, three-component model
  (CLI / Studio / Cloud), modular learning path.
- [Install page][mae-install], [Maestro README][mae-gh],
  [TestCommand.kt][mae-test], [Env.kt][mae-env], [install.sh][mae-zip]
  (accessed 2026-12-19) - install, Java 17, `-e` parameters and
  `MAESTRO_` variables, release zip.
- [references/ci-workflow.md](references/ci-workflow.md) - full GitHub
  Actions workflow (Android emulator and iOS simulator jobs).
- `detox-testing`,
  `appium-testing` - alternative
  cross-platform frameworks with deeper hooks.
- `xcuitest-suite`,
  `espresso-suite` - native
  alternatives for single-platform.
