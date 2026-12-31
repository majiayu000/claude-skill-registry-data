---
name: typescript-dev
description: "Get TypeScript types, tsconfig and declaration files right. Triggers: narrowing, 类型怎么写, tsconfig 怎么配, moduleResolution 选哪个, 开 strict 迁移, ESM/CJS 发布, 项目引用 tsc -b, 外部数据安全定型."
---

# TypeScript Development

Use this skill for the TypeScript language and its compiler, on any runtime: designing types, configuring `tsconfig`, module resolution as the compiler sees it, declaration files, type checking, type-aware linting, type tests, compiler upgrades, and safely typing external data. Plain JavaScript that is type-checked with JSDoc and `checkJs` belongs here too.

After you change code or tests, check your own work, then invoke `code-review` automatically before completion.

## Which other skills to load

Always load this skill **together with** the one for the runtime or framework, never instead of it:

- `nodejs-service-dev`: how Node.js runs the code, including type stripping, loaders, `package.json#type`, the event loop and the lifecycle of the service.
- `web-react-dev`: React components and browser behavior.
- `app-cross-platform-dev`: React Native and native apps.
- `miniapp-product-dev`: mini-program frameworks and hosts.
- Bun, Deno, edge and browser runtimes: this skill does not cover their APIs or permission models. Look those up in the runtime's own documentation.

Some questions belong to other skills:

- Which test layers to use, whether type tests block CI, and how much coverage is needed → `testing-strategy`. The mechanics stay here: the type-check command, type-test files and assertions, and the configuration of type-aware linting.
- Tracing tests back to documented test cases → `test-artifact-management`. The TypeScript helper it provides still has to pass the project's type check.
- Something is broken: the type check fails, a module does not resolve at run time, or a consumer cannot load a declaration file → `defect-diagnosis` first. Once the cause is verified, fix it here.
- Architecture, service boundaries, who owns a shared package, or which contract is the source of truth → `software-architecture`.
- A new capability or a multi-stage migration → `product-rd-workflow`.
- Release gates and publishing to a registry → `platform-release-engineering`.
- What the user of a command-line tool sees: commands, flags, output → `terminal-cli-dev`.

## Workflow

### 1. Find out how the project compiles

Read the nearest `AGENTS.md` and `package.json` (the `typescript` version, `type`, `exports`, scripts). Then read every `tsconfig*.json` that is connected through `extends` or `references`, the lint configuration, and the configuration of the build tool or bundler that emits JavaScript. Record:

- the installed major version of TypeScript, and whether any tool still depends on the compiler API
- which tool checks the types, which one emits JavaScript and which one emits declarations. These are often three different tools
- the module system of each environment, and the `module` and `moduleResolution` settings that model it
- the type-check command that CI runs, and whether it covers every `tsconfig` in the repository

Keep these choices unless a migration is explicitly part of the task. Read [compiler-config-and-checking.md](references/compiler-config-and-checking.md) before you change a compiler option, the TypeScript version, or how types are checked.

### 2. Model the environment first, then the types

**Modules.** Choose `module` and `moduleResolution` based on where the emitted code runs, not on what silences the editor:

- `nodenext` for code that Node.js loads directly, and for published libraries
- `bundler`, with `module: esnext` or `preserve`, if a bundler resolves every import

One `tsconfig` models one environment. Split it if server, browser, worker or test code has different globals or module rules. Read [modules-and-publishing.md](references/modules-and-publishing.md) if the change touches module resolution, ESM or CJS output, path aliases, `exports`, declaration files, a published package, or project references in a monorepo.

**External data.** Static types do not exist at run time, so a value that crosses a trust or process boundary starts as `unknown`, and is parsed into a precise type once, at that boundary. This applies to everything that arrives over the network (requests as well as responses), storage, environment variables, files, `postMessage`, third-party callbacks, `JSON.parse` and `catch` variables. Read [type-design-and-boundaries.md](references/type-design-and-boundaries.md) before you design types, remove `any` or assertions, or type external input.

### 3. Let the compiler check your work

- **Make illegal states impossible to express.** Use discriminated unions and handle every case. Use branded identifiers where a mix-up of two IDs would cross a permission or cache boundary. Use `satisfies` to check a value without widening its type.
- **Fix the type; don't just silence the error.** A cast, a non-null `!`, `any`, `// @ts-ignore` or a loosened flag needs a stated reason and the narrowest possible scope. Prefer `// @ts-expect-error <reason>`, because it fails once the error is gone.
- **Keep the declarations stable.** Annotate the return types of exported functions and the shapes of public objects. Otherwise a dependency upgrade or a change in type inference can silently change a published type.

### 4. Verify, from narrow to broad

Run the repository's own commands, in this order:

1. The type check for the project you changed: `tsc --noEmit`, or `tsc -b` with project references
2. Type-aware linting
3. Type tests, if the repository has them
4. Runtime tests
5. The build
6. For a published package, a check of the packed tarball

A successful run of a bundler, a transpiler or a type-stripping runtime only proves that the syntax could be removed or transformed. It never proves that the types are correct.

## Hard rules

- CI must run a real type check that covers every `tsconfig` for source, tests and scripts. Running or transpiling TypeScript is not type checking, whether through type stripping, `tsx`, `ts-node --transpileOnly`, esbuild, SWC, Babel or a bundler.
- Do not weaken `strict`, add `skipLibCheck` to hide an error in your own code, or change `include` or `exclude` to make an error disappear. Turning a check off is a decision: record it, with an owner and the condition for turning it on again.
- Untrusted data stays `unknown` until it has been parsed at run time and its shape is proven. `as SomeType` on external input is a bug, not type safety.
- The types of a published package are a public contract. Verify them from the packed tarball, for every entry point and every module format that the package claims to support.
- Do not just bump the version number to move to a new major version of the compiler, to a native compiler, or to a release that removes a deprecated option. First check every tool that imports the compiler API.

## When you add a rule to this skill

- Solve the problem in the current repository, but keep its product terms, package names, path aliases and `tsconfig` out of general rules.
- A rule belongs here if it depends only on the compiler or the type system. If it depends on a runtime or a framework, it belongs in the skill for that runtime or framework, with a link here for the types. If another skill repeats a rule about the language, replace the copy with a reference.

## What to report

Report:

- the TypeScript version, and which tools type-check, emit JavaScript and generate declarations
- the compiler options you changed, and why
- what changed in the behavior of the types, or that nothing did
- the exact commands you ran, with their results
- the checks you skipped, and the remaining risk

[source-map.md](references/source-map.md) lists the sources of the technical claims. For ordinary work, load only the reference for the decision at hand.
