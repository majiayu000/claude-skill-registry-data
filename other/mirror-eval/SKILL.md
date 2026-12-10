---
name: "mirror-eval"
description: "AI-first 1-to-1 mirrored evaluation harness (`tests/evaluator.py`) for verifying Python modules without pytest boilerplate. Enforces exact src/ -> tests/ path mirroring, 100% def/async def symbol parity (including all private _helpers), raise-path coverage, anti-cheat tautology detection, None-return state verification, and in-memory AST mutation testing."
version: "1.0.0"
tags: ["testing", "evaluation", "ast", "mutation-testing", "functional-correctness", "mirror-eval"]
---

# Mirror-Eval: 1-to-1 Functional Correctness Evaluation Skill

> *"No exception ≠ Correct behavior. Every `def` in source must prove its return value, error path, and state mutation against a 1-to-1 mirrored spec."*

Use `tests/evaluator.py` instead of writing boilerplate `pytest` files for module and unit verification.

---

## 1. Two Canonical Commands

### Command 1 — Terminal Evaluation (Full Gate + Execution + Mutation Check)
```bash
# Single file pair
python tests/evaluator.py src/apps/sse/helpers/broker.py tests/apps/sse/helpers/broker.py

# Entire directory pair (auto-discovers all mirrored *.py pairs)
python tests/evaluator.py src/apps/sse tests/apps/sse
```

### Command 2 — Terminal + Save JSON Report in Test Script Location
```bash
# Saves tests/apps/sse/helpers/broker.eval.json alongside the spec file
python tests/evaluator.py src/apps/sse/helpers/broker.py tests/apps/sse/helpers/broker.py --json

# Directory mode: saves <stem>.eval.json beside each spec AND tests/apps/sse/eval_report.json
python tests/evaluator.py src/apps/sse tests/apps/sse --json
```

*(Emergency debug only: `--no-mutate` skips mutation spot-checking. Never mark a task done without full default mutation check passing.)*

---

## 2. Hard Rules (Enforced Mechanically by `ast_gate.py`)

1. **Exact `tests/` Mirror Path (`PATH_MISMATCH`):**
   - Source `src/<rel_path>.py` MUST map to `tests/<rel_path>.py`.
   - Never create extra test files outside the exact mirror path (`tests/apps/sse/helpers/broker.py` for `src/apps/sse/helpers/broker.py`).
2. **100% Symbol Parity Including ALL `_helper` Defs (`MISSING_SPEC` / `ORPHAN_SPEC`):**
   - Every top-level `def`/`async def` and every class method (public, private `_helper`, `@property`, `@classmethod`, `@staticmethod`) in `<source.py>` MUST have an identically named `def` in `<spec.py>`.
   - Zero helpers may be skipped. Only `Protocol` stub bodies (`...`) and `__init__` (covered via class `factory()`) are exempt.
   - Deleting or renaming a `def` in source without updating the spec fails immediately (`ORPHAN_SPEC`).
3. **Mandatory Error Cases (`MISSING_ERROR_CASE`):**
   - If the source `def` AST contains any `raise ...` statement, the mirrored spec MUST include at least one `raises=...` case.
4. **Mandatory State Checks for `-> None` Functions (`MISSING_STATE_CHECK`):**
   - Any function annotated `-> None` cannot pass with `expect=None` alone. Every non-raising case MUST supply `verify_state=lambda obj: ...` or `verify_return=...`.
5. **Anti-Cheat Enforcement (`EMPTY_SPEC`, `TAUTOLOGY_CHEAT`, `SILENT_SWALLOW`):**
   - Returning `[]` fails.
   - Computing `expect=source_fn(...)` inside the spec fails.
   - Writing `except ...: pass` inside a spec `def` fails.
6. **Hermetic Isolation:**
   - Always construct fresh mutable objects (`FakeRedis()`, `asyncio.Event()`, queues) inside `target=lambda: ...` or inside the spec `def` (never share a module-level mutable instance across cases or mutant runs).

---

## 3. Declarative Spec DSL (`from tests.evaluator import ...`)

Import all primitives from `tests.evaluator`:
```python
from tests.evaluator import Case, Scenario, Step, cases_from_json
```

### Allowed Fixture Helpers in `<spec.py>`
- Helper classes prefixed with `Fake*`, `Stub*`, `Mock*`, `Dummy*`
- Helper functions prefixed with `fixture_*`, `make_*`, `build_*`
- Inside mirrored classes: `@staticmethod def factory() -> RealClass`

### Pattern A — Pure Function / Method (`Case`)
```python
def _supports_psub():
    return [
        Case(name="full_redis", args=(FakeFullRedis(),), expect=True),
        Case(name="minimal_redis", args=(FakeMinimalRedis(),), expect=False),
    ]
```

### Pattern B — External JSON Data Table (`cases_from_json`)
Put pure JSON-serializable input/output tables in `<stem>.cases.json` next to `<spec.py>`:
```json
{
  "_replay_key": [
    { "name": "with_scope", "args": ["jobs", "job-42"], "expect": "sse:replay:jobs:job-42" },
    { "name": "empty_scope", "args": ["jobs", ""], "expect": "sse:replay:jobs:__all__" }
  ]
}
```
Bind in one line inside the mirrored `def`:
```python
class SseChannelBroker:
    def _replay_key(self):
        return cases_from_json("broker.cases.json", "_replay_key")
```
*(JSON rows support pure data fields: `name`, `args`, `kwargs`, `expect`, `max_items`. Write exception checks in Python via `Case(raises=...)`.)*

### Pattern C — Exception Verification (`raises` + `match`)
```python
def check_capacity(self):
    return [
        Case(name="under_limit", expect=None, verify_state=lambda b: b.active_connections == 0),
        Case(
            name="at_limit_raises",
            setup=lambda b: (b.subscribe("jobs", scope="j1"), b.subscribe("jobs", scope="j2")),
            raises=RateLimitError,
            match="SSE connection limit reached (2)",
            teardown=lambda b: b.stop(),
        ),
    ]
```

### Pattern D — Multi-Step Stateful Lifecycle (`Scenario` + `Step`)
```python
def unsubscribe(self):
    return [
        Scenario(
            name="subscribe_then_unsubscribe_cleans_all",
            steps=[
                Step("subscribe_ready", args=("jobs",), kwargs={"scope": "j1"}, verify_return=lambda s: s.scope == "j1"),
                Step(
                    "unsubscribe",
                    args=lambda ctx: (ctx.prev,),
                    expect=None,
                    verify_state=lambda b: b.active_connections == 0 and b.active_listener_count == 0,
                ),
            ],
        ),
    ]
```

### Pattern E — `async def` & `AsyncGenerator`
- `async def` functions/methods are awaited automatically with `Case.timeout` (default `2.0s`).
- `AsyncGenerator` functions (e.g., `iter_frames`) automatically collect yielded items up to `max_items=N` and close the generator in `finally:`.

---

## 4. Writing Intended-Contract Specs (Never Mirror Current Bugs)

> *"An output matching the current code does NOT prove the algorithm is correct. Derive `expect=`, `raises=`, and `verify_state=` from what the function MUST do in the real world—not from what its buggy body currently happens to return."*

### Contract-First Rule
1. **Read the contract before the body:** Derive expected behavior from the module `README.md`, schema invariants (`schema/`), security policy, and real external protocol semantics (Redis, SQL, HTTP/SSE, OS).
2. **Never weaken a failing contract case to force green:** When a contract-based `Case` fails against the current source file, that failure is a **real bug discovery** — fix the source code (or report the bug explicitly), never rewrite `expect=` to match the broken output.
3. **Model real protocol constraints inside `Fake*` doubles:** A `FakeRedis` or `FakeDB` that is more permissive than production hides production outages. Replicate real failure modes and isolation boundaries.
4. **Always include adversarial & boundary rows:** Empty/whitespace strings, `None`/missing IDs, prefix collisions (`"job"` vs `"jobs"`), exact thresholds (`n-1`, `n`, `n+1`), same-millisecond ties, expired state, and duplicate calls.

### Bad (Implementation-Mirrored) vs Good (Intended-Contract) Examples

#### 1. Prefix Collision Boundary (Don't Assert the Buggy Wildcard)
```python
# BAD — mirrors the current implementation string even if it collides with sibling channels
Case(
    name="uses_wildcard",
    args=("job", ("job", ""), asyncio.Event()),
    verify_state=lambda b: b._redis().subscribe_calls == ["psub:sse:job*"],
)

# GOOD — asserts the intended isolation contract: channel "job" must never match "sse:jobs"
Case(
    name="job_pattern_does_not_match_jobs_channel",
    args=("job", ("job", ""), asyncio.Event()),
    verify_state=lambda b: all(
        not fnmatch.fnmatch("sse:jobs:scope:1", call.removeprefix("psub:"))
        for call in b._redis().subscribe_calls
        if call.startswith("psub:")
    ),
)
```

#### 2. Security Invariant (Fail-Fast on Missing Identity)
```python
# BAD — copies buggy `caller.user_id or ""` fallback as expected output
Case(
    name="empty_user_id_gets_empty_scope",
    args=(StreamRequest(channel="reports"), CallerIdentity(authenticated=True, user_id=None)),
    expect=AccessGranted(channel="reports", enforced_scope=""),
)

# GOOD — enforces security contract: authenticated non-admin without user_id must NEVER get wildcard scope ""
Case(
    name="authenticated_without_user_id_is_rejected",
    args=(StreamRequest(channel="reports"), CallerIdentity(authenticated=True, user_id=None)),
    raises=AuthenticationError,
)
```

#### 3. Faithful `Fake*` Protocol Semantics (Real Redis 7+ Isolation)
```python
# BAD — FakeRedis delivers spublish() into psubscribe() queues (impossible in real Redis 7+)
# This creates a false PASS while production admin streams silently receive zero events.

# GOOD — FakeRedis keeps standard pubsub (`publish`/`subscribe`/`psubscribe`)
# strictly separate from sharded pubsub (`spublish`/`ssubscribe`), matching real Redis 7+.
# Any code expecting `psubscribe` to receive `spublish` immediately FAILS in evaluator.py.
```

#### 4. Boundary & Replay Resync Contract (Exact Ties & Expired State)
```python
# BAD — only tests spaced timestamps (100, 200, 300) and misses same-ms drops
Case(name="fallback", args=([e100, e200, e300], "150-z"), expect=[e200, e300])

# GOOD — tests same-millisecond boundary AND expired Last-Event-ID snapshot recovery
Case(name="same_ms_after_exact_id_not_dropped", args=([e100a, e100b], "100-aaaa"), expect=[e100b])
Case(name="expired_last_event_id_triggers_snapshot_resync", ...)
```

#### 5. Fail-Fast Error Contract (Tony Hoare Rule)
```python
# BAD — codifies silent swallowing as expected behavior
Case(name="bad_event_returns_none", args=(invalid_event,), expect=None)

# GOOD — enforces typed fail-fast contract so schema/routing bugs surface immediately
Case(name="unregistered_source_fails_fast", args=(invalid_event,), raises=ValidationError)
```

### Contract-Spec Authoring Checklist
- [ ] Every `expect=` came from the domain specification, not by running the function and copying its output.
- [ ] Every security/ownership function tests unauthorized, cross-user, and malformed identity inputs.
- [ ] Every boundary (`<`, `<=`, `>`, `>=`, capacity limit, payload limit) tests `limit - 1`, `limit`, and `limit + 1`.
- [ ] Every `Fake*` double enforces real external protocol limits (not permissive shortcuts).
- [ ] Every `-> None` mutator verifies concrete post-condition state via `verify_state=`.

---

## 5. Mandatory Agent Execution Loop

Whenever you create or edit any module under `src/`:
1. **Derive the intended contract** from module docs, schemas, and real protocol rules before writing `expect=`.
2. **Create/Update the exact mirror spec** at `tests/<same_relative_path>.py` (and optional `<stem>.cases.json` for pure tables).
3. **Run Command 1:** `python tests/evaluator.py src/<rel>.py tests/<rel>.py`
4. **Resolve every finding:**
   - `MISSING_SPEC` / `ORPHAN_SPEC` → synchronize 1-to-1 with source `def`s.
   - `MISSING_ERROR_CASE` → add `raises=...` case for every exception path.
   - `FAIL` / `TIMEOUT` → inspect `Expected` vs `Actual` diff; if the spec reflects the intended contract, **fix the source code bug** (never weaken the spec to match broken code).
   - `[SURVIVED]` mutant → add a boundary or branch case that kills the surviving mutant (e.g., partial capability for `and -> or`, exact boundary for `< -> <=`).
5. **Save verification artifact when requested:** `python tests/evaluator.py src/<rel>.py tests/<rel>.py --json`
