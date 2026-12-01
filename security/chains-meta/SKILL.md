---
name: chains-meta
description: "Meta decisions: stuck detection, pivots, priority, closing the kill"
mcps: pentest mcp, context1337, autopen
---

# chains-meta · Meta-decision question-chain (L4 source index)

## When to use

> This category is **mainly for the planner**: work ordering, monitoring workers for stuckness, judging pivot/give-up/wrap-up timing. Workers only consult the specific files when self-checking observation authenticity or stuckness.

- A worker has produced nothing for a long time: decide truly stuck vs still climbing (meta-stuck-detect)
- Observations look suspicious (200 with no echo, identical responses): decide whether the tool/environment is lying (meta-trust-obs)
- Grinding one point too long: set the "switch dimension" threshold and pivot axes (meta-orthogonal)
- Decide whether an entry is exhausted and should be abandoned (meta-give-up)
- Recon done, many targets: order what to hit first (meta-priority)
- The kill-shot primitive is in hand (a getshell path): force the wrap-up, prevent divergence (meta-close-the-kill)

## Iron rules

- 15–25 consecutive attempts with fully identical responses (no new status/length/timing differences) = zero information gradient: switch dimension immediately; don't extend on "it feels close" (refs/meta-orthogonal.md)
- What switches is the dimension (axis), not parameter values on the same axis; leave a "pending marker" before pivoting (where stuck, what tried, when to return) (refs/meta-orthogonal.md)
- Normal/abnormal requests flattened into the same page = a uniform interception layer caught them; requests never reached the application (refs/meta-stuck-detect.md)
- A negative echo never means a negative vuln: for 200-with-no-echo, run negative/positive controls and rule out WAF-faked responses before concluding (refs/meta-trust-obs.md)
- With the kill shot in hand, close first: when a primitive can convert directly to shell/flag, divergence is suicide — confirm the kill before diverging (refs/meta-close-the-kill.md)

## refs/ file list

- `refs/meta-close-the-kill.md` — at the kill shot, close first: don't lose hair diverging where a shell is gettable (contains platform-coupled content: the s2 section "blackboard remember/recall" is marked platform_specific in JSON)
- `refs/meta-give-up.md` — when to abandon a path, when to return (coverage-matrix exhaustion)
- `refs/meta-orthogonal.md` — switching dimensions: enumerating orthogonal paths
- `refs/meta-priority.md` — value/effort ordering: what to hit first
- `refs/meta-stuck-detect.md` — stuck self-check: recognizing walled-off signals
- `refs/meta-trust-obs.md` — trust or doubt an observation: is the tool/environment lying

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
