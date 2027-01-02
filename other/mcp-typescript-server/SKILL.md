---
name: mcp-typescript-server
description: "Build and review MCP servers with the TypeScript SDK v2."
version: 1.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [mcp, typescript, node, server, sdk, streamable-http, stdio, zod]
    related_skills: [native-mcp, fastmcp-http-python-docker-server, mcpjam-inspector, aws-mcp-setup]
---

# MCP TypeScript Server Authoring

## Overview

This skill covers authoring MCP servers with the official **`@modelcontextprotocol/server`** TypeScript SDK **v2**, the stable release line implementing the **2026-07-28 MCP specification**. v1.x (`@modelcontextprotocol/sdk`) gets bug and security fixes for at least six months after the v2 release of 2026-07-27; v2 is the active development line.

The SDK runs on Node.js, Bun, and Deno. Tool and prompt schemas use **Standard Schema** — bring Zod v4, Valibot, ArkType, or any compatible library. Zod v4 (`zod/v4`) is the default in all examples here.

A complete MCP server is one file:

```ts
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

serveStdio(() => {
    const server = new McpServer({ name: 'weather', version: '1.0.0' });

    server.registerTool(
        'get-forecast',
        {
            description: 'Get the weather forecast for a city',
            inputSchema: z.object({ city: z.string() })
        },
        async ({ city }) => ({
            content: [{ type: 'text', text: `Sunny in ${city} all week.` }]
        })
    );

    return server;
});
```

## When to Use

- Building a new MCP server in TypeScript/Node.js (Bun or Deno also work)
- Scaffolding a server project with proper package layout, transports, and tests
- Registering tools, resources, or prompts with the v2 SDK API
- Choosing between stdio and Streamable HTTP transports
- Integrating MCP into an existing Express, Hono, Fastify, or Cloudflare Workers app
- Implementing sessionful or stateless HTTP serving, scaling across nodes
- Migrating a v1 server to v2 (`tool()` → `registerTool`, etc.)
- Reviewing an MCP server codebase for SDK correctness and security

Don't use for:
- Configuring Hermes' native MCP *client* — use `native-mcp` for that
- Python/FastMCP servers — use `fastmcp-http-python-docker-server`
- Protocol conformance testing or security review — use `mcpjam-inspector`

## Prerequisites

- **Node.js** 20+ (the packages declare `node >=20`), or Bun or Deno
- **TypeScript**
- **Zod 4.2+** (imported as `zod/v4`) or another Standard Schema-compatible library
- Install the server package: `npm install @modelcontextprotocol/server`

## Project Scaffold

### Package layout

```
my-mcp-server/
├── package.json
├── tsconfig.json
├── src/
│   ├── server.ts         # exports createServer()
│   ├── index.ts          # stdio entry: serveStdio(createServer)
│   └── http.ts           # HTTP entry: createMcpHandler(createServer)
├── scripts/
│   ├── run-stdio.sh      # local stdio launch
│   └── run-http.sh       # local HTTP launch
├── tests/
│   └── server.test.ts    # in-process Client tests
└── README.md
```

### package.json (essentials)

```json
{
  "name": "my-mcp-server",
  "version": "1.0.0",
  "type": "module",
  "main": "dist/index.js",
  "scripts": {
    "build": "tsc",
    "start:stdio": "node dist/index.js",
    "start:http": "node dist/http.js",
    "test": "vitest run"
  },
  "dependencies": {
    "@modelcontextprotocol/node": "^2.1.0",
    "@modelcontextprotocol/server": "^2.6.0",
    "zod": "^4.2.0"
  },
  "devDependencies": {
    "@modelcontextprotocol/client": "^2.6.0",
    "@types/node": "^24.0.0",
    "typescript": "^7.0.0",
    "vitest": "^4.0.0"
  }
}
```

> **Zod version:** the SDK needs Zod 4 schemas, and `zod` 4.2.0 or later to convert them without a warning. With `zod` 4 installed, `'zod'` and `'zod/v4'` both work; the examples use `import * as z from 'zod/v4'`, as the SDK docs do. With `zod` 3.25 installed, bare `'zod'` gives v3 schemas and `tools/list` fails with "Schema appears to be from zod 3".

### tsconfig.json (essentials)

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "outDir": "dist",
    "rootDir": "src",
    "types": ["node"],
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}
```

### Factory pattern

Always wrap server creation in a factory function. This is mandatory for HTTP serving (the handler builds a fresh instance per request) and recommended for stdio (keeps the entry cheap and testable):

```ts
function createServer(): McpServer {
    const server = new McpServer({ name: 'my-server', version: '1.0.0' });
    // register tools, resources, prompts here
    return server;
}
```

Keep the factory **cheap and side-effect-free**: create connection pools, caches, and shared clients once at module scope and close over them — never inside the factory.

## Tools

### Register a tool

`registerTool(name, config, handler)` — the only schema you write is `inputSchema` (a Zod object). The SDK derives the JSON Schema the model sees, validates arguments before the handler runs, and infers handler argument types.

```ts
server.registerTool(
    'search',
    {
        description: 'Search the product catalog',
        inputSchema: z.object({
            query: z.string().describe('Substring to match against product names'),
            limit: z.number().int().max(50).optional()
        })
    },
    async ({ query, limit }) => {
        const hits = catalog.filter(p => p.name.toLowerCase().includes(query.toLowerCase()));
        const names = hits.slice(0, limit ?? 10).map(p => p.name);
        return { content: [{ type: 'text', text: names.join('\n') }] };
    }
);
```

`.describe()` on schema fields survives the Zod → JSON Schema conversion — it becomes the `description` the model sees in `tools/list`. This is the only documentation the model gets for that argument.

### Tool with no arguments

Omit `inputSchema` entirely:

```ts
server.registerTool(
    'clear-catalog',
    {
        title: 'Clear the catalog',
        description: 'Remove every product from the catalog',
        annotations: { readOnlyHint: false, destructiveHint: true, idempotentHint: true }
    },
    async () => {
        catalog.length = 0;
        return { content: [{ type: 'text', text: 'Catalog cleared' }] };
    }
);
```

`title` is the display name; `annotations` are behavior hints for the client. They never change how the SDK runs the tool, and they are not a security control: clients must treat hints from an untrusted server as untrusted, so enforce permissions in the handler.

### Structured output

Add `outputSchema` and return `structuredContent` alongside the human-readable `content`:

```ts
server.registerTool(
    'product-details',
    {
        description: 'Look up one product by its exact name',
        inputSchema: z.object({ name: z.string() }),
        outputSchema: z.object({ name: z.string(), price: z.number() })
    },
    async ({ name }) => {
        const product = catalog.find(c => c.name === name);
        if (!product) throw new Error(`No product named ${name}`);
        const output = { name: product.name, price: product.price };
        return {
            content: [{ type: 'text', text: JSON.stringify(output) }],
            structuredContent: output
        };
    }
);
```

The SDK validates `structuredContent` against `outputSchema` before the result leaves the server and advertises the derived JSON Schema in `tools/list`.

### Error handling in tool handlers

- **Argument validation failure:** the SDK rejects it before the handler runs — returns `{ content: [{ type: 'text', text: 'Input validation error: ...' }], isError: true }`. The model reads the message and retries.
- **Tool handler throws or returns `isError: true`:** the SDK catches the throw, and either way the client gets an `isError: true` tool result. Use this for application-level failures (API down, not found). The thrown message reaches the model, so keep secrets and internal details out of it.
- **Protocol errors:** errors thrown from resource and prompt callbacks reach the client as JSON-RPC errors that the model never sees. In a tool handler only `UrlElicitationRequiredError` and `MissingRequiredClientCapabilityError` do. See `https://ts.sdk.modelcontextprotocol.io/v2/servers/errors`.

### Content types in tool results

The `content` array accepts:

- `{ type: 'text', text: string }`
- `{ type: 'image', data: string, mimeType: string }` — base64-encoded
- `{ type: 'audio', data: string, mimeType: string }` — base64-encoded
- `{ type: 'resource_link', uri: string, name: string, mimeType?: string }` — `name` is required
- `{ type: 'resource', resource: { uri: string, mimeType?: string, text?: string, blob?: string } }`

## Resources

Resources are **application-controlled** read-only data (files, database rows, rendered reports). The client decides what to read, unlike tools which are model-controlled.

### Static resource

```ts
import { McpServer, ResourceTemplate } from '@modelcontextprotocol/server';

server.registerResource(
    'config',
    'config://app',
    {
        title: 'Application Config',
        description: 'Application configuration data',
        mimeType: 'text/plain'
    },
    async (uri) => ({
        contents: [{ uri: uri.href, text: 'log_level=info\nregion=eu-west-1' }]
    })
);
```

### Resource template (URI pattern)

```ts
server.registerResource(
    'user-profile',
    new ResourceTemplate('users://{userId}/profile', { list: undefined }),
    {
        title: 'User Profile',
        description: 'Profile data for one user',
        mimeType: 'application/json'
    },
    async (uri, { userId }) => ({
        contents: [{ uri: uri.href, mimeType: 'application/json', text: JSON.stringify({ userId, plan: 'pro' }) }]
    })
);
```

Matched variables arrive parsed as the read callback's second argument. Pass `list: undefined` when instances are unbounded; pass a `list` callback when the set is enumerable:

```ts
new ResourceTemplate('teams://{teamId}/roster', {
    list: async () => ({
        resources: [
            { uri: 'teams://core/roster', name: 'Core team roster' },
            { uri: 'teams://growth/roster', name: 'Growth team roster' }
        ]
    })
})
```

### Resource contents

The read callback returns `{ contents: [...] }`. Each item carries either `text` or a base64 `blob`, plus `uri` and optional `mimeType`:

```ts
async (uri) => ({
    contents: [
        { uri: uri.href, mimeType: 'text/markdown', text: 'Report text...' },
        { uri: uri.href, mimeType: 'image/png', blob: base64PngString }
    ]
})
```

### File-backed path sanitization

A template variable that becomes a filesystem path is client-controlled input. Resolve it to a real path and reject anything outside the root before reading:

```ts
import { readFile, realpath } from 'node:fs/promises';
import path from 'node:path';

const DOCS_ROOT = await realpath('./docs');

server.registerResource(
    'doc',
    new ResourceTemplate('docs://{file}', { list: undefined }),
    { description: 'A markdown page from the docs directory', mimeType: 'text/markdown' },
    async (uri, { file }) => {
        const requested = await realpath(path.join(DOCS_ROOT, String(file)));
        if (!requested.startsWith(DOCS_ROOT + path.sep)) {
            throw new Error(`${uri.href} resolves outside the docs root`);
        }
        return { contents: [{ uri: uri.href, text: await readFile(requested, 'utf8') }] };
    }
);
```

Both details matter: `realpath` follows symlinks that point out of the root, and the trailing `path.sep` stops a sibling such as `/srv/docs-private` from passing a check for `/srv/docs`.

## Prompts

Prompts are **user-controlled** message templates surfaced as slash commands or menu entries. The client picks a prompt; the model picks tools.

### Register a prompt

```ts
import { McpServer } from '@modelcontextprotocol/server';
import * as z from 'zod/v4';

server.registerPrompt(
    'review-code',
    {
        title: 'Code Review',
        description: 'Review code for best practices and potential issues',
        argsSchema: z.object({
            code: z.string().describe('The code to review')
        })
    },
    ({ code }) => ({
        messages: [
            {
                role: 'user' as const,
                content: { type: 'text' as const, text: `Review this code:\n\n${code}` }
            }
        ]
    })
);
```

`argsSchema` is a Zod object schema. A failed prompt validation is a protocol error (`-32602`), unlike tool argument rejection which comes back as `isError: true`.

### Multi-message prompts

Include an `assistant` message to seed how the model's reply starts:

```ts
({ error }) => ({
    messages: [
        { role: 'user' as const, content: { type: 'text' as const, text: `Explain this compiler error:\n\n${error}` } },
        { role: 'assistant' as const, content: { type: 'text' as const, text: 'The one-line cause:' } }
    ]
})
```

### Embed a resource in a prompt message

```ts
({ code }) => ({
    messages: [
        {
            role: 'user' as const,
            content: {
                type: 'resource' as const,
                resource: { uri: 'doc://style-guide', mimeType: 'text/markdown', text: styleGuideText }
            }
        },
        {
            role: 'user' as const,
            content: { type: 'text' as const, text: `Review this code against the style guide:\n\n${code}` }
        }
    ]
})
```

`content` accepts: `text`, `image`, `audio`, `resource_link`, and `resource`.

## Transports

### stdio

For local servers launched as child processes by an MCP host:

```ts
import { serveStdio } from '@modelcontextprotocol/server/stdio';

void serveStdio(createServer);
console.error('MCP server running on stdio');
```

`serveStdio` takes a factory and handles the transport lifecycle. Use `console.error` for logs — stdout is reserved for MCP protocol messages.

### Streamable HTTP (stateless default)

For remote/shared servers. `createMcpHandler(factory)` returns a web-standard handler:

```ts
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';
import * as z from 'zod/v4';

const handler = createMcpHandler(() => {
    const server = new McpServer({ name: 'notes', version: '1.0.0' });
    server.registerTool('add-note', {
        description: 'Save a note',
        inputSchema: z.object({ text: z.string() })
    }, async ({ text }) => ({ content: [{ type: 'text', text: `Saved: ${text}` }] }));
    return server;
});

// handler.fetch is a web-standard (Request) => Promise<Response>
// handler.close for shutdown
// handler.notify / handler.bus for change notifications
```

**Per-request factory:** the factory runs once per HTTP request — a fresh `McpServer` instance serves every request. The handler holds nothing between requests. Register tools, resources, and prompts *inside* the factory, never on a shared instance outside it.

The factory receives the request context: `{ era, authInfo, requestInfo }`:

```ts
const perCaller = createMcpHandler(({ authInfo }) => {
    const server = new McpServer({ name: 'notes', version: '1.0.0' });
    server.registerTool('whoami', { description: 'Name the authenticated caller' }, async () => ({
        content: [{ type: 'text', text: authInfo?.clientId ?? 'anonymous' }]
    }));
    return server;
});
```

### Mounting on runtimes

| Runtime | How to mount |
|---|---|
| Cloudflare Workers, Deno, Bun | `export default handler` — no Host, Origin or token check; wrap `handler.fetch` first (see Security) |
| Node.js (`node:http`) | `toNodeHandler(handler)` from `@modelcontextprotocol/node` + `localhostHostValidation` / `localhostOriginValidation` guards |
| Express | `createMcpExpressApp()` from `@modelcontextprotocol/express`, then mount `toNodeHandler(handler)` |
| Hono | `createMcpHonoApp()` from `@modelcontextprotocol/hono`, then route to `handler.fetch` |
| Fastify | `createMcpFastifyApp()` from `@modelcontextprotocol/fastify`, then mount `toNodeHandler(handler)` |

The app factories take options, not the handler. Install the framework itself too (`express`, `hono` or `fastify` is a peer dependency). Each factory checks `Host` and `Origin` by default on a localhost bind:

```ts
// Express: express.json() is already applied, so pass the parsed body on
const app = createMcpExpressApp();
const node = toNodeHandler(handler);
app.all('/mcp', (req, res) => void node(req, res, req.body));
app.listen(3000, '127.0.0.1');

// Hono (Context is a type import from 'hono')
const honoApp = createMcpHonoApp();
honoApp.all('/mcp', (c: Context) => handler.fetch(c.req.raw, { parsedBody: c.get('parsedBody') }));

// Fastify
const fastifyApp = createMcpFastifyApp();
fastifyApp.all('/mcp', (request, reply) => node(request.raw, reply.raw, request.body));
```

Binding to all interfaces drops the localhost default. Name the hosts you serve and add authentication: `createMcpExpressApp({ host: '0.0.0.0', allowedHosts: ['api.example.com'] })`.

On plain `node:http`, bind to loopback explicitly and compose the Host/Origin validation guards:

```ts
import { createServer as createHttpServer } from 'node:http';
import { localhostHostValidation, localhostOriginValidation, toNodeHandler } from '@modelcontextprotocol/node';
import { createMcpHandler } from '@modelcontextprotocol/server';
import { createServer } from './server.js';

const nodeHandler = toNodeHandler(createMcpHandler(createServer));
const validateHost = localhostHostValidation();
const validateOrigin = localhostOriginValidation();

createHttpServer((req, res) => {
    // Each guard sends the 403 itself and returns false when it rejects
    if (!validateHost(req, res) || !validateOrigin(req, res)) return;
    void nodeHandler(req, res);
}).listen(3000, '127.0.0.1');
```

## Security

### Host and Origin validation

The handler trusts its caller — it validates no `Host` or `Origin` header. Mount these checks **in front** of it:

- **DNS rebinding defense:** on localhost binds, the `Host` check stops a malicious page from resolving its domain to `127.0.0.1` and treating your local server as same-origin.
- Framework adapters (`createMcpExpressApp`, `createMcpHonoApp`, `createMcpFastifyApp`) arm both validations by default on localhost binds.
- On bare fetch runtimes, use `hostHeaderValidationResponse` and `originValidationResponse` from `@modelcontextprotocol/server` in front of `handler.fetch`. Both take a list of hostnames:

```ts
import { hostHeaderValidationResponse, originValidationResponse } from '@modelcontextprotocol/server';

export default {
    async fetch(request: Request): Promise<Response> {
        const rejected =
            hostHeaderValidationResponse(request, ['api.example.com']) ??
            originValidationResponse(request, ['app.example.com']);
        return rejected ?? handler.fetch(request);
    }
};
```

### Authentication

`authInfo` is **pass-through**: the handler never reads it from headers and never verifies a token. Verify the bearer token in front of the handler and pass the result via `fetch`'s second argument. Destructure `authInfo` inside the factory to build per-caller instances; tool handlers also read it as `ctx.http.authInfo`.

In Express, `requireBearerAuth({ verifier })` from `@modelcontextprotocol/express` checks the token and sets `req.auth`, which `toNodeHandler` forwards. You supply the verifier; it must reject tokens issued for another audience. See `https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization`.

### Secrets

- Keep secrets out of source — use environment variables.
- Never hardcode API keys in code or examples.
- Raise clear errors for missing env vars and upstream HTTP failures.

## Sessions, State, and Scaling

### Stateless (v2 default)

`createMcpHandler` builds a fresh instance per request and holds nothing between requests. The endpoint is **stateless and scales horizontally** — put nodes behind any load balancer, no session affinity needed.

### Sessionful (2025-era transport)

Sessions belong to the hand-wired `NodeStreamableHTTPServerTransport` (2025-era). The 2026-07-28 revision is per-request and has no `Mcp-Session-Id`.

```ts
import { NodeStreamableHTTPServerTransport } from '@modelcontextprotocol/node';
import { randomUUID } from 'node:crypto';

const transport = new NodeStreamableHTTPServerTransport({
    sessionIdGenerator: () => randomUUID()
});
```

A sessionful deployment keeps a `Map<string, NodeStreamableHTTPServerTransport>`, builds a transport on `initialize`, stores it in `onsessioninitialized`, and routes later requests by `Mcp-Session-Id`. Close idle sessions, cap how many can be open, and answer an unknown id with `404`. See the v2 docs "Sessions, state, and scaling" page for the full Express route handler.

### Stream resumability

Configure an `EventStore` (two-method contract: `storeEvent` + `replayEventsAfter`) over shared storage. The transport stamps SSE messages with event IDs; clients reconnect with `Last-Event-ID` and the transport replays missed events. `examples/shared/src/inMemoryEventStore.ts` in the SDK repo is a reference implementation (in memory, single-process only).

### Cross-node scaling

The stateless default needs no shared state. For cross-node `subscriptions/listen` notifications, implement `ServerEventBus` over your pub/sub and pass it to `createMcpHandler`:

```ts
const handler = createMcpHandler(buildServer, { bus: redisBus });
```

## Testing

Drive the server through a real `Client`, in-process: pass `handler.fetch` as the client transport's `fetch` option, so no port is opened.

```ts
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import { createMcpHandler } from '@modelcontextprotocol/server';
import { afterEach, beforeEach, expect, test } from 'vitest';
import { createServer } from '../src/server.js';

let handler: ReturnType<typeof createMcpHandler>;
let client: Client;

beforeEach(async () => {
    handler = createMcpHandler(createServer);
    client = new Client({ name: 'test-client', version: '1.0.0' }, { versionNegotiation: { mode: 'auto' } });
    // Nothing listens on this URL; handler.fetch answers in-process
    await client.connect(
        new StreamableHTTPClientTransport(new URL('http://test.local/mcp'), {
            fetch: (url, init) => handler.fetch(new Request(url, init))
        })
    );
});

afterEach(async () => {
    await client.close();
    await handler.close();
});

test('search tool returns results', async () => {
    const result = await client.callTool({ name: 'search', arguments: { query: 'mug' } });
    expect(result.content).toEqual([{ type: 'text', text: 'Travel mug\nMug rack' }]);

    // Schema rejection
    const rejected = await client.callTool({ name: 'search', arguments: { query: 'mug', limit: 999 } });
    expect(rejected.isError).toBe(true);
});
```

`InMemoryTransport.createLinkedPair()` also works in memory, but it only connects 2025-era instances. To cover stdio, spawn the built server with `StdioClientTransport` from `@modelcontextprotocol/client/stdio`.

## v1 → v2 Migration

| v1 | v2 |
|---|---|
| `server.tool(name, ...)` | `server.registerTool(name, config, handler)` |
| `server.resource(name, ...)` | `server.registerResource(name, uri, config, readCallback)` |
| `server.prompt(name, ...)` | `server.registerPrompt(name, config, callback)` |
| `StreamableHTTPServerTransport` + `connect()` | `createMcpHandler(factory)` |
| `McpServer` shared instance | Factory pattern, fresh instance per request |
| Zod v3 | Zod 4.2+ (`zod/v4`, Standard Schema) |
| `extra` handler argument | `ctx` (`ctx.mcpReq.*`, `ctx.http?.*`) |

On a clean branch, run the official codemod at the package root (it also rewrites `package.json`), then look for what it could not convert:

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' . --exclude-dir=node_modules
npx tsc --noEmit
```

Then review the upgrade guide at `https://ts.sdk.modelcontextprotocol.io/v2/migration/upgrade-to-v2`.

## Packages

The SDK is a monorepo with split packages:

| Package | Purpose |
|---|---|
| `@modelcontextprotocol/server` | Build MCP servers (core) |
| `@modelcontextprotocol/client` | Build MCP clients (for testing or client apps) |
| `@modelcontextprotocol/node` | Node.js-specific transports and helpers (`toNodeHandler`, `localhostHostValidation`, `NodeStreamableHTTPServerTransport`) |
| `@modelcontextprotocol/express` | Express middleware adapter |
| `@modelcontextprotocol/hono` | Hono adapter |
| `@modelcontextprotocol/fastify` | Fastify adapter |

## Common Pitfalls

1. **Using Zod 3 schemas.** `tools/list` fails with "Schema appears to be from zod 3". Install `zod` 4.2 or later and import it as `import * as z from 'zod/v4'`.

2. **Registering tools outside the factory.** In HTTP mode, the factory runs per request. Tools registered on a shared instance outside the factory won't be served. Always register inside the factory function.

3. **Using `console.log` on stdio transport.** stdout is reserved for MCP protocol messages. Use `console.error` for diagnostic output.

4. **Skipping Host/Origin validation on localhost HTTP.** Without the Host check, a malicious page can DNS-rebind to `127.0.0.1` and treat your local server as same-origin. Use the framework adapters (which arm both by default) or compose the guards manually.

5. **Treating `authInfo` as server-verified.** The handler never verifies tokens. Verify in front of the handler and pass the result through `authInfo`.

6. **Assuming v2 has `Mcp-Session-Id`.** The 2026-07-28 revision is per-request and stateless. Sessions are a 2025-era transport feature via `NodeStreamableHTTPServerTransport`.

7. **Using `tool()` / `resource()` / `prompt()` (v1 API).** These are removed in v2. Use `registerTool`, `registerResource`, `registerPrompt`.

8. **Creating expensive resources inside the factory.** The factory runs per HTTP request. Create connection pools, API clients, and caches at module scope and close over them.

9. **Not sanitizing file-backed resource paths.** When a `ResourceTemplate` variable maps to a filesystem path, compare the `realpath` with the root plus `path.sep` before reading.

10. **Forgetting `outputSchema` validation.** When returning `structuredContent`, the SDK validates it against `outputSchema` before sending. If the output doesn't match, the result is rejected.

## Verification Checklist

- [ ] `npm install @modelcontextprotocol/server` and `zod` succeed
- [ ] Installed `zod` is 4.2 or later
- [ ] All tools/resources/prompts are registered inside the factory function
- [ ] stdio entry uses `serveStdio(createServer)` (not `server.connect()` directly)
- [ ] HTTP entry uses `createMcpHandler(factory)` with Host/Origin validation in front
- [ ] No secrets in source; env vars used for API keys
- [ ] Tool argument validation works (rejected args return `isError: true`)
- [ ] `structuredContent` matches `outputSchema` when used
- [ ] File-backed resource templates sanitize and constrain paths
- [ ] Tests use an in-process `Client` from `@modelcontextprotocol/client`
- [ ] `console.error` used for logs on stdio (not `console.log`)
- [ ] Project builds with `tsc` and runs with `node dist/index.js`

## Key References

- **v2 docs home:** `https://ts.sdk.modelcontextprotocol.io/v2/`
- **GitHub:** `https://github.com/modelcontextprotocol/typescript-sdk`
- **MCP spec (2026-07-28):** `https://modelcontextprotocol.io/specification/2026-07-28`
- **Examples:** `https://github.com/modelcontextprotocol/typescript-sdk/tree/main/examples`
- **v1 docs (legacy):** `https://ts.sdk.modelcontextprotocol.io/`
- For the compact API surface cheat sheet, see `references/v2-api-quick-reference.md`
