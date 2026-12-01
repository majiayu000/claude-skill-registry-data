---
name: kb-web-cms
description: "CMS/panels: RuoYi, ThinkPHP, WordPress, Drupal, Actuator, Swagger, Druid"
metadata:
  tags: "ruoyi, thinkphp, wordpress, drupal, actuator, swagger, knife4j, druid, phpmyadmin"
  category: "exploit"
---

# Web / CMS (19 entries)
> Entries are compiled from public sources (see "References" at the end); `Exploitation steps` are unverified hypotheses. Verify against the target version before reporting and set `verified` to true.

This section is all **framework/CMS vulnerabilities with CVE numbers** (business-logic surfaces like gambling white-label sites are in `kb-gray-market`):

- Hit known CVEs by version; first identify the component and version, then match against ranges.
- Works for both white-box and black-box: `fingerprint → version → entry`; prefer "fileless" payloads (command output / reverse shell) to minimize cleanup.

## Entries

| File | Vulnerability | Severity | Entry point |
|---|---|---|---|
| [command-injection.md](references/command-injection.md) | Command injection (semicolons / backticks / $() and blind exfiltration) | critical | Parameter concatenated into system/exec/popen |
| [cve-2017-9841-phpunit.md](references/cve-2017-9841-phpunit.md) | PHPUnit eval-stdin RCE | critical | POST /vendor/phpunit/.../eval-stdin.php |
| [cve-2018-7600-drupalgeddon2.md](references/cve-2018-7600-drupalgeddon2.md) | Drupal Form API RCE (Drupalgeddon2) | critical | - |
| [cve-2019-11043-phpfpm-underflow.md](references/cve-2019-11043-phpfpm-underflow.md) | PHP-FPM path_info underflow RCE | critical | - |
| [cve-2019-16759-vbulletin.md](references/cve-2019-16759-vbulletin.md) | vBulletin widget config code execution | critical | - |
| [cve-2021-3129-laravel-ignition.md](references/cve-2021-3129-laravel-ignition.md) | Laravel Ignition debug-mode arbitrary file read → RCE (CVE-2021-3129) | critical | solution parameter of POST /_ignition/execute-solution |
| [cve-2021-41773-apache-path-traversal.md](references/cve-2021-41773-apache-path-traversal.md) | Apache HTTP Server path traversal / CGI RCE | critical | /cgi-bin/.%2e/%2e%2e/bin/sh |
| [cve-2023-23752-joomla-config-leak.md](references/cve-2023-23752-joomla-config-leak.md) | Joomla unauthenticated config disclosure (API) | medium | /api/index.php/v1/config/application?public=true |
| [cve-2023-6553-backup-migration-rce.md](references/cve-2023-6553-backup-migration-rce.md) | WordPress Backup Migration unauthenticated RCE (CVE-2023-6553) | critical | Parameter-injected include in backup-heart.php |
| [cve-2024-25600-bricks-rce.md](references/cve-2024-25600-bricks-rce.md) | WordPress Bricks unauthenticated RCE (CVE-2024-25600) | critical | queryEditor injection in /wp-json/bricks/v1/render_element |
| [cve-2024-27956-wp-automatic-sqli.md](references/cve-2024-27956-wp-automatic-sqli.md) | WordPress WP-Automatic unauthenticated SQL injection (CVE-2024-27956) | critical | q parameter of /wp-content/plugins/wp-automatic/csv.php |
| [cve-2024-4577-phpcgi-windows.md](references/cve-2024-4577-phpcgi-windows.md) | PHP-CGI Windows argument injection (best-fit encoding) | critical | - |
| [lfi-to-rce.md](references/lfi-to-rce.md) | LFI → RCE (log inclusion / pearcmd / PHP filter chain) | critical | Inclusion parameters like ?page=  ?file=  ?lang= |
| [nginx-alias-traversal.md](references/nginx-alias-traversal.md) | Nginx alias path traversal (arbitrary file read / source disclosure) | high | /static../  /files..;/  alias without trailing / |
| [php-object-injection.md](references/php-object-injection.md) | PHP deserialization (POP chain → RCE / phar trigger) | critical | unserialize($_COOKIE) / phar:// file operations |
| [sqli-union-error.md](references/sqli-union-error.md) | SQL injection (error-based / UNION / stacked) general playbook | critical | Numeric/string parameters |
| [ssti-rce.md](references/ssti-rce.md) | SSTI template injection → RCE (Jinja2 / Twig / Freemarker) | critical | User input concatenated into template strings |
| [thinkphp5-rce.md](references/thinkphp5-rce.md) | ThinkPHP 5.x method injection / routing RCE | critical | - |
| [xxe-file-read.md](references/xxe-file-read.md) | XXE external entity injection (file read / SSRF / OOB exfiltration) | high | Endpoints with Content-Type: application/xml |

## How to use this page

1. **Find the real origin server before talking about vulnerabilities**: these sites are almost always behind CDN/cloud WAFs; the `www.` record points to the protection node. Certificate transparency (crt.sh), favicon `icon_hash`, historical DNS, subdomains, mail headers `Received`, and SPF/MX can all reveal the origin IP. Hitting the origin directly makes a completely different difference in success rate and stability.
2. **Prioritization for custom-built sites**: source/backup disclosure (get the full site logic in one step) → API IDOR/BOLA (read all members/orders) → payment callbacks (money flow) → upload (get a foothold) → SMS (assist takeover). Don't grind on upload first; check for `.git` first.
3. **Forensics and noise**: for payment issues, verify only with your own test orders; in the report, state clearly "order number + amount + status change". For IDOR/BOLA, pull only 1-2 records — don't drag the whole member database down as a trophy.
