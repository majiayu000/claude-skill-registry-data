---
name: hunt-hunt-info-disclosure
description: Hunting skill for Information Disclosure / Sensitive Data Exposure (CWE-200 / CWE-209 / CWE-215 / CWE-538 / CWE-668 / CWE-798).
sources: hackerone_public, github_advisories, github_deep, intigriti, huntr, bugcrowd, project_zero, microsoft_msrc, securitylab_github, nvd_verified, sysdig_threat_research, wiz_threat_research, gitguardian_research, trufflesecurity_research, palo_alto_unit42
report_count: 8298
generated_at: 2026-05-04
---


# hunt-hunt-info-disclosure (Index)

The full playbook (91,211 bytes) is stored in `reference.md` in this skill directory to avoid blowing subagent context windows.
Read only the relevant line range from `reference.md` (or grep it for your target class/sink) instead of loading the entire file.

## Sections in `reference.md`

- L1: Crown Jewel Targets
- L60: Attack Surface Signals
- L65: Spring Boot Actuator endpoints (CVE-2025-41243 family + Volkswagen pattern)
- L70: Spring actuator endpoints exposed in code
- L73: Hardcoded secrets / credentials in source
- L83: Database connection strings
- L89: .env file references in code (suggest .env exists in deploy)
- L93: Debug / pprof endpoints in Go code
- L96: Verbose error / debug mode in framework configs
- L101: Stack-trace exposure in error handlers (Express/Flask)
- L125: Insertion Point Taxonomy
- L154: Step-by-Step Hunting Methodology
- L182: Payload & Detection Patterns
- L187: Direct .env probe
- L191: Common variants — try each
- L198: Laravel-specific (Unit42 Aug 2024 attack pattern)
- L201: Symfony / NextJS variants
- L205: WordPress wp-config (H1 2026 reports 3328408, 3252302)
- L214: Detect exposed .git
- L219: Recover full repo using git-dumper
- L223: Inspect for secrets in commit history
- L231: TruffleHog pass for systematic secret extraction (live verification)
- L234: Reference: https://sysdig.com/blog/emeraldwhale (Sysdig Threat Research Oct 2024)
- L235: 15K cloud creds stolen from 67K URLs via this exact pattern
- L241: Detect actuator presence
- L244: Response with "_links" object → actuator exposed
- L246: CRITICAL endpoints — heap dump (Volkswagen pattern)
- L252: Or load in Eclipse Memory Analyzer (MAT) for proper analysis
- L254: HIGH endpoints
- L262: CVE-2025-41243 Spring Cloud Gateway property modification (CVSS 10.0)
- L263: Trigger condition: management.endpoints.web.exposure.include=gateway
- L265: If 200 with route list — vulnerable
- L266: Exploit: POST a new route with SpEL that reads/modifies env properties
- L273: CVE-2025-41253 Spring Cloud Gateway info disclosure (CVSS 7.5)
- L274: SpEL injection via actuator endpoint
- L275: (Verbatim payload restricted in vendor advisory; see https://spring.io/security/cve-2025-41253)
- L277: CVE-2025-22235 Spring Boot EndpointRequest.to wrong matcher (CVSS 7.3)
- L278: Probe /null/** path when actuator endpoints disabled but EndpointRequest.to() used
- L281: Reference: https://www.syscrest.com/2025/02/securing-spring-boot-actuator/ (Volkswagen analysis)
- L282: Reference: https://www.cyberkendra.com/2024/12/vulnerability-in-spring-boot-actuator.html (Wiz Dec 2024)
- L288: AWS S3 — check public listing
- L291: XML response with <ListBucketResult> → public listing enabled
- L293: Get specific file (when listing disabled but read enabled)
- L296: Discovery via subdomain enumeration (ESHYFT-class, Mar 2025)
- L297: For each subdomain, try as bucket name
- L305: Google Cloud Storage
- L309: Azure Blob
- L312: AWSBucketDump for systematic enum
- L320: Scan a GitHub org for verified secrets
- L323: Scan single repo with full git history
- L326: Scan a local clone (faster)
- L330: Scan S3 bucket contents
- L333: Scan Docker image
- L336: Common manual regex patterns (what TruffleHog detects with API verification)
- L337: AWS access key
- L339: AWS secret (40 chars b64-ish)
- L341: Google API key
- L343: Slack token
- L345: Stripe live key
- L347: GitHub Personal Access Token
- ... (86 more headings in reference.md)
