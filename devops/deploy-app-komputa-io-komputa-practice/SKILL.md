---
name: deploy-app
description: Standardize pre-deploy checks, staging/production deployment steps, smoke verification, and rollback for this application. Fill in placeholders before first use.
---

# Deploy Application (Template)

> **Customize this file for your environment** before running any deployment. Keep real credentials, tokens, and connection strings out of this file — reference secret names or pipeline variables only.

## 1. Target environment

- **Application name:** `<app-name>`
- **Hosting target:** `<IIS | Azure App Service | Azure Container Apps | Docker | Windows Service>`
- **Staging URL / host:** `<https://staging.example.internal>`
- **Production URL / host:** `<https://app.example.internal>`
- **CI/CD pipeline:** `<Azure Pipelines / GitHub Actions URL or pipeline name>`
- **Secret store:** `<Azure Key Vault / IIS Machine Config / Pipeline Variable Group>`

## 2. Pre-deploy gate (must all pass first)

1. Working tree is clean and PR is merged (or approved at exact head SHA).
2. Automated build and tests are green:
   ```sh
   # Replace with your repo's build & test command
   dotnet build --configuration Release
   dotnet test --configuration Release
   ```
3. Independent `/verify` passed on this head SHA.
4. Database migrations (if any) are backward-compatible and backed up.

## 3. Human approval gate (Tier 3)

**Stop and obtain explicit engineer approval** before deploying to production. State:
- Exact commit SHA / release version being deployed
- Summary of changes and any config/schema updates
- Rollback plan

## 4. Deploy steps

Replace with your team's exact commands (for example `dotnet publish`, Azure CLI `az webapp deploy`, Web Deploy / IIS script, or triggering an Azure DevOps release pipeline):

```powershell
# Example: publish self-contained / framework-dependent release bundle
# dotnet publish src/<App>/<App>.csproj -c Release -o ./publish
# <your deploy command here>
```

## 5. Post-deploy smoke checks

Run immediately after deployment and record the results:

- [ ] Health endpoint returns HTTP 200 (`curl -fsS <URL>/health`)
- [ ] Primary user workflow succeeds end-to-end
- [ ] Application logs / telemetry show no new startup or runtime errors

## 6. Rollback procedure

Document the exact 1-command or portal rollback path:

- **App rollback:** `<redeploy previous build artifact / swap Azure deployment slot / restore IIS folder>`
- **Database rollback (if applicable):** `<restore pre-deploy backup or run down-migration>`
