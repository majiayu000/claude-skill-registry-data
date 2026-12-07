---
name: quint-planning
description: Pre-ETS conventions for Quint models and where they override the quint-llm-kit plugin's quint-lang and quint-modeling skills and the vendored quint-verification skill. Use before writing, changing, reviewing or checking a Quint model in this repository, or a `.qnt` file under docs/spec.
---

# Quint planning in Pre-ETS

A Quint model here is a **planning instrument**: the behavioural technical plan that sits between an accepted
requirement in [`docs/requirements`](../../../docs/requirements/README.md) and the code agents write from it. The
upstream Quint skills own the language and the modelling flow. The
[`quint-llm-kit`](https://github.com/quint-co/quint-llm-kit) plugin, enabled in `.claude/settings.json`, provides
`quint-llm-kit:quint-lang` for syntax and the CLI and `quint-llm-kit:quint-modeling` for building or reviewing a model
(start from its `guidelines/from-requirements.md`). The vendored [`quint-verification`](../quint-verification/SKILL.md)
plans checks. This skill adds only what differs in this repository; where they conflict, this skill wins.

## Goals

[`docs/spec`](../../../docs/spec/README.md) is for planning only: a model makes a plan precise, and its checks find
the cases the plan has not handled before anyone writes code from it.

Non-goals:

- conformance checking of the code against a model;
- models as test evidence;
- changing a model to match the code;
- telemetry in models.

## What a model on `main` means

A model on `main` is an accepted plan, and it passes `check` (see [Gates](#gates)). Drafts, sketches and unresolved
open questions do not merge: settle them, or keep the model on its branch.

## Where the upstream skills are wrong or too broad

The upstream skills are kept unmodified: the plugin updates with its marketplace, and `quint-verification` is pinned
at v0.35.0 so `gh skill update` can replace it. They lag the CLI:

- **Witnesses are deprecated.** Write first-class `invariant` and `observation` definitions (v0.34+), never
  `// @invariant` comments or `--witnesses`. Every `invariant` of the main module is checked and every `observation`
  is reported as reached or not without a flag; `--observation O` shows a trace reaching `O` and fails when none
  does. Read the skills' witness advice as observation advice.
- **`--invariant` and `--invariants` replace** the declared invariants instead of adding to them.
- When a skill and the CLI disagree, the CLI wins: `quint <command> --help`, then the
  [changelog](https://github.com/quint-co/quint/blob/main/CHANGELOG.md).
- Install Quint through the project, never globally (`cli.md` says `npm i -g`); see [Tooling](#tooling).
- The skills lean toward distributed consensus. Our models are single-service lifecycles (sessions, authentication):
  skip Choreo and treat the browser, identity provider, Redis and clock as nondeterministic actions in `step`.

## Layout

- Models live in [`docs/spec`](../../../docs/spec/README.md) as plain `.qnt` files: one design model per component.
- A component's model is `docs/spec/<component>.qnt`. When one file is not enough, split it as
  `docs/spec/<component>/<component>.qnt` with its submodules beside it. Both shapes are allowed, and folders may sit at
  any depth; `check` reads what each file declares, not where it sits ([Gates](#gates)).
- A runnable model is a file whose main module (Quint's default: the file's only module, or else the module named
  after the file) has `init` and `step` and declares no free `const`: instantiate a parameterised module in it. Other
  files are libraries: type-only files, or pure definitions with their tests. Every `.qnt` file is a runnable model or
  imported, directly or through other files, by one, and only a runnable model declares `var`s. So a stateful,
  parameterised module stays in the file of the runnable model that instantiates it; only stateless modules go in
  separate files.
- The model says what it covers, what it leaves out and which requirements it cites, in its header comment.
- A component folder may hold a `README.md` for people. Agents do not read it unless a person asks.
- A contract between components is an explicit `assumes` / `guarantees` section in each model's header or README,
  checked by review.

## Traceability

- A property that comes from a requirement cites it in the comment directly above it as `PREETS-AREA-NNN ACn`.
- Every other property is tagged `technical` there. It is a design decision of the user's, approved in the model's
  pull request, and carries no ID. A `technical` property that someone outside the component comes to rely on is a
  requirement gap: note that impact in the pull request and raise it through `requirements-author`.
- Links run one way: a model cites requirements, and requirements never link to models. Coverage is a grep for the
  requirement's IDs.
- The **boundary test**: a statement belongs in a requirement when a user, API client, operator or auditor would notice
  it being violated. Everything else behavioural belongs in the model.

## Gaps

A gap or ambiguity found while modelling is a finding, never a guess. Mark it as an open question in the model, stop,
and ask the user to change the requirement first (through `requirements-author`); finish the model against the
changed requirement. A model with an open question does not merge.

## Gates

`pnpm --filter @pathableai/pre-ets-spec check` runs every gate, locally and in the `ci-spec` workflow on a pull request
that changes `docs/spec`. A failure is a planning gap ([Gaps](#gaps)). The gates are plain Quint commands, with Quint's
own output, chosen by what each file declares as Quint's parser reads it, never by its path:

- `quint typecheck`, on every file.
- `quint test`, on every file that declares a `run ...Test`.
- On every runnable model ([Layout](#layout)):
  - `quint run` with a fixed seed and fixed `--max-samples` and `--max-steps`, which fails when an invariant breaks.
  - One `quint run --observation` per observation in the main module's scope, which fails when no trace reaches it.
  - `quint verify --backend tlc`, which checks the invariants on every reachable state.
  - `quint verify` on the default Apalache backend, which fails on a deadlock: a reachable state with no next step,
    within its default bound of 10 steps. TLC does not look for deadlocks when Quint starts it. So a model ends in an
    explicit stutter action (a `finished` action that changes nothing once the lifecycle is over) rather than leaving
    its last state with no step.

`check` also fails when a `.qnt` file is neither a runnable model nor imported, directly or through other files, by
one, and when a file declares `var`s but is not runnable. It passes no `--main`, so each file's main module is Quint's
default.

One lint follows: every `invariant` and `observation` in every `.qnt` file has a citation of a requirement with a file
under `docs/requirements`, or a `technical` tag ([Traceability](#traceability)).

Review holds the other conventions of [Layout](#layout) and [Traceability](#traceability), such as giving every
runnable model at least one `run ...Test` and no link from a requirement to a model. Add a gate for one when a real
model breaks it, not before. The same goes for per-model settings: when a model needs a longer run, a timeout or TLC
JVM settings, add that then.

## Names

Names come from `GLOSSARY.md`; a new concept goes there first, through the `domain-modeling` skill. Action names for
domain events use the words of the requirement's Observability obligations. Models carry no telemetry.

## Roles

- The **user owns** the state types and the properties: get both approved before writing actions, as
  `quint-llm-kit:quint-modeling`'s steps already require.
- The agent writes the Quint.
- Review is by a fresh-context reviewer that applies `quint-llm-kit:quint-modeling`'s `guidelines/review.md` plus
  this skill.
- Quint Studio is not part of this workflow: it models from code, so its properties restate the code.

## Tooling

- `docs/spec` is the private pnpm workspace `@pathableai/pre-ets-spec`. Its `package.json` pins `@informalsystems/quint`
  as an exact dev dependency: run Quint as `pnpm --filter @pathableai/pre-ets-spec exec quint <command>`, never globally.
- JDK 21 or later is required for `quint verify`, so `check` fails without it. TLC and Apalache run from the Apalache
  distribution that Quint downloads to `~/.quint` on first use.
- Report a simulation honestly: "no counterexample in N traces, max-steps M, seed S", never "proved".

## Background

[Quint for agent-driven specification](../../../docs/research/quint-agent-resources.md) is the research snapshot behind
these choices: ecosystem, practices, real-world evidence and open gaps. Parts of it predate the decisions
above.
