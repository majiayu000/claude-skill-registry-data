---
name: atdo-base
description: "Shared knowledge base of the atdo (Agentic Tabular Data Onboarding) skill family: requirements, glossary, design principles, Target Schema, output contract, the Pydantic data models and behavior of every processing stage, the example use case, the runbook for a new use case, and how the design maps onto the code. Load it before designing, implementing, testing, or discussing the agentic data onboarding framework in this repo, or when unsure which atdo-* skill fits a job."
---

atdo stands for Agentic Tabular Data Onboarding. This repo (`agentic_tabular_data_onboarding_demo`) is a demo that takes a tabular file which is "mostly right but a little messy" and turns it into a clean Polars DataFrame that matches a predefined schema, together with a Mapping Plan, a quarantine, and findings. When it cannot be sure, it produces a report that tells a person how to fix the data instead. The one rule everything else follows: **the LLM judges, deterministic code executes.**

This skill only holds knowledge shared by the whole atdo family. It is not tied to any single job.

## References

Four layers. Earlier layers are more stable; later layers build on them. To answer one question, read only the file that covers it.

| Layer | What it holds | What it leaves out |
| --- | --- | --- |
| `01-requirements/` | The problem and the requirements any solution must meet | Class names, attribute names, how it is built |
| `02-implementation-design/` | The design: stages, Pydantic data models, behavior in prose, decisions | Modules, function names, where code lives |
| `03-use-cases/` | How to test the framework with a business use case: the general runbook and the example use case | Concrete values that live in code (the code wins) |
| `04-code-plan.md` | How 02 and 03 land in this repo: directories, modules, dependencies, tests | Design rationale (that is in 02) |

### `references/01-requirements/`: settled requirements that rarely change

- `01-problem-and-scope.md`: the problem, inputs and outputs, what we assume about the source data, what is out of scope.
- `02-glossary.md`: every requirements-level term and why it is named that way. Look up an unfamiliar term here first; design-level terms are in `02-implementation-design/01-overview.md`.
- `03-principles.md`: the ten design principles. No change may break them.
- `04-target-schema.md`: what the declaration of one field must be able to say, and what each failure policy means.
- `05-data-lifecycle.md`: the four shapes data takes (Raw, Mapped, Normalized, Typed Table), what each means, and how they relate.
- `06-output-contract.md`: what each status means, and what the Plan, result tables, quarantine, findings, and report must satisfy.
- `07-risks-and-evaluation.md`: the main risks, Golden Cases and evaluation metrics, how to synthesize evaluation data.
- `08-related-work.md`: related work in industry and research, with links.

### `references/02-implementation-design/`: data models and behavior of each stage

- `01-overview.md`: flowchart, inputs and outputs of each stage, design-level terms, reading order. Read it first.
- `02-value-parser.md`: `ParseResult`, the configurable value parsers, the canonical string format of each type.
- `03-field-spec.md`: `Policy`, what every `FieldSpec` attribute means and who reads it, the Field Def Enum, self-check rules, column name normalization.
- `04-raw-table-and-workspace.md`: reading a table as all strings, the read-only SQLite workspace.
- `05-candidate-ranking.md`: evidence, name tiers, filtering and sorting, Column Profile, `MappingContext`, column comparison.
- `06-mapping-agent.md`: the Mapping Step, dependency injection and the agent factory, exploration tools, prompt templates and their variables, the agent's output and `MappingPlan`, run statistics.
- `07-plan-validation.md`: deterministic checks on what the Mapping Step returns, and the evidence attached to issues.
- `08-executor-and-result.md`: execution order, how status is decided, `Finding`, `OnboardingResult`.
- `09-decisions.md`: decision log, experiment log, what the first version leaves out. Read it before changing the design.
- `10-report.md`: the Markdown report: structure by status, field × source column evidence matrix, table sampling, parameterized output paths.

### `references/03-use-cases/`: testing the framework with business use cases

- `00-new-use-case-runbook.md`: every step of onboarding a new use case: fit check, schema and config, mock data, Golden Cases, unit tests, real-model evaluation, report review, what to do when the agent gets it wrong, definition of done.
- `distributor_sales/`: the example use case, monthly sales reports from distributors.
    - `01-scenario.md`: why outside users upload, and the business rules that shape the schema.
    - `02-target-schema.md`: what each of the 5 fields tests and why it is designed that way. The full declaration is in `schema.py` and `config.py`.
    - `03-mock-files.md`: how the 8 mock TSV files were made, what problems they inject, what they test. The answers are in `golden.py`.

### `references/04-code-plan.md`: the design in this repo

Directory layout, which design document each of `core/m01..m13` implements, which name to read first, dependencies between modules, interface conventions, packages, test strategy, how to use `tests_int` and `tests_manual`. Read it before writing any code.

## Conventions of this repo

- Framework code lives in `agentic_tabular_data_onboarding_demo/core/`, in files numbered `m01_xxx.py`, `m02_xxx.py`, and so on. The number is the dependency order: a module may only import modules with smaller numbers. `core/` imports nothing from this package outside `core/`. Use cases live in `use_cases/<name>/` and import only from `core/api.py`.
- All data models are Pydantic. The Strands Agents model is injected by the caller.
- Field docs: a Pydantic model that an LLM reads (the agent's input JSON, tool return values, structured output) documents its fields with `Field(description=...)` and a class docstring, because both are rendered into the prompt. Every other model uses trailing `#:` comments. The rule is in section 7 of `09-code-style.md` in the `pywf-oss-base` skill.
- Use cases and mock files for tests are all generated by AI, with as few fields as possible, one situation per file.
- Code, comments, docstrings, docs, and `pyproject.toml` are in English. The skills in `.claude/skills/atdo-*-cn/` are the Chinese edition of this family; this skill and other `atdo-*` skills without the `-cn` suffix are the English edition. The two editions say the same thing: when one changes, change the other.
- General code style, test, and docs conventions come from the `pywf-oss-base` skill and are not repeated here.

## Invokers

| Invoker | What it does | Base files it reads |
| --- | --- | --- |
| `atdo-add-use-case-cn` | Onboard a new use case: scenario docs, schema, config, mock data, Golden Cases, tests, real-model evaluation | `03-use-cases/00-new-use-case-runbook.md`, `03-use-cases/distributor_sales/*`, `02-implementation-design/03-field-spec.md`, `04-code-plan.md` |

The invoker exists only in the Chinese edition so far; it reads the same runbook from `atdo-base-cn`. Any other work (changing the framework, discussing the design) loads this skill directly and reads the files the index above points to.
