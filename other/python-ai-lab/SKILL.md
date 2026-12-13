---
name: python-ai-lab
description: Guide and operational standard for prototyping, testing, benchmarking, and iterating on AI backends and web interfaces using modern Python (Quart, Litestar, Pydantic v2, HTTPX2, pytest-mock). Enforces <=4B open-weight model benchmarking, deterministic synchronous unit testing, and fail-fast configuration.
---

# Python AI Lab: Prototyping, Testing & Benchmarking Standard

This skill guides AI agents and developers in scaffolding, testing, and benchmarking modern Python AI prototypes and web interfaces. It focuses on rapid iteration, deterministic testing, empirical telemetry, and lean architectures.

---

## 1. Primary Mandate & Core Principles

1. **Prototype First**: Build fast, testable, and lean prototypes of AI backends and web interfaces. Avoid premature optimization, heavy DevOps/orchestration, or over-engineered enterprise setups.
2. **Deterministic & Fast Testing**: Emphasize automated test harnesses (`pytest`, `pytest-mock`, deterministic mocks, replay fixtures) that enable instant validation of prototypes without flaky network calls or LLM API costs.
3. **Cross-Model & Intra-Model Benchmarking**:
   - **Cross-Model Benchmarking**: Systematically benchmark prototypes across open-weight instruction-tuned LLMs with $\le 4\text{B}$ total/effective parameters:
     - `gemma-4-e4b-it` (primary versatile 4B instruction model)
     - `gemma-4-e2b-it` (lightweight edge-optimized 2B model)
     - `gemma-3-1b-it` (ultra-fast 1B instruction model)
     - `functiongemma-270m-it` (specialized compact tool-calling model)
   - **Intra-Model Benchmarking**: Benchmark and ablate the _same_ model across prompt variants, few-shot exemplars, temperature/hyperparameters, and Pydantic schema guardrails.
4. **User Satisfaction Metrics**: Evaluate prototypes on conversational repair on user corrections, ambiguity disambiguation, concise empathetic tone, and low latency streaming responsiveness (TTFT).

---

## 2. Configuration & Secrets (`app/config.py`)

- **Fail-Fast Principle**: Validate all configuration at startup using `pydantic-settings` (`BaseSettings`).
- **Secret Protection**: Wrap all API keys and credentials in `SecretStr` to prevent accidental logging or trace leaks.
- **Module-Level Singleton Pattern**:
  ```python
  # app/config.py
  from pydantic import SecretStr
  from pydantic_settings import BaseSettings, SettingsConfigDict

  class Settings(BaseSettings):
      model_config = SettingsConfigDict(
          env_file=".env",
          env_file_encoding="utf-8",
          extra="ignore"
      )
      openai_api_key: SecretStr
      default_model: str = "gemma-4-e4b-it"
      max_concurrency: int = 10

  settings = Settings()
  ```

---

## 3. Testing Architecture: `/tests` vs. `/benchmarks`

Establish a strict architectural separation between **unit tests** and **live benchmarks**:

### A. Unit Tests (`/tests`) - Fast & Deterministic (Synchronous Default & `pytest-asyncio` for Async Handlers)

- **Default to synchronous tests (`def test_*`)**: For domain schemas, prompt assembly, and standard route logic, use synchronous tests with `pytest-mock` (`mocker.patch`). Mocks return in microseconds ($\approx 0.01\text{ms}$) with zero event-loop overhead.
- **Async tests (`async def test_*`)**: When testing Quart endpoints directly (`async with app.test_app() as test_app:` + `test_app.test_client()`) or Litestar ASGI controllers (`AsyncTestClient`), write native `async def test_*` functions supported by `pytest-asyncio` (`asyncio_mode = "auto"` with function loop scope) so `@app.while_serving` / ASGI lifespan hooks run cleanly.
- In both sync and async tests, replace all external LLM and network calls with in-memory mocks (`MagicMock` / `AsyncMock`).
- Example (Sync):
  ```python
  def test_chat_service_completion(mocker):
      mock_create = mocker.patch("openai.resources.chat.completions.Completions.create")
      mock_create.return_value.choices = [
          mocker.MagicMock(message=mocker.MagicMock(content="Mocked response"))
      ]
      res = generate_answer("Hello")
      assert res == "Mocked response"
  ```
- Example (Async via `pytest-asyncio`):
  ```python
  async def test_async_in_route_benchmark(mocker):
      mock_client = mocker.AsyncMock()
      mock_client.chat.completions.create.return_value.choices = [
          mocker.MagicMock(message=mocker.MagicMock(content="Async analysis"))
      ]
      res = await evaluate_candidate(mock_client, mocker.AsyncMock(), "gemma-4-e4b-it", "test prompt")
      assert res.model == "gemma-4-e4b-it"
  ```

### B. Live Benchmarks (`/benchmarks`) - Concurrent `asyncio.run()`

- Live evaluations query real LLM endpoints over the network.
- Use `AsyncOpenAI`, `asyncio.gather()`, and `asyncio.Semaphore(10)` to safely saturate rate limits.
- Execute as a standalone script via Python's built-in `asyncio.run()`—no pytest plugins required:
  ```python
  import asyncio
  from openai import AsyncOpenAI

  async def run_matrix(models: list[str], test_cases: list[str]):
      sem = asyncio.Semaphore(10)
      client = AsyncOpenAI()
      async def run_one(model, case):
          async with sem:
              return await client.chat.completions.create(model=model, messages=[{"role": "user", "content": case}])
      tasks = [run_one(m, c) for m in models for c in test_cases]
      return await asyncio.gather(*tasks)

  if __name__ == "__main__":
      results = asyncio.run(run_matrix(["gemma-4-e4b-it", "gemma-4-e2b-it"], ["Hello!"]))
  ```

### C. In-Route Benchmarks with Quart & `httpx2`

- When triggering multi-model benchmarks or prompt ablations directly from a Quart route or Jinja2 dashboard, use native `async def` view handlers.
- Fan out concurrently using `asyncio.gather()`, `AsyncOpenAI`, and non-blocking `httpx2.AsyncClient` for tool calls, returning rendered Jinja2 templates directly in ~2.5s without Redis or Celery.
- Unit tests for these endpoints remain fast and deterministic via Quart's `test_client()` under `pytest-asyncio` with `pytest-mock`.

---

## 4. Real-Time Token Streaming (SSE)

### Quart Async Backend

Always initialize pooled async clients inside `@app.while_serving` and wrap native SSE async generators in `try / except asyncio.CancelledError / finally` so upstream streams close immediately on client disconnect:

```python
@chat_bp.post("/stream")
async def stream_chat():
    async def generate():
        stream = await client.chat.completions.create(model="gemma-4-e4b-it", stream=True, messages=...)
        try:
            async for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                if delta:
                    yield f"data: {json.dumps({'token': delta})}\n\n"
            yield "data: [DONE]\n\n"
        except asyncio.CancelledError:
            raise
        finally:
            await stream.close()

    return Response(
        generate(),
        mimetype="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no", "Connection": "keep-alive"}
    )
```

### Client Consumption Choices

- **Zero-Dependency Browser UI (Quart + Jinja2 + Native JS)**:
  Use `fetch("/api/chat/stream", { method: "POST", signal: controller.signal })` + `response.body.getReader()` for direct POST SSE streaming and `AbortController` cancellation—no external `<script>` libraries needed. Test rendered Jinja2 HTML using `BeautifulSoup4` and lint templates with `djlint`.
- **Resilient Python Client (HTTPX2)**:
  Use `httpx2.AsyncClient()` with `client.stream("POST", url)` and `aiter_lines()` for non-blocking token consumption in Python services, background workers, and evaluation harnesses.

---

## 5. Resilient External HTTP Integrations (HTTPX2)

- **Async Connection Pooling**: Use `httpx2.AsyncClient()` with `httpx2.Limits(max_connections=100, max_keepalive_connections=20)` and OS-native trust stores for external tools, search APIs, and webhooks.
- **Structured Timeouts**: Always specify granular timeouts via `httpx2.Timeout(connect=3.0, read=30.0, write=10.0, pool=5.0)`.
- **Deterministic Unit Testing**: Mock `httpx2.AsyncClient.send()` using `pytest-mock` (`mocker.patch.object(client, "send")`). Tests execute in milliseconds with zero network sockets.

---

## 6. The ASGI Modernization Decision Matrix: Quart vs. Litestar

When scaling a synchronous Flask AI backend to asynchronous ASGI to support high-concurrency LLM streaming:

- **Road A: Zero-Rewrite Pallets ASGI (Quart + Hypercorn)**:
  - Official Pallets async framework sharing 99% Flask API compatibility.
  - Drop-in async Blueprints and task-local async contexts (`request`, `current_app`).
  - Convert `stream_with_context(generate())` to native `async def generate(): async for chunk in stream: yield ...`.
  - Non-blocking coroutines eliminate WSGI worker threadpool exhaustion on streaming connections.
  - Run with `hypercorn app:app --bind 0.0.0.0:8000 --workers 4`.
  - Test with `quart.testing.QuartClient` and `pytest-asyncio`.

- **Road B: Clean-Architecture ASGI (Litestar + Granian)**:
  - Class-based Controllers and automated Pydantic DTO validation at the framework boundary.
  - Compile-time dependency injection (`Provide()`), eliminating thread-local and global proxies.
  - Peak throughput on Rust-based Granian ASGI server.
  - Run with `granian --interface asgi app:app --host 0.0.0.0 --port 8000 --workers 4`.
  - Test with Litestar's `TestClient` / `AsyncTestClient` with dependency overrides.
