---
name: bring-app-component
description: Copy more of the Endless Studios app's components into the system and give each a Lab page that opens filled, with sample data and dials. Use when asked to bring, import or add app components to the Lab or the system copy, or when an app component's Lab Playground opens blank, code-only or crashes.
---

# Bring an app component into the Lab

The system's `studios/` folder is a copy of the app's `frontend/app/` at one revision. Every copied `.vue` file under `studios/components/` shows in the Lab on its own, but bare: no props, no samples, overlays closed. So bringing a component in has two halves: **copy** the file unchanged, then **promote** it to a component page whose frame fills it. A component counts as done only when its Playground opens filled.

Inputs: the components to bring (or "the next batch", step 1), and a running dev server for the checkout you work in (`node tooling/studio/cli.ts dev status`). System ID `8x5spen6xtvp96a9`; the Lab is at `/lab/8x5spen6xtvp96a9`.

## Steps

1. **Choose the batch.** With no list given, rank the app's component files the copy lacks by how many app files use them at the pinned revision (the `revision` at the top of `studios/README.md`). Count both forms the app uses: an import path (`Generic/inputs/Search.vue`) and Nuxt's auto-imported tag (`<GenericInputsSearch`, `<Search`). Files nothing uses are dead code: leave them out. Also leave out, and name in the report, a file that needs a package the system's `package.json` lacks or a component the app registers globally through a plugin (`Generic/inputs/DateTimeInput.vue` needs `<VueDatePicker>` and `date-fns`): adding a dependency is a decision for a person. Once approved, add it to the system's `package.json` at the app's version (read `frontend/package.json` and `frontend/yarn.lock` at the revision), run `yarn install`, and register a component the app's plugin registers globally in `createStudiosApp` (`libraries/vue-app.ts`), lazily, as `VueDatePicker` is. Take about 12, preferring ones whose imports already resolve in the copy or need one or two small files more. The `copy-from-app.mjs` script (step 2) lists a file's imports and the packages it needs.

   Done when each chosen file has its use count and its list of imports.

2. **Copy each file unchanged, with what it imports.** Run `node src/systems/endless-studios/skills/bring-app-component/scripts/copy-from-app.mjs --dry-run components/<Path>.vue ...` from the checkout's root, read what it would copy and the packages it reports, then run it again without `--dry-run`. It reads the local clone of the private app repository at `C:/Vaults/Endless Access/apps/studio` (`STUDIO_APP` to point elsewhere), which is much faster than `gh api`. It always reads at the copy's revision, because the clone's working tree sits on a feature branch. It writes the bytes unchanged and follows `~/`, `@/` and relative imports transitively: components, `utils/`, `plugins/custom/` helpers, images. It does not see components a plugin registers globally (`<VueDatePicker>`), so read each copied template for tags that are neither Nuxt UI's nor imported. Never mix revisions, and never edit a copied file afterwards.

   Done when every copied file is byte-identical to the revision (`git show <rev>:… | cmp - <file>`) and each of its imports exists under `studios/` or has a stand-in.

3. **Stand in what the preview can't load.** Some imports can't run in the preview document. Give each a stand-in in `runtime/`, registered once, never a change to the copied file:

   | The copied file uses | Stand-in |
   | --- | --- |
   | an auto-imported Nuxt composable or helper | a file in `runtime/` plus one `export` line in `studios/nuxt-shims.ts` |
   | a module by path or package name | a file in `runtime/` plus an `app.aliases` entry in `system.ts`, keyed by the exact specifier |
   | Nuxt's `#ui/types` | already aliased to `runtime/ui-types.ts` |
   | `~/assets/….svg?component` (nuxt-svgo) | nothing: the preview pipeline turns any copied SVG imported with `?component` into a component |
   | a computed import path (`` import(`~/components/SVG/shared/${icon}.vue`) ``) | leave the file out unless an existing stand-in already covers it (`runtime/AdminCard.vue` does for `Leader/Generic/AdminCard`): a stand-in that redraws the component is no longer the app's code |
   | `@vueuse/core` | a stand-in for the composable; never alias the package, which would replace Nuxt UI's copy |
   | a package Nuxt UI itself imports, even for types only (`import type { SortingState } from '@tanstack/vue-table'`) | none: an alias replaces it for Nuxt UI too and breaks its components. Declare the package in the system's `package.json` at Nuxt UI's version instead, like any missing dependency (`@tanstack/vue-table` is declared this way) |
   | a helper the app auto-imports from its `utils/` (`calcTimeBetween`, with no import line) | copy the `utils/` file and export the name from `studios/nuxt-shims.ts`; the copy script can't see it, so read each copied script for names it never imports |
   | a package that bundles its own `package.json` (axios) | an alias to a small stand-in covering only the calls the copy makes |

   Add each stand-in's row to the stand-ins table in `studios/README.md`; `tests/unit/endless-studios-system.test.ts` checks that every alias and shim export is listed. `runtime/`, `system.ts` and the README are shared: re-read them right before each edit and patch the lines, never rewrite a whole file.

   Done when nothing the batch copied imports an unresolved module.

4. **Open each bare Playground first and name what's wrong.** A new file under `studios/` and any alias change need `node tooling/studio/cli.ts dev restart`. Then run the check script (step 7) on the batch's slugs. The slug is the kebab of the path under `components/` (`Generic/inputs/Search.vue` → `generic-inputs-search`; an `index.vue` takes its folder's name); confirm it in the Lab's list. Nearly every failure falls in one class, and each class has a fix in the frame (step 5):

   | What the Lab shows | Why | Fix in the frame |
   | --- | --- | --- |
   | "Playground can't start", code only | a required object prop (`comment`, `notification`) | spread it into flat props with literal defaults and build the object in a `computed` |
   | crash, "couldn't render" | a query with no sample, read in `data()` or `mounted` | answer the query with `createGraphQL` |
   | blank | a query hidden behind `v-if`; a `v-if` waiting for a prop or injected value | sample the query, or give the prop a default |
   | blank or only a close button | a `UModal` that starts closed; content that is all slots | an `open` prop defaulting to `true` in a fixed-height box; sample slot content drawn by the frame |
   | broken image | a string prop that defaults to placeholder text | a real image from `studios/assets/images/` |
   | a dot or a sliver where a bar should be | no width of its own (`flex-1` inside the app's row) | a width class on the component itself, the width its app parent gives (`class="w-72"`), never a wrapper |
   | an open accordion or panel that stays shut | it measures itself when it mounts, before the preview is laid out, and reads 0px | mount it a frame later: `onMounted(() => requestAnimationFrame(() => (laidOut.value = true)))` and `v-if="laidOut"` |
   | `missing translation` in the console | it passes its labels through `$t` | give it locale keys (`overview`), not text |
   | a prop read only in `created` or `mounted` doesn't follow its dial | Options API copies the prop into `data` once | remount it on that prop: `:key="defaultFilter"` |
   | a menu or palette that opens only on a click stays shut | its open state is internal `data`, and the Lab's Inspect catches clicks on the stage, programmatic ones too | set that data through a template ref: `watchPostEffect(() => { if (menu.value) menu.value.showDDL = props.open })` |
   | a component that looks up an element by id (`document.getElementById('project-modal')`) crashes on a click | the element belongs to the screen around it | put that id on the component itself (`id="project-modal"`), which falls through to its root |
   | wrong text, "ago ago", raw keys | a `runtime/` stand-in that ignores an argument | fix the stand-in for every caller, and say so |

   If the dev server log shows `Failed to resolve import`, go back to step 3. Read the crash's stack on the page: it names the file and line.

5. **Promote it to a component page** in `components/<slug>/`, keeping the Lab's slug so the address and every Lab version's `@lab-version <system> <slug>` marker stay valid. Copy the style of a recent page of the same kind: `generic-inputs-text-input` (a form input), `generic-uconfirmation-modal` (an overlay), `generic-user-card` (an object prop made flat), `notifications-list` and `dashboard-upcoming-events` (GraphQL samples), `generic-restricted-button` (slot content). Three files:

   - **`<slug>.vue`, the frame.** A comment on top says which app file it presents and what it supplies. It imports the copied file by its app path (`import Search from '~/components/Generic/inputs/Search.vue'`), and exactly once, because a Lab version swaps that one import for the version. Every prop has a doc comment and a literal default, and only literal types (text, number, boolean, a union of strings) so each gets a dial. Render the app component bare: no wrapper to give it a width, which would show in Inspect and in every version. The only exception is an overlay's fixed-height box (`h-[26rem]`). A `v-model` keeps what the person types until the dial sets another value (see the text input's `typed`).
   - **Samples.** Realistic Endless Studios content: programs, cohorts, games and learners from `context/`, and people from `runtime/auth.ts` (Ana Souza, Marco Lima, Alex). Dates relative to now. Queries through `createGraphQL({ <OperationName>: (variables) => … })` from `runtime/graphql.ts`, then `provide(NUXT_APP_KEY, { ...useNuxtApp(), graphql, $graphqlRequest: graphql.request })`; answer the component's mutations too. Keep list samples out of `withDefaults` (`:items="items ?? sampleItems"`), so the props table stays clean. A real list gets an `empty` boolean dial and remounts on it (`:key="String(empty)"`); other components get only a filled Default. When a documented page already renders the same app file, copy its samples rather than inventing new ones.
   - **`<slug>.examples.vue`.** `import { Example } from '#studio/examples'`. The first example is `Default`, written with literal attributes only, because the Playground seeds its dials from the Default example's literal attributes. Then the states worth seeing: error, disabled, empty, long text.
   - **`<slug>.md`.** Frontmatter `title`, `description`, `source` (the copied file and revision) and `app: components/<Path>.vue`. The `app` field makes the Lab treat the page as the app component and hides the bare entry. `## When to use` says where the app uses it (`git -C <studio clone> grep -n "<Name>" <rev> -- frontend/app`) and what newer screens use instead. `## In Vue screens` shows how a screen imports the copied file and binds its real props, objects included, since screens never import the frame.

   The dev server picks up a new folder without a restart, but its first load can stay blank for about 30 seconds.

6. **Record the copy.** When the copy's revision changed, update the first paragraph and `revision` in `studios/README.md` and the pins in `tests/unit/endless-studios-system.test.ts` (the revision string, the image count when an image was added).

7. **Verify.**
   1. Run `BASE=<dev server> node src/systems/endless-studios/skills/bring-app-component/scripts/check-playgrounds.mjs <slug>...` from the checkout's root, in the foreground, with its output sent to a log: it takes about 15 seconds per slug. Each slug must print `ok` with no logs. `empty` means the stage has nothing visible.
   2. Open the screenshots in `.scratch/playgrounds/`. Inputs, icons and progress bars pass with no stage text, and a filled stage can still be wrong.
   3. Move two or three dials per component and read the address and the stage.
   4. Run `node node_modules/vitest/vitest.mjs run tests/unit/endless-studios-system.test.ts tests/unit/component-docs.test.ts tests/unit/example-seeds.test.ts tests/integration/endless-studios-app.test.ts`.
   5. ESLint, Prettier and typecheck skip `src/systems/`, and the dev server compiles only what gets opened. So run `STUDIO_BUILD_DIR=.nuxt-check yarn build`, then `yarn build:inspect`: forbidden imports and missing files surface only there. Delete `.nuxt-check` afterwards.

   Done when every slug of the batch is `ok`, its screenshot shows the component filled, the four test files pass and the build passes. Report each slug with its cause, what you added and its check result, plus every `runtime/` change and anything left out, with the reason.

## Working with several agents

Copy the whole batch yourself first (steps 1 to 4), then hand the pages (step 5) to agents in groups, with this skill and the slugs each owns. Each agent touches only its own `components/<slug>/` folders. Shared files are patched, never rewritten. Nobody restarts or stops the dev server but you. Adding folders reloads the Lab, which spoils a check running at the same time, so run the final check over every slug yourself after the last agent finishes.
