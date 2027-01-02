---
name: crewai
description: "Build and debug multi-agent crews, flows, tasks and tools."
version: 1.1.2
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [crewai, agents, multi-agent, orchestration, flows, crews, tools, mcp, python]
    related_skills: [building-agents-with-sdks, secure-agent-skills, ai-engineer, python-dev]
---

# CrewAI Multi-Agent Framework

## Overview

CrewAI is a Python framework for building collaborative multi-agent systems. Use it when the problem benefits from **specialized role-playing agents**, explicit task handoffs, reusable crews, or higher-level flows that orchestrate agent crews with deterministic Python control logic.

1. **Crews**: groups of agents working on tasks, with `Process.sequential` or `Process.hierarchical`.
2. **Flows**: event/state-oriented Python workflows that call crews, branch, persist state, accept human feedback, and coordinate deterministic logic around LLM work.

**Verified against crewai 1.15.54 (2026-12-25).** Python API behaviour was checked offline with stub LLMs. CLI commands and project layouts come from the 1.15.54 templates and docs; the CLI was not executed.

Sources of truth:
- https://docs.crewai.com/
- https://docs.crewai.com/llms.txt (index of per-version doc bundles)
- https://docs.crewai.com/llms-full.txt (about 2 MB: fetch to disk and search, do not load whole)
- https://docs.crewai.com/en/concepts/cli
- https://docs.crewai.com/en/guides/migration/upgrading-crewai
- https://docs.crewai.com/en/changelog and https://github.com/crewAIInc/crewAI/releases
- Package: `crewai` on PyPI

References in this skill:
- [references/cli.md](references/cli.md): install, upgrade, scaffolds, layouts, command cheat sheet, release changes.
- [references/security.md](references/security.md): version floors, advisories, hardening.

## When to Use

Use this skill when:
- Building a CrewAI project, or adding and refactoring agents, tasks, crews, or flows.
- Deciding whether a workflow should be a crew, a flow, or plain Python.
- Integrating tools, MCP servers, platform apps, skills, memory, or knowledge sources.
- Debugging CrewAI install, CLI, runtime, tool-calling, or collaboration behavior.
- Evaluating a CrewAI system for reliability, observability, safety, cost, or testability.

Pair with:
- `building-agents-with-sdks` when comparing CrewAI against direct SDK loops or other agent runtimes.
- `secure-agent-skills` when adding tools, MCP servers, package installs, remote APIs, file access, or code execution.
- `python-dev` for project code, tests, packaging, or CI.
- `ai-engineer` when CrewAI is part of a broader RAG or production LLM architecture.

Do **not** use this skill for:
- One-off chatbot wrappers with no meaningful orchestration.
- Repo-autonomous coding agents where OpenHands, Claude Code, Codex, or a custom loop fits better.
- Workflows deterministic enough to implement as plain Python.

## Prerequisite Checks

1. **Inspect the local project** if one exists: `pyproject.toml` (especially `[tool.crewai]`), `uv.lock`, `crew.jsonc`, `agents/*.jsonc`, `src/**`, `tests/**`, documented env var names.
2. **Check versions** instead of assuming. The global CLI and the project `.venv` can differ:
   ```bash
   crewai --version
   uv pip show crewai
   ```
3. **Python must be >=3.10,<3.14.**
4. **Confirm API keys without printing secrets.** Report only `SET` / `UNSET`; never dump `.env` or the process environment.
5. **Re-check current docs** before relying on an example. CrewAI changes quickly.

## Installation and Project Setup

```bash
uv tool install crewai              # global CLI
uv tool install crewai --upgrade    # upgrades the global CLI only
```

Create a crew project. **`crewai create crew|flow` in a terminal asks `Run it now? [Y/n]`, and the default (Enter) starts `crewai run`, which makes paid model calls.** Answer `n`, or set `CREWAI_DMN=true` (no prompts, no auto-run, asks for no keys).

```bash
CREWAI_DMN=true crewai create crew <project-name>
cd <project-name>
# edit agents/*.jsonc and crew.jsonc; set the provider key in .env without printing it
crewai install
crewai run            # real, billable model calls
```

The default crew scaffold is JSON-first and has **no `src/` package**:

```text
<project>/
  crew.jsonc                 # crew settings, tasks, input defaults
  agents/<agent_name>.jsonc
  tools/                     # Python files behind "custom:<name>" tools
  knowledge/  skills/
  pyproject.toml             # [tool.crewai] type = "crew", definition = "crew.jsonc"
```

Use `crewai create crew <name> --classic` for the Python/YAML `src/` layout (`crew.py`, `config/agents.yaml`, `config/tasks.yaml`). Flow and standalone-agent layouts differ again; see [references/cli.md](references/cli.md).

### Providers and extras

`crewai[tools]` includes the OpenAI SDK but not every provider. Add the extra the project needs: `anthropic`, `google-genai`, `azure-ai-inference`, `bedrock`. Prefixes such as `ollama/` use the built-in OpenAI-compatible path. Models with no native or compatible path (for example `groq/...`) need the optional `litellm` extra; prefer native integrations.

### Upgrade a project dependency

`crewai install` wraps `uv sync`: it installs the lockfile and does not bump constraints.

```bash
uv add "crewai[tools]>=<target-version>"   # keep existing extras, e.g. crewai[tools,anthropic]
crewai install
uv pip show crewai
```

Use an explicit version or range. Do not upgrade globally inside an existing project unless asked. Keep `crewai` and `crewai-tools` at **>=1.15.31** and `crewai-files` at **>=1.15.44** ([references/security.md](references/security.md)); use >=1.15.54 to include the default-install import fix.

## Core Concepts

In the Python examples, `MODEL` stands for the project's `<provider>/<model>`. Set it explicitly; the built-in default changes between releases.

### Agent

Keep each agent narrow: a concise `role`, a measurable `goal`, a short `backstory`, only the tools it needs, and explicit iteration and delegation settings.

JSONC agent (`agents/researcher.jsonc`):

```jsonc
{
  "role": "{topic} Senior Researcher",
  "goal": "Find reliable, current information about {topic}",
  "backstory": "You identify relevant sources, extract key facts, and separate evidence from speculation.",
  "llm": "openai/<current-model>", // set the project's <provider>/<model>; pick a current one
  "tools": ["SerperDevTool"],
  "settings": {
    "verbose": true,
    "allow_delegation": false,
    "max_iter": 12,
  },
}
```

Behavior keys (`verbose`, `allow_delegation`, `max_iter`, `max_rpm`, `memory`, `cache`, ...) may also be top-level; `settings` wins. A `custom:<name>` tool runs `tools/<name>.py` as local Python when the crew loads, so only run projects you trust.

Python agent:

```python
from crewai import Agent

MODEL = "openai/<current-model>"  # set the project's <provider>/<model>; pick a current one

researcher = Agent(
    role="Senior Researcher",
    goal="Find reliable, current information about the requested topic",
    backstory="Expert researcher focused on evidence quality and concise synthesis.",
    llm=MODEL,
    allow_delegation=False,
    max_iter=12,
)
```

For a single agent, `researcher.kickoff("question")` works without a Crew.

### Task and Crew

A task needs a specific `description`, a concrete `expected_output`, one accountable `agent`, and explicit `context` dependencies where needed. A sequential crew requires an agent on every task; a hierarchical crew requires `manager_llm` or `manager_agent`.

```python
from crewai import Agent, Crew, Process, Task

MODEL = "openai/<current-model>"  # set the project's <provider>/<model>; pick a current one

researcher = Agent(role="Researcher", goal="Research {topic}", backstory="Checks evidence.", llm=MODEL)
writer = Agent(role="Writer", goal="Explain {topic}", backstory="Writes plainly.", llm=MODEL)

research_task = Task(
    description="Research the latest developments in {topic}.",
    expected_output="5-8 findings with a source link for each claim.",
    agent=researcher,
)
writing_task = Task(
    description="Write a short briefing on {topic}.",
    expected_output="Three paragraphs.",
    agent=writer,
    context=[research_task],
)

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
)
result = crew.kickoff(inputs={"topic": "AI agents"})
print(result.raw, result.token_usage)  # also: result.tasks_output, .pydantic, .json_dict
```

Start sequential. Add delegation only after the single-path crew works.

### Structured outputs and guardrails

```python
from pydantic import BaseModel
from crewai import Agent, Task, TaskOutput

MODEL = "openai/<current-model>"  # set the project's <provider>/<model>; pick a current one


class Report(BaseModel):
    title: str
    bullets: list[str]


def enough_bullets(output: TaskOutput):
    if output.pydantic and len(output.pydantic.bullets) >= 2:
        return True, output.raw
    return False, "Return at least two bullets."


analyst = Agent(role="Analyst", goal="Report", backstory="Precise.", llm=MODEL)
report_task = Task(
    description="Report on {topic}.",
    expected_output="A title and at least two bullets.",
    agent=analyst,
    output_pydantic=Report,        # fills output.pydantic for the guardrail
    guardrail=enough_bullets,      # or a plain-language rule checked by an LLM
    guardrail_max_retries=2,       # raises once retries are exhausted
)
```

`output_json=Report` fills `result.json_dict` instead, so the guardrail must then read `output.json_dict`. `guardrails=[...]` chains several checks, and `Agent` also accepts `guardrail=`. For a standalone agent, use `agent.kickoff(prompt, response_format=Report)`. `Task.response_model` exists, but its real-provider behavior is UNVERIFIED; prefer `output_pydantic`.

### Flow

Use flows for branching, loops, persistence, human feedback, multiple crews, typed state, and external steps. **Untyped `Flow` state is a dict (`self.state["key"]`); use `Flow[MyModel]` for attribute access.** `kickoff(inputs=...)` populates the state.

```python
from pydantic import BaseModel
from crewai import Agent, Crew, Task
from crewai.flow import Flow, listen, router, start

MODEL = "openai/<current-model>"  # set the project's <provider>/<model>; pick a current one


def build_crew() -> Crew:
    writer = Agent(role="Writer", goal="Write about {topic}", backstory="Concise.", llm=MODEL)
    task = Task(description="Write two sentences about {topic}.", expected_output="Two sentences.", agent=writer)
    return Crew(agents=[writer], tasks=[task])


class ReportState(BaseModel):
    topic: str = ""
    report: str = ""


class ReportFlow(Flow[ReportState]):
    @start()
    def create_report(self):
        self.state.report = build_crew().kickoff(inputs={"topic": self.state.topic}).raw

    @router(create_report)
    def check(self):
        return "ok" if self.state.report else "empty"

    @listen("ok")
    def publish(self):
        return self.state.report


result = ReportFlow().kickoff(inputs={"topic": "AI agents"})
```

`or_` and `and_` combine listeners, and `@human_feedback` adds review gates. `flow.plot("name.html", show=False)` returns the absolute path of the HTML. In 1.15.54 it writes into a fresh temp directory using only the basename, not into the current directory. From a project, use `crewai flow plot`.

Persist and fork state:

```python
from pydantic import BaseModel
from crewai.flow import Flow, persist, start
from crewai.flow.persistence import SQLiteFlowPersistence


class CounterState(BaseModel):
    count: int = 0


@persist(SQLiteFlowPersistence("flow_states.db"))  # default DB lives in CREWAI_STORAGE_DIR
class CounterFlow(Flow[CounterState]):
    @start()
    def increment(self):
        self.state.count += 1


first = CounterFlow()
first.kickoff()
fork = CounterFlow()
fork.kickoff(restore_from_state_id=first.state.id)
assert fork.state.count == 2 and fork.state.id != first.state.id
```

`restore_from_state_id` forks under a new ID. The older `inputs={"id": ...}` resumes the same ID and is deprecated.

## Design Heuristics

- **Crew:** several specialized perspectives that produce, review, or critique a result, each with an explicit expected output.
- **Flow:** deterministic branching or state, approvals, multiple crews, APIs/databases/files, resumability.
- **Plain Python:** anything a function, API call, SQL query, or validation rule does better: parsing, arithmetic, transformation, security checks.

Start with one crew, one or two agents and tasks, one model, one verification command, and one golden fixture. Add memory, delegation, MCP servers, broad tools, or hierarchy only after that is observable and testable.

## Tools, MCP, and Skills

Treat every tool as a capability grant.

```python
from crewai import Agent
from crewai.mcp import MCPServerHTTP, MCPServerSSE, create_static_tool_filter
from crewai_tools import FileReadTool, SerperDevTool

MODEL = "openai/<current-model>"  # set the project's <provider>/<model>; pick a current one

agent = Agent(
    role="Researcher",
    goal="Find and compile market data",
    backstory="Expert market analyst",
    llm=MODEL,
    tools=[SerperDevTool(), FileReadTool(base_dir="data")],
    mcps=[
        "https://mcp.example.com/mcp#search",  # Streamable HTTP URL; #name selects one tool
        MCPServerHTTP(                         # object form for http://, headers, filters
            url="http://localhost:8000/mcp",
            tool_filter=create_static_tool_filter(allowed_tool_names=["read_doc"]),
        ),
        MCPServerSSE(url="https://mcp.example.com/sse"),  # SSE needs this class
    ],
    # apps=["gmail", "google_sheets"],  # platform integrations; need a CrewAI AMP account
)
```

- A bare URL string is treated as Streamable HTTP, never SSE. `http://` strings are rejected. `MCPServerStdio` covers local processes.
- Per the docs, each MCP tool call opens its own connection (a new process for stdio). Use `crewai_tools.MCPServerAdapter` for stateful servers.
- `FileReadTool` confines reads to `base_dir` (default: the working directory). Keep `CREWAI_TOOLS_ALLOW_UNSAFE_PATHS` unset.
- **Skills** (`Agent(skills=["./skills"])`, `Crew(skills=[...])`) inject instructions from `SKILL.md` directories. They grant no tools.

### Policy hooks

```python
from crewai.hooks import before_tool_call

ALLOWED_TOOLS = {"lookup"}  # sanitized names: a tool named "Lookup" appears as "lookup"


@before_tool_call
def enforce_allowlist(ctx):
    if ctx.tool_name not in ALLOWED_TOOLS:
        return False  # the tool does not run; the agent is told it was blocked
    return None
```

Hooks are global for the process (`crewai.hooks.clear_all_hooks()` resets them in tests). **Most hook errors fail open:** an exception other than `HookAborted` raised inside a hook is swallowed and the tool still runs. Block with `return False` or `raise HookAborted(reason=...)`. `before_llm_call` and `after_*` hooks also exist.

### Tool failures

`tool_failure_policy` is `ignore`, `warn` (default), or `raise`, resolved tool → task → agent → crew. Import `ToolFailurePolicy` from `crewai.tools.tool_failure`. Under `warn` a crew can succeed despite failures, so check `result.has_tool_failures` / `result.tool_failures`; use `raise` for side-effecting tasks.

### Security rules

- Add only the tools the task needs; prefer read-only over write-capable.
- Do not grant file, shell, browser, email, calendar, repo, or cloud tools by default.
- For MCP servers, verify origin, authentication, exposed tools, and data boundaries.
- Run code only in an external sandbox (for example E2B or Modal). `allow_code_execution` is deprecated and `CodeInterpreterTool` was removed.
- URL-fetching tools and file URLs are SSRF surfaces. CVE-2026-112308 (`SeleniumScrapingTool`) and CVE-2026-142180 (`crewai-files` `FileUrl`) were fixed on main on 2026-12-24, but as of 2026-12-26 the fixes are in no release (latest is 1.15.54). Avoid them with untrusted input or isolate the network; upgrade when a later release lists the fixes.
- Never let an agent decide to exfiltrate local files, credentials, emails, or private repo data.

## Memory and Knowledge

Tools, MCPs, and apps let agents act. Skills, knowledge sources, and memory shape context.

- `Crew(memory=True)` or `Agent(memory=...)` uses the unified `Memory` class (`remember`, `recall`, `forget`, `reset`). Defaults need an LLM and an embedder (OpenAI `text-embedding-3-large`); pass `embedder=` for anything else.
- `knowledge_sources=[...]` works on `Agent` and `Crew`. Without a key, construction only logs the embedding failure, so a clean constructor does not prove knowledge loaded.
- ChromaDB is an optional extra (`crewai[chromadb]`).

Before enabling either: approve the data for that model/provider, define PII handling, retention, and deletion, test stale or irrelevant retrieval, and treat retrieved text as possible prompt injection. Do not store transient logs or secrets in memory.

## Testing and Evaluation

A model-generated answer is not proof the system works. Unit-test wiring offline with a stub `BaseLLM`:

```python
from crewai import Agent, BaseLLM, Crew, Task
from crewai.tools import tool


class StubLLM(BaseLLM):
    llm_type: str = "base"  # an unregistered value breaks checkpoint restore
    replies: list[str] = []

    def __init__(self, *replies: str, **kwargs):
        super().__init__(model="stub-model", **kwargs)
        self.replies = list(replies)

    def call(self, messages, tools=None, callbacks=None, available_functions=None,
             from_task=None, from_agent=None, response_model=None):
        return self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]

    def supports_function_calling(self) -> bool:
        return False  # use the text (ReAct) tool protocol

    def get_context_window_size(self) -> int:
        return 8192


def test_crew_calls_tool():
    seen = []

    @tool("Lookup")
    def lookup(key: str) -> str:
        """Look up a key."""
        seen.append(key)
        return "value"

    llm = StubLLM(
        'Thought: look it up\nAction: lookup\nAction Input: {"key": "a"}',
        "Thought: done\nFinal Answer: value",
    )
    agent = Agent(role="r", goal="g", backstory="b", llm=llm, tools=[lookup])
    task = Task(description="d", expected_output="e", agent=agent)
    result = Crew(agents=[agent], tasks=[task]).kickoff()

    assert seen == ["a"]
    assert result.raw == "value"
```

For offline runs set `CREWAI_DISABLE_TELEMETRY=true`, `CREWAI_TRACING_ENABLED=false`, `CREWAI_DISABLE_VERSION_CHECK=true` (flows and verbose runs otherwise query pypi.org), and a temporary `CREWAI_STORAGE_DIR`, and leave memory and knowledge off or stubbed. A stub proves wiring, not model quality or native function calling.

Assert on structure and invariants: required sections, schema validation, citations, rejected unsafe actions, allowed paths/domains, flow state transitions. Do not assert exact wording from a real model.

`crewai test` / `crew.test(...)` is an LLM-scored, billable evaluation, not a unit test.

## Checkpointing

`checkpoint=True` (or a `CheckpointConfig`) on a `Crew`, `Flow`, or `Agent` saves state for crash recovery.

```python
from pathlib import Path
from crewai import Agent, CheckpointConfig, Crew, Task

MODEL = "openai/<current-model>"  # set the project's <provider>/<model>; pick a current one

writer = Agent(role="Writer", goal="Write", backstory="Concise.", llm=MODEL)
tasks = [Task(description=d, expected_output="One line.", agent=writer) for d in ("Draft.", "Polish.")]
Crew(agents=[writer], tasks=tasks, checkpoint=True).kickoff()  # ./.checkpoints/main/*.json

latest = max(Path(".checkpoints").rglob("*.json"), key=lambda p: p.stat().st_mtime)
resumed = Crew.from_checkpoint(CheckpointConfig(restore_from=str(latest)))
result = resumed.kickoff()  # completed tasks are skipped
```

- A custom `BaseLLM` is restored as a provider LLM: reassign `agent.llm` before `kickoff()`.
- Lambdas, bound methods, and callable guardrails are not saved.
- Restoring named callbacks needs `CREWAI_DESERIALIZE_CALLBACKS=1`. Set it only for checkpoint files you trust.
- Inspect with `crewai checkpoint list|info <path>`.

## Observability and Debugging

1. Reproduce with the smallest input.
2. Confirm CLI and project package versions.
3. Set `verbose=True`; identify the failing agent/task.
4. Classify: model/provider, tool, prompt, config, or environment.
5. Replace real tools and the LLM with stubs to isolate orchestration.
6. Add a regression test once fixed.

Crews also offer `step_callback`, `task_callback`, `output_log_file`, and `usage_metrics`. For events, subclass a listener and keep an instance alive:

```python
from crewai.events import BaseEventListener, TaskCompletedEvent


class TaskLog(BaseEventListener):
    def setup_listeners(self, crewai_event_bus):
        @crewai_event_bus.on(TaskCompletedEvent)
        def on_task(source, event):
            print("done:", event.type)


task_log = TaskLog()
```

Telemetry and tracing are separate switches:

```bash
export CREWAI_DISABLE_TELEMETRY=true   # anonymous telemetry
export OTEL_SDK_DISABLED=true          # OpenTelemetry SDK; does not stop AMP tracing
export CREWAI_TRACING_ENABLED=false    # AMP tracing (or tracing=False on Crew/Flow)
export CREWAI_DISABLE_VERSION_CHECK=true  # the pypi.org update check
```

Do not enable tracing (`crewai traces enable`, `tracing=True`) or `share_crew=True` without consent: run data leaves the machine.

## Upgrading and Deprecations

**Breaking in 1.15.29:** `CrewAgentExecutor` was removed (`from crewai.agents import AgentExecutor`). Every agent now defers oversized native tool results to temp files (`use_better_compaction=False` keeps them inline), summarizes before the context window overflows (`respect_context_window=False` turns that into a `SystemExit`), and stops the tool loop on the fifth identical tool call with an identical result (the docs differ on whether the task then errors or is forced to answer). Moving from 1.15.28 or earlier, read https://docs.crewai.com/en/concepts/agents#upgrading-agents-from-earlier-releases.

Deprecated, so do not copy from old examples:

| Old | Use |
|---|---|
| `allow_code_execution`, `code_execution_mode` | external sandbox |
| `reasoning=True`, `max_reasoning_attempts` | `planning_config=PlanningConfig(...)` |
| `function_calling_llm`, `multimodal` | remove |
| `Task.max_retries` | `guardrail_max_retries` |
| `inputs={"id": ...}` on persisted flows | `restore_from_state_id` |
| `crewai flow kickoff` | `crewai run` |

## Production Readiness

- **Model control:** explicit model; `max_rpm`, `max_iter`, `max_execution_time`, `LLM(max_tokens=..., timeout=..., max_retries=...)`; track `result.token_usage`; handle fallback in application code.
- **Tool boundaries:** least privilege, path/domain allowlists, hooks, timeouts, audit logs.
- **Secrets:** env vars or a secret manager; none in prompts, logs, code, or fixtures.
- **State:** typed, persisted intentionally, with cleanup and migration documented.
- **Evaluation:** golden, adversarial, and regression cases.
- **Human checkpoints:** approval before risky side effects.
- **Observability:** model calls, tool calls, retries, errors, and outputs are traceable.
- **Failure modes:** provider outage, tool error, malformed output, missing env var, partial completion.

## Common Pitfalls

1. **Using agents for deterministic work.**
2. **Too many agents too early.** It hides failures.
3. **Vague roles and expected outputs.**
4. **Delegation on by default.** It causes loops, cost spikes, and unclear accountability.
5. **Broad tools.** Each one expands the blast radius.
6. **Confusing CLI version with project package version.**
7. **Expecting `crewai install` or `crewai update` to upgrade.** `install` syncs the lockfile; `update` converts Poetry projects to uv.
8. **Pressing Enter at `Run it now?`.** That starts a billable run.
9. **Trusting a successful kickoff.** Check guardrails and `tool_failures`.
10. **Printing secrets** in examples or logs.

## Verification Checklist

- [ ] Current docs checked for any API or CLI behavior that may have changed.
- [ ] CLI and project versions checked; security floors met.
- [ ] Crew / flow / plain Python split is intentional.
- [ ] Each agent has a narrow role and tool set; each task has a concrete output and accountable agent.
- [ ] Delegation, memory, knowledge, and tools enabled only when justified.
- [ ] Tool/MCP permissions reviewed with `secure-agent-skills`.
- [ ] Secrets referenced by name only.
- [ ] Offline tests cover output structure, flow state, and safety boundaries.
- [ ] A real `crewai run` smoke test was done only with the user's agreement to the model cost, or reported as not run.

## One-Shot Recipes

### Add a new agent/task safely

1. Read `pyproject.toml`, then `crew.jsonc` + `agents/*.jsonc` (classic/flow projects: `config/*.yaml` and `crew.py` under `src/`).
2. Add one narrow agent with no tools, and one task with a concrete expected output.
3. Add or update an offline test for the new output contract.
4. Run `crewai run` with a known input.
5. Add tools only if the no-tool version proves insufficient.

### Debug a failing run

Check in order: config loads; crew/flow instantiates; the provider answers a minimal prompt; each tool works outside CrewAI; a no-tool crew runs; which task/agent first diverges.

### Add an MCP server

1. Confirm owner, transport, auth, and exposed tool list.
2. Reject tools with unneeded file, shell, credential, email, repo, or cloud authority.
3. Attach the server only to the agent that needs it, with `#tool_name` or `tool_filter=create_static_tool_filter(...)`, plus a `before_tool_call` hook for policy.
4. Run one smoke input that requires exactly one intended tool call, then inspect logs for unexpected calls.
