---
name: personal-design
description: "The maintainer's personal design system (one taste with principles, patterns and reject rules, plus the values and components of each platform: web and Electron, iPhone and iPad in SwiftUI or React Native, native Mac), read before building, reviewing, or redesigning a UI whose DESIGN.md extends skill:personal-design or when the user asks for a UI in the maintainer's style."
argument-hint: "[build|review|learn] [surface or path]"
metadata:
  requires: "design-system"
---

## Context

Product design files: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | xargs grep -oE '^extends:.*skill:personal-(design|web|ios|macos).*' /dev/null 2>/dev/null | head -8); echo "${out:-(no DESIGN.md extends this skill)}"`

Sibling products: !`root=$(git rev-parse --show-toplevel 2>/dev/null || pwd -P); out=$(find "$(dirname "$root")" -mindepth 2 -maxdepth 4 -name DESIGN.md -not -path "$root/*" -not -path '*/node_modules/*' -not -path '*/worktrees/*' 2>/dev/null | xargs grep -lE '^extends:.*skill:personal-(design|web|ios|macos)' 2>/dev/null | xargs -r ls -t 2>/dev/null | head -8 | tr '\n' ' '); echo "${out:-(none beside this checkout)}"`

Source files: !`f=$(git ls-files 2>/dev/null); echo "$(printf '%s\n' "$f" | grep -cE '\.(tsx|jsx|vue|svelte)$') component, $(printf '%s\n' "$f" | grep -cE '\.css$') css, $(printf '%s\n' "$f" | grep -cE '\.swift$') swift"`

Platform packages: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(package\.json|Package\.swift|project\.yml)$' | xargs grep -ohE '"(electron|@tauri-apps/api|react-native|expo|@mokiea/(react|preact|vue|solid|svelte|web-components|tokens))"|SheerUI' /dev/null 2>/dev/null | sort -u | tr '\n' ' '); echo "${out:-(none)}"`

## Instructions

**The one rule: design each surface for this product's data and room, never as a template filled in line by line.** A great run says what makes the surface specific to its product, draws it in the product's own style with the platform's gifts on top, and keeps every fact people relied on. Before reporting, open the example of the platform ([web](examples/web.md), [ios](examples/ios.md), [macos](examples/macos.md)), and check the run against [examples/rejected.md](examples/rejected.md).

### Platforms

The taste is one file. Each platform adds its own, and only the files of the platforms the change reaches are read.

| Platform | Covers | Read in this order | `DESIGN.md` says |
| --- | --- | --- | --- |
| web | Browser apps, and desktop apps on a web stack (Electron, Tauri, a webview shell) | [taste.md](references/taste.md), [web.md](references/web.md) | `extends: skill:personal-design/web` |
| ios | iPhone and iPad apps in SwiftUI or React Native | [taste.md](references/taste.md), [swift.md](references/swift.md) for SwiftUI, [ios.md](references/ios.md) | `extends: skill:personal-design/ios` |
| macos | Native Mac apps in SwiftUI | [taste.md](references/taste.md), [swift.md](references/swift.md), [macos.md](references/macos.md) | `extends: skill:personal-design/macos` |

- The product's `DESIGN.md` decides the platform. Without one, the code that draws the surface decides, never the machine it runs on, so an Electron window on a Mac is web and takes the Mac file only as a reference for its window.
- A product on several platforms has one `extends:` line for each. A surface drawn on two of them is designed for each.
- An older file may say `skill:personal-web-design`, `skill:personal-ios-design` or `skill:personal-macos-design`. Read it as the platform it names, and bring the line up to date when you are authorized to change that file.

### Process

1. **Parse `$ARGUMENTS`**: `build` a surface, `review` one, or `learn` from a correction. With no mode, take it from the conversation. A review is read-only. When another skill calls this one for design decisions, return the brief to it and let it own implementation and verification.
2. **Read the product's `DESIGN.md`** from the Context, the nearest one to the touched files when several exist: its scope, places, token source or component package, overrides, exemplars, checks, and recorded corrections. A repository with no such file is a new product: say so, read the sibling products of the same platform from the Context (most recently changed first) or the one the user names, and apply this system.
   - Never invent a token source for a product without one.
   - For a design question, state which values are shared defaults and which are product overrides.
   - When you are authorized to change the design system and its rules sit in an `AGENTS.md`, move them into a new `DESIGN.md` that extends this skill and leave a one line pointer behind.
3. **Read the platform's files from the table, whole.** Skip one you already read whole in this task if it has not changed. Never carry a value over from memory or another product.
   - A product built on a kit (mokiea on the web, SheerUI in Swift) takes its values and components from the kit. The principles, patterns and reject rules here still decide what the surface is and which part fits.
4. **Write the surface's brief before building**, in a few lines, even when the ask is only a description: what people come to it for, the data it holds and how much of it, the room it has at its narrowest and widest, the pattern chosen for each part with why it fits, and what will make it feel specific to this product. A redesign also lists every fact the surface shows today and keeps each one.
   - For layout work, identify which elements belong together, which boundary separates independent tasks, and who owns each inset. Check that the same relationships survive wrapping, and give exact before and after distances for the affected edges.
   - On iOS, write the product's places first, with the question each answers and how often people visit it in this app, then the move chosen for navigation, settings and each list. Keep the switches between regularly visited peers visible, put occasional settings one control away, draw the header and navigation in the product's style, and name what system behavior adds.
5. **For a direct request, run only the stages that apply, each once.** `build-ui` when installed builds from the brief and owns the render check (`verify-ui` when installed, for a web surface). `review-ui` when installed reviews against the system, running the patterns in [references/checks.md](references/checks.md) over the diff when the product has not built them as checks. Where the skill for a stage is missing, apply the "Before calling a surface done" lists of the references directly.
6. **For `learn`, write the maintainer's correction into the product's `DESIGN.md`** through `design-system`'s learn mode, worded as the maintainer said it, never into memory or a conversation note.
   - A correction to a shared component package goes into that package, and is run on every product that uses it before it ships.
   - A correction that contradicts a line of this skill wins in the product at once, and the report names that line, because otherwise this skill keeps prescribing the look the maintainer rejected.
   - Once a second product has received the same correction, or the maintainer says it holds everywhere, propose promoting it into this skill's references and quote both corrections: into taste.md when it holds on every platform, else into the platform's file. The maintainer decides. A promotion is an edit to the maintainer's ai-reference checkout, shipped as a release, that names no product, path, or token file.
7. **Report** the platform, the product file and references read, the brief, every default changed and why, the code that breaks a principle with the principle it breaks, and any correction routed in step 6.
