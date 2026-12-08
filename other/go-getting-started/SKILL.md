---
name: encore-v1-go-getting-started
description: Encore v1 - Set up Encore Go from scratch. Install the CLI, log in, create an app, check that it runs, and connect Encore's MCP servers, with a pointer to the skill for each step. Ends where building starts. Not for architecture or feature questions.
when_to_use: >-
  User has no Encore project yet and wants to get set up with Encore Go end to end: install the CLI, log in, create a hello-world Go app, check that it runs, and connect Encore's MCP servers. For a single step, use `encore-v1-install`, `encore-v1-login`, `encore-v1-create-app`, `encore-v1-run`, or `encore-v1-mcp`. SKIP if the user already has an Encore Go project and is asking about architecture, services, endpoints, or specific features. Those go to `encore-v1-go-service`, `encore-v1-go-api`, `encore-v1-go-pubsub`, etc. Trigger phrases: "set up Encore Go", "completely new to Encore", "first time", "get started with Encore Go", "hello world Go", "just starting out".
---

# Setting Up Encore Go

## Instructions

Check the app's version first. An `encore.app.json` file, `@encore.dev/sdk` or `sdk.encore.dev/v2` imports, or `encore.service.json` files mean an Encore Cloud SDK (v2) app: these skills don't apply, so tell the user and suggest `npx skills add encoredev/skills`.

This guide is for Encore Go. For Encore.ts, use `encore-v1-getting-started`. If the user hasn't said which language they want, ask.

Do the steps in order. Each step says how to tell it worked. If a step fails, load the skill it names.

### 1. Check the CLI

```bash
encore version
```

- **Prints `encore version v...`:** go to step 2.
- **Command not found:** install it (`encore-v1-install`), then go to step 2.

### 2. Log in

Skip this step if the user only wants to run the app locally.

```bash
encore auth whoami
```

- **`logged in as <email>`:** go to step 3.
- **`not logged in.`:** start `encore auth login` in the background. Send the user the pairing code and URL it prints, and ask them to approve it in a browser on any device. Wait for `Successfully logged in!` (`encore-v1-login`).
- **`logged in as app <app-id>`, or no person can approve a login (CI):** an auth key can't create apps. Ask the user to create the app in the Cloud Dashboard, then run `encore app clone <app-id>`, `cd` into it, and go to step 4.

### 3. Create the app

```bash
encore app create my-app --example=hello-world
cd my-app
```

- **Ends with `Successfully created app my-app!`:** go to step 4.
- **Empty app:** for an app with no services, use `--example=empty` instead, and skip step 4.
- **Other templates and errors:** see `encore-v1-create-app`.

### 4. Check that it runs

```bash
encore check 'curl /hello/world'
```

- **Prints `"Message": "Hello, world!"` and exits 0:** go to step 5.
- **Fails:** see `encore-v1-run`.

To keep the app running for the user, start `encore run` in the background, never in the foreground (`encore-v1-run`). The API is at `http://localhost:4000`, and the local development dashboard, with a trace of every request, is at `http://localhost:9400`.

### 5. Connect Encore's MCP servers

The MCP servers let you inspect and call the app while you build it, and read its deploys once it's on Encore Cloud. If the user created the app with `--llm-rules=<tool>`, the local server may already be configured for that tool: check before adding it again.

1. **Local server:** from the app's root directory, run `encore mcp start`. It prints `MCP stdio Command: encore mcp run --app=<app-id>`. Add that command to the user's tool. In Claude Code:

   ```bash
   claude mcp add --transport stdio encore-local -- encore mcp run --app=<app-id>
   ```

2. **Encore Cloud server** (only if you logged in at step 2):

   ```bash
   claude mcp add --transport http --scope user encore-cloud https://api.encore.dev/mcp
   ```

3. **Cursor, VS Code, other tools, or an API key instead of signing in:** see `encore-v1-mcp`.

### 6. Report back

Setup is done. Tell the user:

- **Where the app is:** its directory, and, if it's on Encore Cloud, its Cloud Dashboard at `https://app.encore.dev/<app-id>`.
- **What's left for them:** their tool loads the new MCP servers when it restarts. If you added `encore-cloud`, they also need to authenticate it once: in Claude Code, `/mcp`, select `encore-cloud`, and choose **Authenticate**.

To build on the app, load the skill for the task. The hello-world app has one service, `hello`, in `hello/`.

| To | Load |
|----|------|
| Add endpoints, validation, and errors | `encore-v1-go-api` |
| Add services or call one service from another | `encore-v1-go-service` |
| Add a SQL database | `encore-v1-go-database` |
| Require login on endpoints | `encore-v1-go-auth` |
| Add Pub/Sub, cron jobs, buckets, secrets, or caching | `encore-v1-go-pubsub`, `encore-v1-go-cron`, `encore-v1-go-bucket`, `encore-v1-go-secret`, `encore-v1-go-cache` |
| Write tests | `encore-v1-go-testing` |
| Deploy: commit, then `git push encore` | `encore-v1-deploy` |
