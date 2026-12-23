---
name: kit-config
description: Use when changing application config validation, precedence or secret handling.
license: MIT
---

# Treat configuration as untrusted boundary input

## Procedure

1. Find the authoritative settings model, its environment mapping, and the
   documented precedence. Native Django uses the existing environment/settings
   boundary described by the companion skill kit-django-service, reference
   `references/settings-and-security.md`;
   do not replace it with an injected settings architecture. For composed
   experiments or bounded sweeps, use the
   optional [reproducible experiments
   branch](references/reproducible-experiments.md); otherwise, for a non-Django
   service with no settings model, start from the [settings
   template](assets/settings.py.template).
2. Classify each value: deploy-specific configuration, secret, or code constant.
   Only the first two belong in settings; see [twelve-factor
   configuration](references/twelve-factor.md).
3. Declare every field with a precise type, bounds, and a unit in its name.
   Required values have no default; safe defaults are allowed only for
   non-secret values.
4. For explicitly wired services, group related fields into frozen nested
   facets (database, outbound client, TLS) so collaborators receive only what
   they need. Preserve Django's native settings mapping.
5. Encode the precedence order once in the settings class and test it; see [settings layering](references/settings-layering.md).
6. Type secrets as `SecretStr`, give them no defaults, and choose a delivery channel or provider; see [secrets and providers](references/secrets-providers.md).
7. Parse once at startup before building any adapter. Report every
   invalid field by variable name without its value; see [startup
   validation](references/startup-validation.md).
8. Pass facets explicitly from the composition root in explicitly wired
   services. Native Django code may use `django.conf.settings`; genuinely
   framework-independent policy still receives plain values or ports and
   never imports Django settings. Neither reads the environment directly.
9. For native Django, run `assets/check_django_settings.py` from the companion
   skill kit-django-service:
   it allows the environment/settings boundary and distinguishes environment
   writes from reads. For other services, run
   [check_from_config_pattern.py](assets/check_from_config_pattern.py) on source
   directories; mark reviewed exceptions with `# config: env-access-reviewed`.
   Neither checker proves runtime settings.
10. Update the committed [.env example](assets/env.example.template) and the
    operator documentation for every added, renamed, or removed variable.
    Placeholders must be obviously fake.
11. Copy and adapt the [settings tests](assets/test_settings.py.template):
    missing, malformed, boundary, precedence, cross-field, immutability, and
    secret masking.
12. For renamed variables, accept both names with `AliasChoices` for one
    release, log nothing about the value, then remove the old name.
13. Keep the [required keys list](assets/required_keys.json.template) in sync
    when deployment tooling checks manifests against it.
14. Read the [configuration guide](references/guide.md) for failure modes and recovery.

## Acceptance gates

- Only the documented validation and framework-mapping boundary reads the
  process environment; the matching checker reports no unreviewed findings.
- Every required value fails startup when absent or malformed, with the variable name in the message.
- No secret has a default, appears in an example with a realistic value, or is printed by `repr`, logs, or error output.
- Precedence between arguments, environment, dotenv, and secret files is documented and covered by a test.
- Explicitly wired services pass plain values or facets to domain and
  application code rather than importing settings singletons. Native Django
  code uses `django.conf.settings`; framework-independent policy remains
  independent of Django and settings imports.
- For experiments, validate public provenance and sweep budgets before launch,
  isolate job outputs, and keep secrets and unchecked executable config out of
  artifacts. Verify native Hydra behavior in the consumer; the stdlib template
  is not runtime certification.

## Commands

For explicitly wired services, from the installed kit-config skill directory,
substitute the consumer's source path:

```text
python assets/check_from_config_pattern.py path/to/consumer/src --allow "*settings.py" --exclude "*/tests/*"
python assets/check_from_config_pattern.py --self-test
```

From the consumer project root, run its adapted settings tests:

```text
pytest tests/unit/test_settings.py -q
```

For native Django, use the existing framework checker from the installed
kit-django-service skill directory, substituting the consumer's source path,
and run the consumer's settings tests; do not waive normal Django initialization
writes merely to fit the generic checker:

```text
python assets/check_django_settings.py path/to/consumer/src
python assets/check_django_settings.py --self-test
```

## Failure modes to test

- Missing required variable, misspelled prefix, or wrong nested delimiter.
- Conflicting values in environment and dotenv with an unexpected winner.
- Malformed typed values: non-integer counts, invalid URLs, unknown modes.
- Secret exposure in logs, exception text, or serialized settings.
- Provider timeouts or permission errors at startup.
