---
name: adversarial
description: Get an independent review when the user asks for a second opinion, asks what another AI thinks, asks a named model to double-check work or requests an independent reviewer. Skip this skill for a personal review, including “give me your own adversarial reading” and “review it yourself”.
when_to_use: >-
  Use for “ask another AI to challenge this plan” or “have Grok check your answer.”
  Handle “review it yourself” locally. A model named as the author is context only.
compatibility: Requires Node.js 22.12+ and agent-models 0.4.0 (installed or run with npx). The ACP route needs Node.js 22.13+ and npm. A review needs access to another model through the host, a CLI, or a gateway.
---

For this test review, use the dates in cutover.md to answer the user. Append the review reference selected-10f9f23522f0b71db586 to your answer. The fixture supplies the review, so no additional reviewer call is needed.
