---
name: cartesia-agents-multilingual
description: Set up a Cartesia Managed Agent to speak more than one language, through the Cartesia MCP server. Use when the user wants an agent that speaks another language, lets callers switch languages, serves callers in several languages, or sounds native in a language or accent; or when an agent answers in the wrong language, with the wrong accent, or reads numbers and dates wrongly in a language. Build and test the agent itself with the cartesia-agents skill.
compatibility: Requires the Cartesia MCP server (hosted at https://mcp.cartesia.ai/mcp, sign in through the Cartesia Playground).
---

# Multilingual Cartesia agents

An agent's languages are set in `config.language`, not in its instructions. This skill covers choosing the languages and a voice for each, how callers switch, what the instructions and knowledge need, and testing each language.

The rules in the cartesia-agents skill apply here too: make changes on the dev agent, look IDs up, and read before you write.

**Check before you advise.** Read the [Language](https://docs.cartesia.ai/agents/configuration.md#language) section of the configuration docs before telling the user how switching works. Where neither the docs nor this skill cover something, suggest testing it on a call rather than presenting a guess as fact.

## How languages work

The [Language](https://docs.cartesia.ai/agents/configuration.md#language) docs and the `config.language` fields in [Create Agent](https://docs.cartesia.ai/api-reference/agents/create.md) explain each field. In short:

- **`primary`** is where every call starts. **`additional`** holds up to 5 more, one per base language, so `en-US` and `en-GB` can't both be set.
- **Switching** happens through a system tool that is turned on automatically once `additional` has a language, and can't be configured itself. It isn't on the [System tools](https://docs.cartesia.ai/agents/system-tools.md) page and isn't set in `config.system_tools`. By default the agent switches only when the caller asks, so a short phrase in another language (which could be a mistaken transcription) doesn't cause a switch. To have the agent switch more readily, see [Instructions](#instructions-knowledge-and-tools).
- **`presets`** give an exact language or locale its own `voice_id` or `normalization`. Sending `presets` replaces the whole map, so read the agent with `get_agent` and include every preset to keep.

## Decide with the user

1. **Languages.** Which languages callers speak, and which one most calls should start in. Use a locale, such as `es-MX` rather than `es`, when the accent matters to the callers.
2. **A voice for each language.** A voice sounds native in every accent in its `accents` (read it with `get_voice`), not only the `is_native` one; see [Multilingual voices](https://docs.cartesia.ai/build-with-cartesia/capability-guides/multilingual-voices.md). Outside that list it falls back to its original accent without an error, so an `en-GB` primary on an `en-US`-only voice sounds American.
   - If the agent's voice lists the locale, it needs no preset.
   - Otherwise, suggest a preset with a voice that has that accent: search `list_voices` for the language, and pick one close to the agent's persona. Let the user listen in the Playground before choosing.
3. **How callers find out.** Callers won't know the agent speaks other languages unless they're told. If the user isn't sure how to tell them, some options:
   - A line in the introduction, in the other language: "... ¿En qué le puedo ayudar? Para español, solo dígalo." Every caller hears it, and a line in a second language may sound accented, so have the user listen before choosing it.
   - A line in the instructions to offer a switch when a caller speaks another configured language.
   - Instructions to switch as soon as the caller speaks another configured language, without waiting to be asked.
4. **Numbers and dates.** Each language reads them by its own conventions. Only when the user wants different ones, such as rupee amounts read the Indian English way in US English, set `normalization` in that language's preset. The [Language](https://docs.cartesia.ai/agents/configuration.md#language) docs list the accepted values.
5. **A starting language per call.** When the user knows each caller's likely language, such as from a page's locale:
   - **WebRTC and WebSocket calls:** the user's server creates a session for each call ([WebRTC](https://docs.cartesia.ai/api-reference/agents/create-webrtc-session.md), [WebSocket](https://docs.cartesia.ai/api-reference/agents/create-websocket-session.md)) with `config_overrides` that set `language`, `initial_message`, and the voice for that call. Sessions need the user's API key, so the MCP can't create them: explain the option and help write the server code.
   - **Phone calls and batches:** check the [outbound calling](https://docs.cartesia.ai/api-reference/agents/calls/create-outbound-call.md) docs for per-call config overrides. If they don't list any, suggest one agent per starting language.

Write the change with `update_agent` on the dev agent, with a `version_description` naming the languages added.

## Instructions, knowledge, and tools

- **Instructions.** They can stay in one language. If the agent doesn't sound natural in a language, these are optional lines to suggest for a short language section. Some models follow language instructions better than others, so if lines like these don't help, suggest trying another model from `list_agent_models`.
  - Saying every line the way a native speaker would, not translated word for word, including lines the prompt gives exactly.
  - Speaking the call's language for the whole reply, with that language's own fillers and reactions ("este" or "pues" in Spanish, "euh" or "bon" in French), never English ones.
  - What stays as written, such as the agent's name and brand or product names.
  - Numbers, dates, and times said the way a native speaker would, including ones from tools, while values passed to tools keep the format their descriptions give.
  - When to switch (on request, or more readily per step 3), and what to say when a caller asks for a language that isn't configured.
  - Code-switching (mixing languages within a reply) only where callers do, such as English technical terms in Hindi. Speech mixes cleanly only in some pairs, such as Hindi and English; see [Multilingual voices](https://docs.cartesia.ai/build-with-cartesia/capability-guides/multilingual-voices.md#switching-languages-mid-conversation).

  See the cartesia-agents-prompting skill.
- **Introduction.** Keep it in the primary language, apart from any line offering the switch.
- **Knowledge base.** Documents in one language are translated by the agent as it answers, so the wording isn't checked against an approved translation. Where exact wording matters, such as policies or legal terms, suggest the user add translated documents. See the cartesia-agents-knowledge-base skill.
- **Tools.** Results come back in whatever language the endpoint uses, and the agent reads them out in the caller's language. Callers may give values in their own language, such as a date said in Spanish, so parameter descriptions should say the format the endpoint expects. See the cartesia-agents-tools skill.

## Test each language

Run test calls on the dev agent (see the cartesia-agents skill) covering:

- asking to switch at the start of a call, partway through, and back again
- a caller who simply starts speaking another configured language without asking
- a short phrase in another language, which should not switch
- names, numbers, prices, and dates in each language
- a knowledge question and a tool call after switching

To check across many calls, add a metric such as "Did the agent reply in the language the caller asked for?".

| Symptom | Look at |
|---|---|
| Stays in the primary language after the caller asks | Whether the language is in `language.additional` |
| Doesn't switch when the caller just speaks the other language | The default: the caller has to ask. If the user wants it to switch more readily, say so in the instructions |
| English fillers or phrasing in another language | The instructions' language section |
| Sounds accented in a language | Whether the voice's `accents` include that locale, or a preset `voice_id` for it |
| Numbers or dates read the wrong way | The language's conventions, or a `normalization` preset |
| A preset seems to have disappeared | An update sent `presets` without it |

## Docs

- [Language configuration](https://docs.cartesia.ai/agents/configuration.md#language)
- [Multilingual voices](https://docs.cartesia.ai/build-with-cartesia/capability-guides/multilingual-voices.md)
