---
name: kb-java-web
description: "Java web/CI: Confluence, Jenkins, TeamCity, Solr, Tomcat AJP, ActiveMQ"
metadata:
  tags: "confluence, jenkins, teamcity, solr, tomcat, ajp, activemq, weblogic, struts2"
  category: "exploit"
---

# Java Web / CMS / CI (22 entries)
> Entries are compiled from public sources (see "References" at the end); `exploitation steps` are unverified hypotheses. Verify against the target version before reporting and set `verified` to true.

RuoYi secondary-development / Spring Boot deployment leftovers (default credentials, Druid, Actuator) together with business logic surface are in `kb-gray-market`; this section covers **Java Web / CI components with CVEs**.

## Entries

| File | Vulnerability | Severity | Entry point |
|---|---|---|---|
| [cve-2017-12615-tomcat-put.md](references/cve-2017-12615-tomcat-put.md) | Tomcat PUT arbitrary file write (JSP drop) | critical | PUT /x.jsp/ to write a webshell |
| [cve-2019-17558-solr-velocity.md](references/cve-2019-17558-solr-velocity.md) | Apache Solr Velocity template injection RCE | high | - |
| [cve-2019-2725-weblogic-async.md](references/cve-2019-2725-weblogic-async.md) | WebLogic wls9_async_response unauthenticated RCE (in the wild in 2019) | critical | /wls9_async_response/on/asyncResponseService |
| [cve-2020-14882-weblogic-console.md](references/cve-2020-14882-weblogic-console.md) | WebLogic console unauthenticated RCE (console.portal path traversal) | critical | /console/css/%252e%252e%252fconsole.portal |
| [cve-2020-1938-tomcat-ajp-ghostcat.md](references/cve-2020-1938-tomcat-ajp-ghostcat.md) | Tomcat AJP file read / include (Ghostcat) | critical | AJP 8009 reads WEB-INF/web.xml |
| [cve-2021-25646-druid-rce.md](references/cve-2021-25646-druid-rce.md) | Apache Druid unauthenticated RCE (CVE-2021-25646) | critical | Inject JS into the filter of POST /druid/indexer/v1/sampler |
| [cve-2021-26084-confluence-ognl-preauth.md](references/cve-2021-26084-confluence-ognl-preauth.md) | Confluence unauthenticated OGNL injection (pre-auth, ENCODED_TOKEN) | critical | queryString of /pages/doenterpagevariables.action |
| [cve-2022-22947-gateway-spel.md](references/cve-2022-22947-gateway-spel.md) | Spring Cloud Gateway Actuator SpEL injection RCE (CVE-2022-22947) | critical | Add a SpEL filter via /actuator/gateway/routes then refresh |
| [cve-2022-22963-spring-cloud-function.md](references/cve-2022-22963-spring-cloud-function.md) | Spring Cloud Function SpEL injection RCE (CVE-2022-22963) | critical | Request header spring.cloud.function.routing-expression |
| [cve-2022-26134-confluence-ognl.md](references/cve-2022-26134-confluence-ognl.md) | Confluence unauthenticated OGNL injection (Confluence OGNL RCE) | critical | - |
| [cve-2023-22515-confluence-admin.md](references/cve-2023-22515-confluence-admin.md) | Confluence unauthenticated admin takeover (setup flow left open) | critical | Reopen the setup flow to rebuild the admin |
| [cve-2023-22518-confluence-setup-restore.md](references/cve-2023-22518-confluence-setup-restore.md) | Confluence unauthenticated restore leading to admin takeover | critical | Upload your own export via /json/setup-restore.action |
| [cve-2023-22527-confluence-ssti.md](references/cve-2023-22527-confluence-ssti.md) | Confluence template injection RCE (text-inline.vm) | critical | - |
| [cve-2023-27350-papercut-setup-bypass.md](references/cve-2023-27350-papercut-setup-bypass.md) | PaperCut NG/MF authentication bypass → RCE (CVE-2023-27350) | critical | /app?service=page/SetupCompleted unauthenticated → print script execution |
| [cve-2023-42793-teamcity-auth-bypass.md](references/cve-2023-42793-teamcity-auth-bypass.md) | TeamCity authentication bypass → admin token → RCE | critical | - |
| [cve-2023-46604-activemq-openwire.md](references/cve-2023-46604-activemq-openwire.md) | Apache ActiveMQ OpenWire deserialization RCE | critical | Send ClassInfo over OpenWire to load a remote XML |
| [cve-2023-50164-struts2-s2-066.md](references/cve-2023-50164-struts2-s2-066.md) | Struts2 file upload path traversal (S2-066) | critical | Directory traversal via tampered upload filename |
| [cve-2023-7028-gitlab-takeover.md](references/cve-2023-7028-gitlab-takeover.md) | GitLab arbitrary account takeover (CVE-2023-7028) | critical | Pass two addresses in user[email][] of POST /users/password |
| [cve-2024-23897-jenkins-file-read.md](references/cve-2024-23897-jenkins-file-read.md) | Jenkins CLI arbitrary file read | high | - |
| [cve-2024-27198-teamcity-bypass.md](references/cve-2024-27198-teamcity-bypass.md) | TeamCity auth bypass (;.jsp path parameter) | critical | /app/rest/server;.jsp privilege escalation then create admin |
| [cve-2024-38856-ofbiz-unauth-rce.md](references/cve-2024-38856-ofbiz-unauth-rce.md) | Apache OFBiz unauthenticated RCE (CVE-2024-38856) | critical | Unauthenticated Groovy execution via /webtools/control/ProgramExport |
| [cve-2024-53677-struts2-s2-067.md](references/cve-2024-53677-struts2-s2-067.md) | Struts2 file upload path traversal → RCE (S2-067, CVE-2024-53677) | critical | Use ../ in UploadFileName within multipart to traverse to the web root |

## How to use this page

- Check the four "development leftovers" first — `/prod-api/`, `/druid/`, `/actuator`, `/swagger-ui.html` — much faster than hunting CVEs.
- Actuator/heapdump directly yields DB/Redis credentials and JWT secrets — once obtained, fall back to the asset tiering in `kb-triage`.
- The "scheduled tasks" and "code generator" in RuoYi-family backends are ready-made RCE entry points, more reliable than chained deserialization.
