---
name: serverless-framework
description: "Build and deploy AWS apps with Serverless Framework v4."
version: 1.0.1
author: Serverless Inc., adapted by Hermes Agent
license: MIT
metadata:
  managed-by: serverless-framework
  upstream_version: 7
  hermes:
    tags: [serverless-framework, serverless-yml, aws, lambda, api-gateway, web-apps, python, iac]
    related_skills: [serverless-mcp, aws-serverless, aws-cdk]
  source:
    upstream_repo: https://github.com/serverless/agent-plugins
    upstream_commit: 92983e3ee2321d9b445dd482007dfa3a308979f2
    upstream_skill_path: skills/serverless-framework
    upstream_license: MIT
    vendored_snapshot: true
---

# Serverless Framework

> **Hermes notes** (added here; the rest of this file is upstream text)
>
> - This matches Serverless Framework 4.50.0. Check with `serverless --version`, and prefer `serverless agent docs` when the versions differ.
> - `serverless agent setup` writes skill files into `~/.claude/skills` or `~/.agents/skills`, and into the project. Hermes does not load skills from there. Ask the user before running it.
> - `serverless-dev-mode`, `serverless-sandboxes` and `serverless-upgrade` are not in this corpus. Read them with `serverless agent skills read <name>`, which installs nothing.
> - Version 4 needs a sign-in or a key for almost every command. It is free for individuals and for organizations with up to $2 million in annual revenue; larger ones need a paid subscription.
> - `deploy` and `remove` change a real AWS account. Confirm the account, region and stage with the user first.
>
> Corrections to the reference files, which are unchanged upstream text:
>
> - **`package-json-scripts.md`: the personal-stage scripts accept a shared stage.** With `STAGE=dev`, `remove:personal-stage` removes the shared `api` and `worker` services. Start the deploy and remove scripts with a guard that lists the project's shared stages:
>
>   ```json
>   "remove:personal-stage": "case ${STAGE:-$USER} in ''|dev|staging|prod) echo 'Refusing shared stage' >&2; exit 1;; esac; serverless remove --service=api,worker --stage ${STAGE:-$USER}"
>   ```
>
> - **`development-workflow.md`, steps 1 and 2:** `serverless dev` uses the deployed environment variables, IAM role and events, not those in `serverless.yml`. On a stage that is already deployed, deploy after changing them and before starting the session. If a session is running, stop it, deploy, and start it again.
> - **Deploying a personal stage (also step 4 under "First deploy of a service"):** `serverless deploy --stage <you>` is for a single-service project. At the root of a Compose project it deploys every service, including the data services, which can create a second, billable database. There, run `npm run deploy:personal-stage`, which names only the app services, with the guard above.
> - **`development-workflow.md`, VPC functions:** the check needs the function name: `serverless invoke -f <name> --stage <you>`.
> - **`multi-service.md`, shared event bus:** a personal stage that subscribes to the `dev` bus gets matching events from every stage that publishes there. Put the stage in the event and filter on it in `pattern` before testing anything with side effects.
> - **`python.md`, Linux wheels without Docker:** pip checks dependency conditions such as `sys_platform == "linux"` or `python_version` against your machine, not Lambda, whatever `--platform` and `--python-version` say. It can leave out a dependency without an error. Use `dockerizePip: true` when dependencies have such conditions.
> - **`python.md`, wheel tags:** the two `--platform` values reject some compatible wheels, such as `manylinux_2_24` and `manylinux_2_27`. Add the wheel's own tag as another `--platform`, or use Docker.
> - **`python.md`, checking a build:** valid Linux files can have names without `linux`, such as `_rust.abi3.so`. Unzip the package and run `file` on each `.so`: expect `ELF` and the function's architecture (`x86-64` or `aarch64`).

The Serverless Framework deploys applications to AWS from one
`serverless.yml`: functions, the events that trigger them, and any other AWS
resources they need, as one stack per stage.

## Start here

- In every project with a `serverless.yml`, run `serverless agent setup` in
  that directory, even when this skill is already installed. It adds the
  Framework's project skills (one per feature) to the project and reports
  sign-in, AWS credentials, and the service, with a fix for anything missing.
  Keep the project skills even when the service doesn't use a feature yet:
  each one loads only when a task involves its feature, including adding it.
  Committing them is optional; it gives them to cloud and CI agents that
  start from a fresh clone of the repository.
- In a repository with several services, run `serverless agent setup` once at
  the repository root (the folder with `.git`) instead: every service shares
  that one copy of the project skills, and setup in a service keeps it current
  rather than adding another
  ([references/agent-commands.md](references/agent-commands.md)).
- Sort out sign-in with the user before the work that needs it: every command
  that builds or deploys needs it and AWS credentials
  ([references/cli.md](references/cli.md)), `serverless package` included.
- Give a database or other data store (DynamoDB, RDS, S3 buckets) its own
  service, deployed once to a shared stage; the app service reads its names
  and ARNs through `${param:...}`
  ([references/multi-service.md](references/multi-service.md)).
- Develop a feature test-first on a personal stage, with `serverless dev`,
  unit tests, and integration tests against the deployed stage
  ([references/development-workflow.md](references/development-workflow.md)).
- Don't answer from memory. `serverless agent docs` lists the documentation
  that ships with the installed CLI, matching its version and with no network
  needed; `serverless agent docs <path>` prints a page.
- When the user reports what a read-only command printed (`serverless logs`,
  `info`, `agent inspect`), run it yourself first and work from its message.

## First deploy of a service

1. `serverless agent setup` in the service directory.
2. Sign-in and AWS credentials, resolved with the user.
3. `serverless package`, which catches config and build errors before
   anything deploys. In a Compose project, deploy the services this one
   reads outputs from first (a data service, for example), then package it.
4. `serverless deploy --stage ${STAGE:-$USER}`: the developer's own stage,
   not the shared `dev`
   ([references/package-json-scripts.md](references/package-json-scripts.md)).
   Use `$USER` only when it is their name. If their name differs, deploy with
   it and have them set `STAGE`; if you don't know it, or `$USER` is generic
   (`root`, `ubuntu`), ask.
5. Verify with a real request to the endpoint, or `serverless invoke` and
   `serverless logs`.

## Choosing the compute

One service can mix these blocks; pick by the shape of the code.

| The code is                                                                                                                                                  | Block       | Read                                                         |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------- | ------------------------------------------------------------ |
| A handler `(event, context)` for events (queues, schedules, S3, streams) or API Gateway routes                                                               | `functions` | [references/serverless-yml.md](references/serverless-yml.md) |
| A standard HTTP server that listens on a port: Express, Fastify, Hono, Next.js; or a Python ASGI/WSGI app: FastAPI, Flask, Django (AWS Lambda Web Functions) | `webApps`   | [references/web-apps.md](references/web-apps.md)             |
| Untrusted, AI-generated or per-session code in isolated containers (AWS Lambda MicroVMs)                                                                     | `sandboxes` | the `serverless-sandboxes` skill                             |
| An MCP server for AI clients                                                                                                                                 | `mcp`       | the `serverless-mcp` skill                                   |
| An AI agent on Amazon Bedrock AgentCore                                                                                                                      | `ai.agents` | `serverless agent docs providers/aws/guide/agents`           |

Web apps take no events: when the same work also needs a queue consumer or a
schedule, put that part under `functions` in the same service.

## Where to look

- A new service; `serverless.yml` keys, events, IAM:
  [references/serverless-yml.md](references/serverless-yml.md).
- A starting point to adapt, or a working service for a runtime, event, or
  integration: the [Serverless Framework examples](https://github.com/serverless/examples).
- Extending the Framework past its built-in features (check
  `serverless agent docs` first): a plugin from the
  [Serverless plugins](https://github.com/serverless/plugins), added with
  `serverless plugin install --name <plugin>`. The Framework builds
  JavaScript and TypeScript itself, so it needs no bundler plugin
  (serverless-esbuild, serverless-webpack, serverless-plugin-typescript), nor
  the plugins it now includes, such as serverless-python-requirements.
- A database or other stateful resource, several services, values passed
  between services or stages, Compose, personal stages:
  [references/multi-service.md](references/multi-service.md), with
  [references/package-json-scripts.md](references/package-json-scripts.md).
- Adding or changing a feature (`serverless dev`, unit and integration
  tests): [references/development-workflow.md](references/development-workflow.md).
- Python functions (packaging dependencies, building for Lambda from macOS or
  Windows, the local loop):
  [references/python.md](references/python.md).
- Operating the CLI, credentials, CI/CD, troubleshooting:
  [references/cli.md](references/cli.md).
- The agent commands (`setup`, `docs`, `skills`, `inspect`, the CLI's own MCP
  server `serverless mcp`, `dev`): [references/agent-commands.md](references/agent-commands.md).
- Upgrading from v1–v3, or cleaning up older v4 config: the
  `serverless-upgrade` skill.
- Running the deployed stage's functions on this machine while developing,
  by a person or an agent (`serverless dev`, `--detach`, `dev wait`,
  `dev stop`): the `serverless-dev-mode` skill.
- Hosting an MCP server on AWS: the `serverless-mcp` skill.
- Untrusted, AI-generated, or per-session code in isolated compute: the
  `serverless-sandboxes` skill.

`agent setup` installs these four project skills into the project; where they
are not installed, `serverless agent skills read <name>` prints them.

## Gotchas

- `serverless` with no arguments waits at an interactive template picker.
  Write `serverless.yml` yourself; a person at a terminal can run it to
  scaffold a project.
- A project whose `frameworkVersion` pins v1–v3, or whose `devDependencies`
  list `serverless` v1–v3, cannot run `agent setup` or other v4 commands: set
  `frameworkVersion: '4'`, remove the local copy (`npm uninstall serverless`),
  then run `serverless agent setup` and follow the serverless-upgrade skill.
- `serverless package` checks the config and the build; checks against the AWS
  account, such as a resource name already taken, happen at deploy.
- From a tool call, start `serverless dev` with `--detach` and
  `--stage <you>`, and end it with `serverless dev stop`, which restores the
  functions; when a session was killed, `serverless dev restore --stage <you>`
  does (the `serverless-dev-mode` skill).
- When `serverless login` lists several orgs, ask which one the service
  belongs to and write `org:` into `serverless.yml`
  ([references/cli.md](references/cli.md)).
- A configuration change pushed with `serverless deploy function` stays after
  a later `serverless deploy`, which changes only what differs from the last
  template. Run `serverless deploy function -f NAME` again from the
  configuration you want.
- An `npm warn install-scripts` line naming `serverless` during
  `npm i -g serverless` is harmless: the CLI downloads its binary on first
  run.
