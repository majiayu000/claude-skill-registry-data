---
name: kb-java-deser
description: "Java deserialization: Log4Shell, Spring4Shell, WebLogic T3, Fastjson, Shiro"
metadata:
  tags: "log4shell, spring4shell, weblogic, t3, fastjson, shiro, struts2, ognl, ssti, jndi"
  category: "exploit"
---

# Java Deserialization / Expression Injection (9 entries)
> Entries are compiled from public sources (see "References" at the end); `Exploitation steps` are unverified hypotheses. Before writing a report, verify against the target version yourself and set `verified` to true.

Detection fingerprints: Java stack traces in response headers or error messages (Tomcat/Jetty/WebLogic/Resin), parameters being logged, JSON request bodies, `Set-Cookie: rememberMe=deleteMe`, `Content-Type` parsed by the server.

## Entries

| File | Vulnerability | Severity | Entry point |
|---|---|---|---|
| [cve-2015-4852-weblogic-t3.md](references/cve-2015-4852-weblogic-t3.md) | WebLogic T3 deserialization (CommonsCollections) | critical | T3 handshake + ysoserial serialized object |
| [cve-2016-4437-shiro-rememberme.md](references/cve-2016-4437-shiro-rememberme.md) | Shiro rememberMe default key deserialization RCE (CVE-2016-4437) | critical | Cookie: rememberMe=<AES-encrypted gadget chain> |
| [cve-2017-10271-weblogic-wls-wsat.md](references/cve-2017-10271-weblogic-wls-wsat.md) | WebLogic wls-wsat XMLDecoder deserialization RCE | critical | - |
| [cve-2017-5638-struts2-s2-045.md](references/cve-2017-5638-struts2-s2-045.md) | Struts2 S2-045 Content-Type OGNL injection | critical | - |
| [cve-2021-44228-log4shell.md](references/cve-2021-44228-log4shell.md) | Apache Log4j2 JNDI injection (Log4Shell) | critical | - |
| [cve-2022-1471-snakeyaml.md](references/cve-2022-1471-snakeyaml.md) | SnakeYAML deserialization RCE (CVE-2022-1471) | critical | Arbitrary YAML input (upload/config/API) |
| [cve-2022-21449-psychic-signatures.md](references/cve-2022-21449-psychic-signatures.md) | Java ECDSA empty signature bypass (Psychic Signatures) | high | Empty signature with r=0,s=0 accepted |
| [cve-2022-22965-spring4shell.md](references/cve-2022-22965-spring4shell.md) | Spring Framework data binding RCE (Spring4Shell) | critical | - |
| [cve-2022-25845-fastjson-autotype.md](references/cve-2022-25845-fastjson-autotype.md) | Fastjson autoType deserialization RCE | high | - |

## How to use this page

1. First confirm the component and version range via "fingerprints" (if the version is outside the range, don't fire the PoC and treat the result as a conclusion).
2. Each PoC provides two sections: **detection form** and **exploitation form**. Fire the detection first, confirm the hit via dnslog / response headers / observable effects, then fire the exploitation.
3. For exploits requiring outbound connections (JNDI, deserialization callbacks), first confirm the target has outbound network access; for targets without egress, switch to local gadgets + echo response, or simply submit "exploitability evidence" only.
4. Apply the one-line remediation in each entry; in the report, clearly state "tested version + hit evidence + recommended version".
