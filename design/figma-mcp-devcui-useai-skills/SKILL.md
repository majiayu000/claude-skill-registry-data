---
name: figma-mcp
description: "Use when a task needs the official Figma MCP server to inspect designs, extract design context and tokens, connect components to code, produce or edit Figma content, or verify visual results; covers remote and desktop connections, seat and client limits, writes, credits, and recovery."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Figma MCP

## Scope

Use this skill for authorized work through Figma's official MCP server: reading design context, inspecting libraries and Code Connect mappings, producing or changing Figma content, and checking the result. It is original usage guidance, not an installer, a credential service, or a copy of Figma's own skills. Only tools exposed by the connected MCP client exist in the current session; the documented names below are not proof that a particular account or server version exposes them.

Do not install, enable, reconfigure, or authenticate a server on the user's behalf unless the user explicitly asks. Read-only investigation is the default. Every canvas edit, credit-consuming generation, sent feedback report, and publication-like action needs a user request that covers that effect.

## Choose the connection

| Surface | What it is and what it permits |
| --- | --- |
| Remote server (Figma's recommendation) | Hosted at `https://mcp.figma.com/mcp` and reached with HTTP/Streamable HTTP. It needs no desktop app, but only clients listed in Figma's MCP catalog may connect. The first connection uses Figma sign-in and browser consent; do not ask for a password, personal access token, or API key. Figma documents enterprise-managed Okta Cross App Access for Claude. This surface has the broadest feature set, including remote-only tools. |
| Desktop server | An HTTP endpoint at `http://127.0.0.1:3845/mcp`, enabled inside the Figma desktop app in Dev Mode. It requires an up-to-date app and a Dev or Full seat on Professional, Education, Organization, Government, or Enterprise. Keep the app and server enabled while working. There is no separately documented command-line server or npm package. It does not write to the canvas or capture live UI into Figma. |

Figma for Government supports only the desktop server. Its allowlist and omitted features are narrower than the standard desktop offering: no remote server, canvas writing, live UI capture, standard Code Connect UI, or agent skills. Figma says these MCP services are outside its current FedRAMP audit scope. Do not promise remote-only capabilities there.

If both servers are configured, a client can silently choose the desktop one and hide remote-only tools. Ask the user to remove the unintended entry and restart the client, and name the intended connection when both are deliberate. Edit MCP client configuration only when the user explicitly asks.

## Establish authority and limits

1. Read the tool names, descriptions, and input schemas actually exposed in this session. Availability varies with deployment, client support, plan, seat, feature flags, and server version. If a capability is absent, report which one and let the user choose a supported connection or plan.
2. Use `whoami` when available and account context matters. It returns the signed-in email, plans, and seats; share only what the task needs. Ask the user to resolve account or seat gaps. Do not switch accounts or broaden access yourself.
3. Resolve the exact file or selection first. A link carries the file key and node identity; a browser URL alone is not proof that the linked node is the intended scope. Remote prompts need a link to the target, while the desktop server can use the current app selection. The server can act only on files the signed-in account can already access.
4. Treat quota information as unstable. The current developer rate-limit page and the repository README give conflicting figures; this skill therefore gives no numeric allowance. Consult the live official table and any returned reset guidance instead of hardcoding a quota. Plan/seat and client requirements can still be enforced from documentation; do not mistake a pricing rule for a guaranteed fixed quota.

Canvas writing requires the remote server, a supported client, edit access, and a Professional, Education, Organization, or Enterprise plan. A Full seat is required to write outside personal drafts. Live-UI capture is documented from Starter through Enterprise, but only for selected clients and with edit access for an existing destination. Preview features and entitlements can change.

## Tools documented as reads

These names and the read/write grouping come from Figma's tools index checked on 2026-12-19. Follow the live schema and description over this snapshot.

- Core reads: `get_code_connect_map`, `get_code_connect_suggestions`, `get_design_context`, `get_figjam`, `get_metadata`, `get_motion_context`, `get_screenshot`, `get_shader`, `get_variable_defs`, `list_shaders`.
- Remote-only reads: `download_assets`, `export_video`, `get_comments`, `get_context_for_code_connect`, `get_generative_plugin`, `get_libraries`, `list_file_shaders`, `list_generative_plugins`, `search_design_system`, `whoami`.

Separate Figma Weave tools are outside the read/write classification above. Documented examples include `weave_list_tools`, `weave_get_tool_inputs`, `weave_upload_asset`, and `weave_run_tool`. They require a paid standalone Weave account and Weave credits. Asset upload sends content out, and a Weave run can change external state or consume credits; inspect each exposed tool's schema and gate it as a write or spending action rather than treating it as a read.

Start with the narrowest useful node. `get_design_context` supplies structured design/code context, usually React and Tailwind unless a framework is requested. Use `get_metadata` for a lightweight outline of a large area, then fetch only the needed descendants. Pair `get_screenshot` with code context before claiming visual understanding. Use `get_variable_defs`, `get_libraries`, and `search_design_system` to discover tokens and reusable assets; use `get_motion_context` for animation data; use `get_figjam` for board structure. `get_comments` reads feedback without marking it read. For Code Connect, use the mapping reads or the tasks that Figma itself prompts; the three prompted helpers are not general-purpose shortcuts.

Large selections can be slow, truncated, or incomplete. Reduce the node scope or split it into components and say what remains unseen. Treat downloaded URLs as temporary and fetch assets only as needed. Never repeat an email or sensitive file content merely because a read returned it.

## Tools documented as writes

All write-classified tools except `add_code_connect_map` and the Figma-prompted `send_code_connect_mappings` are marked remote-only:

`add_code_connect_map`, `create_branch`, `create_generative_plugin`, `create_new_file`, `create_shader`, `generate_diagram`, `generate_figma_design`, `generate_image`, `generate_vector_illustration`, `html_to_figma`, `save_file_version`, `send_code_to_figma`, `send_code_connect_mappings`, `send_feedback`, `set_comment_resolved_state`, `update_generative_plugin`, `update_shader`, `upload_assets`, `use_figma`.

`use_figma` is a general remote write tool that can create, edit, delete, or inspect native content including pages, components, variables, styles, slides, and Specs. `generate_figma_design` captures running web UI; `html_to_figma` converts supplied self-contained HTML; `create_branch` is restricted to Organization and Enterprise files; `generate_image` and `generate_vector_illustration` generate assets that consume Figma AI credits. Plugin and shader creation begins with a starter that normally requires a follow-up update. Figma requires the `figma-generative-plugins` skill before plugin writes and `figma-shaders` before shader writes. Follow the skill and current schema when exposed; otherwise report that the required authoring workflow is unavailable rather than improvising a substitute.

Writing to the canvas is beta, is free during the documented beta period, and may become usage-based later. Figma Specs is in open beta and depends on plan feature availability. Do not present beta behavior, free access, or feature availability as permanent. Some remote clients, including Xcode 27 beta, are preview-dependent.

## Protect the workspace and verify

- Before a write, restate the exact file/node, action, and externally visible effect. Work in a duplicate or draft for risky or bulk changes and establish a version or backup the user can restore. Figma explicitly recommends testing against a duplicate first. A successful tool response only reports that call; inspect the resulting nodes and, for visual work, a fresh screenshot. Generated code is a starting point, not evidence of pixel parity. Compare the rendered implementation with the Figma reference and report differences, truncated outputs, and manual cleanup still needed.
- Treat paid-resource actions as spending decisions. Image, vector, and Make generation can consume Figma AI credits from the applicable plan; a first code import can be free while later prompting or changes consume credits. Weave runs use separate credits and may require explicit cost acknowledgment. Check cost, destination plan, and limits before generating, and never dismiss a confirmation on the user's behalf without explicit approval.
- Live-UI capture can start a local server, add a capture script to a running app, and open browser pages. Restrict it to applications and environments the user authorized. Captured authenticated, staging, or customer data becomes design content; avoid sensitive screens unless the user intends that transfer. Uploading projects or assets likewise sends local content to Figma. Do not upload secrets or unrelated files.
- `set_comment_resolved_state` changes shared feedback, and `send_feedback` sends diagnostic text and the working file identity to Figma. Keep reports minimal and omit source code, file contents, credentials, secrets, and personal information. Remote operation exposes relevant file content and account context to Figma and the MCP client's model; local desktop use is not a guarantee that returned data avoids the model.
- If a write times out or returns an ambiguous result, do not replay it. Read the file, version history, nodes, or generated-resource list to establish what changed, then apply `async-state-and-retries`. For authentication errors, let the user complete sign-in or repair the connection. For access or missing-tool errors, check the connection, account, plan, seat, and file ownership without bypassing them. On throttling, narrow the work and respect reset guidance rather than repeating calls.

## Official vendor skills

Figma publishes its own skills in [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide). Documented names include `figma-use`, `figma-use-figjam`, `figma-use-slides`, `figma-swiftui`, `figma-code-connect`, `figma-create-new-file`, `figma-generate-diagram`, `figma-code-workflows`, `figma-spec`, `figma-generate-library`, `figma-generate-design`, `figma-shaders`, and `figma-generative-plugins`. The repository also has standalone workflow skills and points to curated community resources. These are upstream instructions, not tools with extra permissions; availability depends on the client and installation, and they are not bundled here. Use them when the user's client exposes them, but keep this skill's authorization, cost, privacy, and verification checks in force.

## Related skills

- `error-handling-and-diagnostics` for safe failure messages, useful diagnostics, and redaction.
- `evidence-and-troubleshooting` for checking authoritative sources and diagnosing failing tools or resources.
- `async-state-and-retries` for unknown write outcomes, retry boundaries, and pending interactive work.
