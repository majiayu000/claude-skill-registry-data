---
name: first-principles-answer
version: "1.0.0"
user-invocable: true
description: "Give the essential reason for a decision or answer under an exact character budget, without restating surface facts. Use whenever the user says 「从第一性原理出发」「用 N 字说明」「一句话说清关键点」「真正的关键点是什么」「为什么推荐 A 而不是 B」「压缩到 N 字」「说重点」「本质是什么」 or asks for \"from first principles\", \"in 32 characters/words\", \"the real key point\", \"why A over B\", \"terse rationale under a count limit\". Also use when a long argument must be compressed to a hard budget. Do NOT use for concept teaching (explain-clearly), root-cause diagnosis (essence-diagnosis), or broad strategy exploration (think-big)."
---

# First-Principles Answer

> State the one causal property that decides the answer, then fit it into the exact budget. The value is the property, not a shorter summary.

## When to use

Use this when the user asks for a compressed answer with a hard limit: a decision rationale, a comparison verdict, or a key point in N characters or words. Typical shapes are "from first principles, explain in 32 characters why A over B" and "in one sentence, what is the real key point".

Route elsewhere when the request is:

- A concept or mechanism explanation ("what is X", "how does X work") → `explain-clearly`
- Root-cause diagnosis of a complex problem → `essence-diagnosis`
- Broad strategy or opportunity exploration → `think-big`

## Workflow

1. **Extract the ask.** Identify the subject, the options (when it is a decision), the budget N, and the unit the user used: characters or words. If the user says "字", count Chinese characters and Latin/digit tokens; if "words", count whitespace-separated words and still count each CJK character as one.
2. **Find the essence.** Ask what property makes one option better: a contract, a coupling direction, a reversibility difference, an information asymmetry, a cost structure. Strip names, UI details, scheduling, and implementation labels. The essence is usually a relation ("A aligns with X; B violates X"), not a list.
3. **Draft two or three candidates.** Each candidate should be one causal sentence with the form "X is essentially Y; A does Y; B does not" or "A preserves X; B trades X for Z". Pick the one that carries the decisive relation in the fewest units.
4. **Compress to budget.** Drop adjectives, examples, hedges, and restated premises first. Keep the subject, the causal verb, and the contrast. When the budget is very small, keep only the contrast and let the context supply the rest.
5. **Verify the count before delivery.** When a runtime is available, run the bundled counter beside this file (`node <skill-dir>/scripts/count-units.mjs "<sentence>"`, or add `--words` for a word budget) and compare its `units` value with N. Otherwise apply the counting rule below by hand. If the sentence exceeds N, remove units and re-count. Never deliver an over-budget sentence.

## Counting rule

- **Character or 字 budget:** one CJK character counts as 1; one contiguous run of Latin letters or digits counts as 1 token (`A`, `B`, `API`, `v2` each count as 1); punctuation and whitespace count as 0.
- **Word budget:** one whitespace-separated chunk containing a Latin/digit word counts as 1; each CJK character inside a chunk counts as 1; punctuation and whitespace count as 0.
- `<skill-dir>/scripts/count-units.mjs` implements the character rule; `--words` implements the word rule. The default output is the answer sentence alone. Add a second line `count=N` only when the user asks for proof of the count or the request is ambiguous about the unit.

## Output contract

- Return only the answer: one sentence or one compact contrast. No preamble, no "here is", no bullet list, no explanation of the method.
- Answer in the user's language. Preserve the user's labels for A and B when they are short.
- Make the sentence stand alone: a reader who sees only it should understand the decisive reason.
- Prefer a causal verb ("preserves", "couples", "aligns with", "trades") over evaluative adjectives ("better", "cleaner").
- When the budget cannot hold the reason, keep the strongest contrast and omit the supporting clause. State the limit only if the user asks.

## Evidence and uncertainty

- Use the conversation as the primary source. When the question references code, a document, or a repository decision, read the relevant evidence before compressing.
- Never invent a fact, path, API, or number to make the sentence fit.
- When the inputs are insufficient to identify the decisive property, say what is missing in one short sentence within the budget. Example: `A、B未定义，无法判断。`
- When two properties are equally decisive, choose the one that would change the user's decision if it were false.

## Calibrated examples

**Example 1 — Chinese, 32 units**

Input: 从第一性原理出发，32字说明为什么保留标准透传网关（A），而不是把同一套 JSON 协议塞进老表单接口（B）。

Output:

接口本质是协议契约：A对齐标准全链零翻译，B混载冲突协议徒增维护成本。

Count: 30 CJK characters + `A` + `B` = 32.

**Example 2 — English, 10 words**

Input: In 10 words, why reuse a connection pool instead of opening a connection per request?

Output:

Pooling reuses connections; it avoids repeated handshake and setup cost.

Count: 10 words.

**Example 3 — insufficient input**

Input: 从第一性原理出发，15字说明为什么推荐 A 而不是 B。

Output:

请先定义A和B。

Count: 5 CJK characters + `A` + `B` = 7, within 15.

## Boundaries

- This skill compresses a decision or answer to a hard budget. It does not teach a concept, diagnose a root cause, or expand a strategy.
- The decisive property comes before the wording. If the draft is short but only restates the question, it has failed even when the count is correct.
- The budget is a ceiling, not a target. A shorter sentence that keeps the causal relation is better than a padded sentence that reaches N.
