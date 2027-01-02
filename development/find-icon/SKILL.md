---
name: find-icon
description: Find, add, or swap an icon or logo for a brand, product, vendor, file type, or UI concept.
argument-hint: "<brand|product|concept>..."
---

## Context

Existing icon registry directories: !`out=$(find . -name node_modules -type d -prune -o -type d -iname icons -print 2>/dev/null | head -5); echo "${out:-(none)}"`

Package.json files declaring lucide-react: !`out=$(find . -name node_modules -type d -prune -o -name package.json -print 2>/dev/null | xargs grep -l lucide-react 2>/dev/null | head -5); echo "${out:-(none)}"`

Installed lucide-react version: !`node -e "console.log(require('lucide-react/package.json').version)" 2>/dev/null || echo "(not installed)"`

## Instructions

**The one rule: an icon exists only once you have seen it at its source.** A name or a path typed from memory can build and still render as nothing. Before reporting, open [examples/delivery.md](examples/delivery.md), and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **List the targets** from `$ARGUMENTS`, or from the conversation when it is empty.
2. **Search the sources for each target**, in this order, with the commands in [references/sources.md](references/sources.md).

   | Target | Sources, in order |
   |---|---|
   | UI concept or generic file type | lucide |
   | AI model, provider, or agent brand | lobe-icons, then the vendor |
   | Any other brand | svgl, simple-icons, then the vendor |

   The vendor means its own repository first, then its official site.
3. **Prove the icon exists before writing code.** Search the source's listing instead of guessing a path, because file names often differ from product names (`ai_zed`, `hermesagent`). For a lucide pick, confirm the export in the installed lucide-react version, whatever upstream docs show.
4. **Deliver it in the repository's form.**
   - A UI glyph is a lucide-react import.
   - A brand mark is a vendored component in the detected registry, following its component pattern, or in `components/icons/<name>.tsx` when there is none. Move the path data from the fetched SVG by script, because retyping a long path corrupts it.
   - A mono mark uses `fill="currentColor"` and takes its size from `className`, so that it interchanges with lucide icons. A color mark keeps its official brand colors.
   - A slot that accepts both local and lucide icons is typed `React.ComponentType<{ className?: string }>`, not `LucideIcon`.
   - When no canonical mark exists anywhere, say so and reuse the closest parent brand's glyph or a neutral placeholder.
5. **Verify** with the repository's typecheck (`npx tsc --noEmit` when it has no narrower script), because esbuild-based builds let a missing icon through. Then run the build, and render the result when a dev server and browser tooling are available.
6. **Report** a table with one row per target: target, source, icon identifier, and delivery form. Add a one-line rationale for each UI concept pick. For a proposal, name the checks that will prove the imports and rendering when the implementation is available.

### Rules

- Never substitute text, an emoji, or punctuation for an icon.
- Never wrap an icon in a background chip.
