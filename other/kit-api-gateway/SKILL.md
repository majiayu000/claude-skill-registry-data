---
name: kit-api-gateway
description: Use when designing API gateways or API management policies, products and versions.
license: MIT
---

# Put an API behind a governed gateway

A gateway owns consumers, keys, plans, quotas, coarse token checks, and
policy-as-code in front of services. It does not replace the edge
(`kit-edge-networking`), the service's own authentication and authorization
(`kit-auth`, `kit-fastapi-service`), the HTTP contract (`kit-api-contracts`),
or a model gateway (`kit-llm-gateway`). Azure API Management is the gateway
for services on Azure Container Apps or App Service.

## Procedure

1. Decide whether a gateway is needed and which one, with the
   [decision guide](references/decision-guide.md): name the consumers and the
   needs it serves, fill the edge/gateway/service responsibility table, and
   choose Azure API Management (tier from the current feature matrix, incl.
   v2 and the self-hosted gateway), what sits in front of it (Front Door or
   Application Gateway with WAF). Container Apps ingress alone suffices only
   without consumer plans. Record the verification date.
2. Model the objects with [API Management concepts](references/apim-concepts.md):
   one instance per environment, one version set per API family, one API per
   version imported from the contract owner's OpenAPI document, products as
   plans, Key Vault-backed named values for secrets, and backend entities with
   circuit breakers.
   Keep the OpenAPI contract as the single source and generate gateway
   configuration from it.
3. Lay out the repository per [APIOps](references/apiops.md) and adapt the
   templates rather than writing from memory:
   [main.bicep](assets/bicep/main.bicep.template),
   [apim.bicep](assets/bicep/apim.bicep.template),
   [api.bicep](assets/bicep/api.bicep.template), and
   [parameters](assets/bicep/main.bicepparam.template), or for Terraform
   [apim.tf](assets/terraform/apim.tf.template).
4. Write policies per [policies](references/policies.md), starting from the
   [global](assets/policies/global.xml.template),
   [API](assets/policies/api.xml.template), and
   [model API](assets/policies/ai-api.xml.template) templates:
   - `<base />` in every section below global scope;
   - explicit CORS origins;
   - `validate-jwt` (or `validate-azure-ad-token`) with issuer, audience, and
     required scopes;
   - `rate-limit-by-key` and `quota-by-key` keyed on the consumer, not on a
     proxy address;
   - contract validation in `detect` first, then `prevent`;
   - `set-backend-service` to a backend with a circuit breaker and managed
     identity toward the service;
   - one global `on-error` handler that renders `application/problem+json`
     with a correlation ID.
5. Keep every secret in Key Vault-backed named values; no literal keys,
   tokens, or passwords in XML, parameter files, or pipeline variables.
6. Gate policies with [check_apim_policy.py](assets/check_apim_policy.py):

   ```text
   python check_apim_policy.py --require-auth --require-quota apim/policies
   python check_apim_policy.py --self-test
   ```

   It prints `path:line: [rule] message`, exits 0 when clean, 1 with findings,
   and 2 for unreadable or malformed XML. It parses only local, trusted files
   with the stdlib expat parser and rejects any `DOCTYPE`. Name fragments that
   carry limits or authentication with `--limit-fragment` and
   `--auth-fragment`; skip a rule only with `--disable RULE` and a written
   reason.
7. Gate the contract: compare the candidate OpenAPI description with the
   released one using the breaking-change tool from `kit-api-contracts`; a
   breaking change ships as a new version with a published deprecation date.
8. Secure and operate per [security and operations](references/security-and-operations.md):
   service-side token validation stays on (defense in depth), backends accept
   only gateway traffic, the WAF sits at the edge, the gateway is locked to the
   edge, telemetry uses managed identity with sampling and no bodies, and
   SLOs, alerts, scale units, disaster recovery, and cost are written down.
9. Deliver with the [APIOps workflow](assets/github/apiops.yml.template):
   pull request gates without credentials, what-if per environment with a
   read-only identity, approved deployment of the same commit from dev to
   prod through OIDC, and a smoke test that an anonymous call is rejected.
   Replace every `PIN_FULL_COMMIT_SHA` before use.
10. Record evidence in the [gateway review worksheet](assets/gateway-review.md.template)
    and hand deployment to the pipeline; never change shared environments
    in the portal.

## Acceptance gates

- A written decision names the consumers, the responsibility split per
  concern, the chosen product and tier, and the verification date.
- Every API is imported from the contract owner's OpenAPI document; the
  breaking-change gate passes or the change is a new version.
- `check_apim_policy.py --require-auth` (plus `--require-quota` for
  external products) reports no findings, or each disabled rule has a reason.
- Every section below global scope has `<base />`; CORS lists explicit
  origins; limits key on consumer identity; errors are problem documents
  without internal detail.
- No secret appears in policy XML, Bicep, parameter files, or pipeline
  variables; Key Vault references are unversioned.
- The service still validates tokens and authorizes objects; backends reject
  traffic that bypasses the gateway.
- Bicep builds, lints, and what-if runs (or Terraform formats, validates, and
  plans) per environment; production deployment needs an approval and runs
  the same commit as dev.
- Logging excludes bodies and credentials; sampling, alerts, SLOs, scale, DR,
  and cost are recorded in the worksheet.

## Resources

| Resource | Use |
| --- | --- |
| [decision-guide.md](references/decision-guide.md) | Need, responsibility split, product and tier choice |
| [apim-concepts.md](references/apim-concepts.md) | APIs, products, keys, versions, revisions, named values, backends |
| [policies.md](references/policies.md) | Scopes, auth, limits, caching, CORS, validation, AI policies, errors |
| [apiops.md](references/apiops.md) | Repository layout, gates, promotion, drift |
| [security-and-operations.md](references/security-and-operations.md) | Defense in depth, mTLS, network, telemetry, SLOs, scale, DR, cost |
| [apim.tf](assets/terraform/apim.tf.template) | Azure API Management in Terraform `azurerm`: instance, telemetry, named values, policies, orders API |
| [check_apim_policy.py](assets/check_apim_policy.py) | Stdlib policy checker with `--self-test` |

## Out of scope

Kubernetes/AKS, kubectl, Helm, and cluster GitOps are not currently supported;
future support requires a separately reviewed opt-in package.

Static checks and what-if do not prove runtime behavior. Verify token
rejection, limits, CORS preflight, error bodies, and failover against a
non-production instance before rollout. Edge TLS and WAF are
`kit-edge-networking`; delivery strategy is `kit-delivery-pipelines`; workflow
hardening is `kit-ci-review`.
