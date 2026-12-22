---
name: node-ts-checks
description: Runs the checks of a Node / TypeScript / Vite / Electron project. Use in repositories with a package.json before committing JavaScript or TypeScript changes.
---

# Node / TypeScript checks

1. Read AGENTS.md and README first: their commands win over this list.
2. Use the lockfile's package manager (`npm ci` with package-lock.json) and never edit the lockfile by hand.
3. Run the scripts that exist in package.json, in this order: `lint`, `typecheck` (or `tsc --noEmit`), `test`, `build`. Do not invent scripts.
4. Do not commit `node_modules`, `dist` or build output unless the repository already tracks them.
5. Electron: keep privileged code in the main process, expose only what is needed through the preload bridge.
6. Report what ran and what failed or was skipped.
