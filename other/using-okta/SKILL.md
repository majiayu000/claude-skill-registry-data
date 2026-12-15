---
name: using-okta
description: "When the user wants to audit Okta users, inactive logins, assigned SaaS apps, or SSO sign-in logs for seat reclamation or access checks, read this before your first Okta step."
requires_tools: [SearchAppActions, RunAppAction]
---

# Okta

Use `SearchAppActions` with `app="okta"` for exact tool schemas and `RunAppAction` against the user's connected Okta org. Never ask for an Okta API token or password in chat.

## Common workflows

1. **Idle SaaS seat audit (60+ days inactive):**
   - Call `list_apps` (filter or search by vendor name such as Figma, Notion, or DocuSign) to get each app's `id`.
   - Call `list_app_users` for each `appId` to list assigned users.
   - Call `list_users` (paginating via `after`) and inspect each user's top-level `lastLogin` timestamp (`null` means never logged in). Note that Okta's `search` parameter does not support `lastLogin` inequality filters directly, so compare `lastLogin` against the cutoff date after fetching.
   - Cross-check recent SSO activity with `list_logs` using `since` and `filter='eventType eq "user.authentication.sso"'` when needed.
2. **Single-user lookup:** Call `get_user` with a user ID or login email.

## Boundaries

- Okta access is strictly read-only (`get_current_user`, `list_users`, `get_user`, `list_apps`, `list_app_users`, `list_logs`).
- Never attempt to deactivate users, rotate tokens, or change Okta policies directly; instead stage an approval card or summary for the user's IT/ops owner.
