---
name: hunt-hunt-rce
description: Hunting skill for remote code execution. Built from 1,218 public RCE bug bounty reports across HackerOne, Project Zero, Intigriti,
sources: hackerone_public, github_advisories, github_deep, project_zero, intigriti, devcore_blog, watchtowr, orca_security, microsoft_msrc, securitylab_github, nvd_verified
report_count: 1218
generated_at: 2026-05-04
---


# hunt-hunt-rce (Index)

The full playbook (105,345 bytes) is stored in `reference.md` in this skill directory to avoid blowing subagent context windows.
Read only the relevant line range from `reference.md` (or grep it for your target class/sink) instead of loading the entire file.

## Sections in `reference.md`

- L1: Crown Jewel Targets
- L27: Attack Surface Signals
- L32: Java deserialization sinks
- L36: Python pickle / yaml.load sinks
- L39: PHP unserialize / phar
- L42: .NET deserialization
- L46: Ruby YAML.load / Marshal.load (not safe_load)
- L49: Node.js prototype pollution sinks (gadget reachability)
- L52: Template injection sinks (SSTI)
- L56: Shell execution from user input
- L60: Argument injection — flags reaching CLIs
- L64: React Server Components / Next.js Flight (CVE-2025-55182 candidates)
- L67: Pickle accepting Content-Type (BentoML / ML serving family)
- L70: Agentic LLM exec sinks (CVE-2025-68613 family)
- L96: Insertion Point Taxonomy
- L114: Step-by-Step Hunting Methodology
- L144: Payload & Detection Patterns
- L149: fingerprint
- L153: bypass set (case mangling, nested ${::-X})
- L159: RCE delivery (LDAP server returns Exploit class)
- L167: Fingerprint
- L177: Jinja2 RCE — primary (works when `request` is in scope)
- L181: Jinja2 sandbox-escape alternates — when `request` / `config` are filtered
- L182: Use `lipsum` (Werkzeug helper) to reach __globals__:
- L184: Use `cycler` (Jinja2 builtin):
- L186: Use `get_flashed_messages` (Flask helper exposed to templates):
- L188: Use `namespace` (Jinja2 builtin) to reach __init__:
- L190: Use `joiner` (Jinja2 builtin):
- L192: Class-traversal fallback when *all* helpers filtered (works in pure Jinja2 sandbox):
- L195: Twig RCE — Twig 2.x sandbox bypass (works when strict_callables not set)
- L199: Twig 3.x — strict_callables denies the filter() trick. Alternates:
- L200: - `_self` is no longer the Environment in Twig 3; it's the Template
- L201: - Pivot to `getName()` / `getTemplateName()` for read-only
- L202: - For RCE in Twig 3, you typically need a chain through a registered
- L203: user function or the `dump` extension; if neither, SSTI is read-only
- L204: - For Twig 2 vs 3 confirmation: {{_self.env}} prints in 2, errors in 3
- L207: Freemarker RCE — primary
- L210: Freemarker sandbox-escape alternates — when `?new()` or new_builtin_class_resolver blocks
- L211: Use `?api` (FreeMarker 2.3.22+) to reach BeansWrapper:
- L213: Use `?eval` for expression evaluation:
- L215: Use object_wrapper bypass via `assign`:
- L217: When new_builtin_class_resolver locks ?new(), pivot through .data_model
- L218: or any pre-instantiated object exposed to the template (request, response).
- L220: Velocity RCE — primary
- L223: Velocity sandbox-escape alternates — when SecureUberspector is configured
- L224: SecureUberspector blocks reflection; pivot through any object already in context:
- L226: Or chain via context-exposed CommandTool / RuntimeTool helpers if VelocityTools loaded.
- L228: SpEL (Spring) RCE
- L231: OGNL (Confluence CVE-2023-22527, paste verbatim into POST /template/aui/text-inline.vm body)
- L238: DNS confirmation only (no RCE; safe)
- L241: Java gadget chains — pick based on detected dependencies (trigger conditions matter)
- L242: Each chain requires SPECIFIC libraries on classpath; the wrong gadget gives
- L243: ClassNotFoundException for the trigger class, not RCE.
- L245: CommonsCollections1-4   Apache Commons Collections 3.1-3.2.1 (CC1, CC3, CC5, CC6)
- L246: InvokerTransformer.transform must be present
- L247: CommonsCollections5-7   Commons Collections 4.0+ (CC2, CC4, CC7)
- L248: Different chain through TiedMapEntry
- L249: Spring1                 spring-core 4.x present, no extra deps
- L250: Spring2                 spring-aop with javax.inject.Provider on classpath
- L251: Groovy1                 groovy-2.x on classpath, ConvertedClosure trigger
- ... (153 more headings in reference.md)
