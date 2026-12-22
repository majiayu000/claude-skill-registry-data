---
name: web-site-management
description: Operates and maintains a website (hosting, deploys, DNS, TLS, backups, uptime). Use when asked to manage, deploy, migrate or troubleshoot a site.
---

# Web site management

1. Identify the stack, host, environments (local, staging, production) and how a deploy happens before touching anything.
2. Take a backup (files and database) before any change on production, and say where it is.
3. Prefer small reversible changes; deploy to staging first when it exists; keep a rollback path.
4. Check after each change: HTTP status of key pages, TLS certificate validity and expiry, redirects (www, http to https), error logs, caches cleared.
5. DNS and domain changes: record current values before editing, mind TTL, change one thing at a time.
6. Keep secrets, `.env` files and credentials out of the repository and out of logs. Ask before any production change, purge or deletion.
