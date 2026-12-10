---
name: security-review
description: "Review a requested application security boundary using concrete attacker paths, authorization, data flow and reproducible findings; distinguish application audits from skill inspection."
license: MIT
---

# Evidence-based security review

Establish the requested surface, trusted identities, assets and attacker-controlled inputs. Trace entry point, validation, authorization, state changes and output. A naming pattern or scanner alert is a lead; a finding needs a reachable path, affected contract and demonstrated impact or a clearly bounded uncertainty.

For asynchronous work, recheck the authority and object version at the actual commit boundary when intervening changes can revoke access. Verify tenant scope at the owning API or data boundary, not only a hidden UI control. Include negative cases using another tenant or revoked identity without accessing live private data.

Inspect serialization, injection sinks, secrets, external transmission, dependency trust and lifecycle behavior only where relevant to the surface. Keep proof-of-concept inputs isolated and nondestructive. Do not run an active external assessment or change account policy without authorization for that action.

Report concrete location, trigger, impact, severity rationale and a narrow repair. Separate confirmed findings from untested hypotheses. Re-run the original path and legitimate counterpart after repair. A successful scanner or a clean checklist is not proof that the whole application is secure.
