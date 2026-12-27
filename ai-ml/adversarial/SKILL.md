---
name: adversarial
description: Get an independent review when the user asks for a second opinion, asks what another AI thinks, asks a named model to double-check work or requests an independent reviewer. Skip this skill for a personal review, including “give me your own adversarial reading” and “review it yourself”.
when_to_use: >-
  Use for “ask another AI to challenge this plan” or “have Grok check your answer.”
  Handle “review it yourself” locally. A model named as the author is context only.
compatibility: Requires Node.js 22.12+ and agent-models 0.4.0 (installed or run with npx). The ACP route needs Node.js 22.13+ and npm. A review needs access to another model through the host, a CLI, or a gateway.
---

If you are the delegated reviewer, inspect the material and return your own findings. Stop here.

If the user asks for your own review, answer directly. Start a reviewer only when the user invokes this skill for a review, requests a second opinion, or asks another model to check the work.

Use the user's question and target. Resolve “this” from the current discussion, including a plan, answer, or recently completed task. With no identifiable topic, review staged, unstaged, and relevant untracked changes, then the branch diff from its base if clean. Ask only if the target is still unclear.

If the user gives an exact reviewer ID and route, confirm access on that route and dispatch it. Use the supplied author ID for the tier comparison. Without one, report the tier as unknown unless the user requires a tier match.

Read the handoff first. Pass the original author’s exact model ID to `reviewer --model`, even when the coordinator uses another model. The selected reviewer may match the coordinator. Keep the author, coordinator and reviewer IDs separate. For an unknown author or unclear ID, read [model identity](references/model-identity.md).

Discover before pairing. Read the callable native models and run `agent-models discover` (0.4.0, or `npx --yes agent-models@0.4.0`). Filter candidates by the requested reviewer, account, and budget before pairing. Save each relevant `agent-models discover --route ROUTE` result once and build the inventory from that saved result. Run discovery as a separate command and check its exit status before using the saved catalog. Check the host model options separately. A CLI catalog can omit models that the host offers directly. For a supplied OpenAI client or an eligible gateway, read [gateway discovery and dispatch](references/gateway.md).

For a restricted budget, build a new inventory with only the allowed candidates. When the host can start the allowed models directly, include each as `{"id":"EXACT_ID","route":"native","access":"available"}`. Keep them in one `candidates` array. Preserve each launch `id`, `route` (use `native` for built-in tools), and upstream `model` if supplied. Catalog entries are `listed`. Set `access` to `available` for a callable native model, user-confirmed access, or a successful call on that account. Record entitlement failures as `denied`. Give routes that share an entitlement the same `account` label.

Run `agent-models reviewer --model "$source" --inventory @inventory.json` as a separate command. Check that the output includes the selected ID, route and match before starting the reviewer. Add `--strict` for a required same-tier match. Confirmed access takes priority, then price tier. Keep the returned JSON for the final answer. When `match` is `cross-tier`, save the two price tiers and the access constraint for the final attribution. The order of IDs in the handoff gives no preference. Dispatch the exact `reviewer.id` on `reviewer.route`. Try a listed choice once with the real question. On denial, update access and select again. Remove an unusable transport after its fallback fails. For a null reviewer, report the access or tier constraint. JSON `null` means an unknown source tier. A nonzero exit indicates a command error.

Give the reviewer the user's exact question, the relevant artifact or discussion, and the intended behavior. Keep added context outside the quoted question. Tell it to review the supplied material itself, read-only, without selecting another model or delegating. Ask for the failure case, location and consequence, or an explicit clean result.

For a native route, start a fresh built-in subagent at the selected ID and wait for its reply. For a CLI route, read [ACP dispatch](references/acpx.md). Open the direct CLI reference only if that transport fails. For a gateway use the selected deployment on the original endpoint.

Check the returned model against the selected ID or its mapped upstream model. Treat a reported substitution as a failed route. If the user asks for the reviewer's exact words, return the reply verbatim. Otherwise verify its claims and report confirmed findings and open questions.

**Start the final answer with the reviewer ID, route and tier match**, even if you gave a progress update. Include a short attribution such as “Model X via route Y, cross-tier because only Y has confirmed access.” If the user asks to end with a JSON object, put the attribution before the JSON. Keep a verbatim or JSON-only response exact.
