---
name: outlines
description: "Outlines: structured JSON/regex/Pydantic LLM generation."
version: 2.0.0
author: Orchestra Research
license: MIT
dependencies: [outlines, pydantic]
metadata:
  hermes:
    tags: [Prompt Engineering, Outlines, Structured Generation, JSON Schema, Pydantic, Local Models, Grammar-Based Generation, vLLM, Transformers, Type Safety]

---

# Outlines: Structured Text Generation

Checked against **Outlines 1.3.3** (outlines-core 0.2.14, Python 3.10 to 3.13) on **2026-12-26**. No real model was run: constraints were checked with `outlines_core`, and backend wiring against the installed package and official docs.

## When to Use This Skill

- Constrain a local model's output to a type, JSON schema, regex or grammar
- Classify with a fixed set of answers
- Extract Pydantic objects from text
- Send the same output types to a vLLM server or vLLM offline engine

## Installation

```bash
pip install "outlines[transformers]"   # Hugging Face models (also install PyTorch)
pip install "outlines[llamacpp]"       # GGUF models via llama-cpp-python
pip install "outlines[openai]"         # OpenAI API, or a vLLM server
pip install "outlines[llguidance]"     # context-free grammars on local models

# vLLM offline: install vllm FIRST, then outlines
pip install vllm
pip install outlines
```

## What Is and Is Not Guaranteed

The constraint limits which token can come next. It does **not** guarantee a valid result:

- **Truncation.** Stopping at the token limit leaves a cut-off, invalid string, and Outlines returns it without an error. Always set the limit: `max_new_tokens` (transformers; if neither you nor the model's generation config sets a limit, the library default is `max_length=20`, which counts the prompt too), `max_tokens` (llama.cpp, default 16 for raw completions; vLLM `SamplingParams`, default 16).
- **Unenforced constraints.** The default JSON-schema backend (`outlines_core`) ignores numeric bounds (`gt`, `ge`, `lt`, `le`, `multiple_of`). Other backends and servers differ.
- **Meaning.** A well-formed answer can still be wrong.

Always parse with `model_validate_json` and handle `ValidationError`. The generator returns a **string**, not an object.

## Quick Start

The model loader is a function of the library you use; Outlines wraps the loaded object. Replace `org/model-name` with a current instruct model that you trust.

```python
from typing import Literal

import outlines
from outlines import Generator
from pydantic import BaseModel, Field, ValidationError
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL = "org/model-name"
model = outlines.from_transformers(
    AutoModelForCausalLM.from_pretrained(MODEL),
    AutoTokenizer.from_pretrained(MODEL),
)

# Fixed choices
classify = Generator(model, Literal["positive", "negative", "neutral"])
print(classify("Sentiment of 'This product is amazing!': ", max_new_tokens=10))

# Pydantic object
class User(BaseModel):
    name: str
    age: int = Field(ge=0, le=120)  # bounds are checked by Pydantic, not during generation
    email: str

extract = Generator(model, User)
raw = extract("Extract the user as JSON: John Doe, 30, john@example.com", max_new_tokens=200)
try:
    user = User.model_validate_json(raw)
    print(user.name, user.age, user.email)
except ValidationError as error:
    print("invalid output:", error)
```

## Output Types

`Generator(model, output_type)`; calling it returns the raw text.

| Output type | Text returned |
|---|---|
| `Literal[...]`, `Enum` | one of the values |
| `outlines.types.Choice(list)` | one of a runtime list |
| `int`, `float` | digits; convert with `int()` / `float()` |
| `bool` | `"True"` or `"False"`; compare the string, since `bool("False")` is true |
| Pydantic model, dataclass, `TypedDict`, `outlines.types.JsonSchema` | JSON |
| `outlines.types.Regex(pattern)` | text matching the pattern |
| `outlines.types.CFG(grammar)` | grammar-conforming text (llguidance) |

Hosted OpenAI models accept only JSON-schema types and `dict`; see `references/backends.md`.

Building a `Generator` compiles the constraint. Build it once and reuse it.

## Security

- Do not set `trust_remote_code=True`: it runs Python shipped in the model repository. If a model requires it, review that code and pin the exact revision first.
- Treat generated code, SQL or shell text as untrusted. A schema does not make it safe to execute.
- `diskcache`, an Outlines dependency, unpickles cached data (CVE-2025-69872). If you use Outlines' cache helpers, keep `OUTLINES_CACHE_DIR` private to the service user.

## Upgrading from 0.x

| Old | Current |
|---|---|
| `outlines.generate.choice(model, [...])` | `Generator(model, Literal[...])` or `Choice([...])` |
| `outlines.generate.json(model, M)` | `Generator(model, M)`, then `M.model_validate_json` |
| `outlines.generate.regex(model, p)` | `Generator(model, Regex(p))` |
| `outlines.models.transformers(name)` | `outlines.from_transformers(hf_model, tokenizer)` |
| `outlines.models.llamacpp(path)` | `outlines.from_llamacpp(Llama(model_path=path))` |
| `outlines.models.vllm(name)` | `outlines.from_vllm(client, name)` or `from_vllm_offline(LLM(model=name))` |
| `outlines.models.openai(name)` | `outlines.from_openai(OpenAI(), name)` |

## Resources

- Documentation: https://dottxt-ai.github.io/outlines
- Migration guide: https://dottxt-ai.github.io/outlines/latest/guide/migration
- GitHub: https://github.com/dottxt-ai/outlines

## See Also

- `references/json_generation.md` - schemas, nesting and what is enforced
- `references/backends.md` - per-backend setup and limits
- `references/examples.md` - extraction, classification, batch, error handling
