---
name: crestapps-core-mcp
description: Skill for CrestApps.Core Model Context Protocol support in any ASP.NET Core host. Covers AddMcpClient and AddCoreAIMcpClient with SSE and StdIO transports, the OAuth2 token service with IOAuth2MtlsHandlerFactory, McpConnection stores and custom IMcpClientTransportProvider, AddMcpServer with the MCP C# SDK, WithCrestAppsHandlers, MapMcp and HttpServerSessionMode, McpServerOptions authentication, opt-in tool exposure with ExposeAllTools and Tools (destructive, security and approval tools, kind annotations, aliases), agents as MCP tools with ExposeAllAgents and Agents, rich tool results through McpToolResultMapper, IAIToolContentProvider and IMcpToolContentProvider, catalog prompts and resources, custom resource types with AddCoreAIMcpResourceType and McpResourceTypeHandlerBase, knowledge figure resources, and upgrading 1.x MCP hosts.
license: Apache-2.0
metadata:
  author: CrestApps Team
  version: "1.0"
---

# CrestApps.Core MCP

`CrestApps.Core.AI.Mcp` provides both sides of MCP: a client that turns remote MCP servers into orchestrator tools, and server handlers that expose CrestApps tools, tool instances, agents, prompts and resources through the official MCP C# SDK. FTP and SFTP resource types are covered in `crestapps-core-mcp-file-resources`; giving tools to AI agents in the browser through `document.modelContext` is covered in `crestapps-core-webmcp`.

## Client

```csharp
builder.Services.AddCrestAppsCore(crestApps => crestApps
    .AddAISuite(ai => ai
        .AddOpenAI()
        .AddMcpClient(mcpClient => mcpClient
            .AddEntityCoreStores()))   // or .AddYesSqlStores(); registers the McpConnection catalog
    .AddEntityCoreSqliteDataStore("Data Source=app.db"));
```

- `AddCoreAIMcpClient(includeStdIoTransport: true)` registers `McpService`, `IOAuth2TokenService`, metadata caching, `IMcpCapabilityResolver`, `McpToolRegistryProvider`, `McpAICompletionContextBuilderHandler` and the `sse` and `stdIo` transports. Pass `false`, or call `AddCoreAIMcpServices()` plus `AddCoreAISseMcpClientTransport()`, to leave out the local-process transport.
- An `McpConnection.Source` names the transport. Settings live in `SseMcpConnectionMetadata` or `StdioMcpConnectionMetadata` on its `Properties`; secrets are protected with Data Protection.
- Profiles select connections through `AIProfileMcpMetadata.ConnectionIds`. Tools appear as `mcp:{connectionId}:{toolName}` entries.
- Add a transport by registering an `IMcpClientTransportProvider` and `McpClientAIOptions.AddTransportType(...)`.

### OAuth2 Token Service

`AddCoreAIOAuth2TokenService()` (called by `AddCoreAIServices()` and `AddCoreAIMcpServices()`) registers `IOAuth2TokenService` (`DefaultOAuth2TokenService`, tokens cached in `IMemoryCache`), the named `HttpClient` `DefaultOAuth2TokenService.HttpClientName` (`"DefaultOAuth2TokenService"`) and `IOAuth2MtlsHandlerFactory` (`DefaultOAuth2MtlsHandlerFactory`). A host that registers `DefaultOAuth2TokenService` itself calls `AddCoreAIOAuth2TokenService()` instead.

- Token requests never follow redirects, because the form carries the client secret or assertion. A token endpoint that redirects (to `https`, to add a trailing slash) fails and the error log names the target; configure that address as the token endpoint.
- The client credentials and private key JWT grants use the named client. A `SocketsHttpHandler` or `HttpClientHandler` set as its primary handler (also inside a `DelegatingHandler`, before or after registration) is kept with redirects turned off; any other handler is left as it is with a warning logged once.
- The mTLS grant gets a new handler per request from `IOAuth2MtlsHandlerFactory.CreateHandler(X509Certificate2)`, which the service disposes; `ConfigureHttpClientDefaults` does not reach it. Register your own factory to control where mTLS requests connect:

```csharp
using System.Security.Cryptography.X509Certificates;
using CrestApps.Core.AI.Services;

public sealed class GuardedOAuth2MtlsHandlerFactory : IOAuth2MtlsHandlerFactory
{
    public HttpMessageHandler CreateHandler(X509Certificate2 clientCertificate)
    {
        return new SocketsHttpHandler
        {
            AllowAutoRedirect = false,
            UseProxy = false,
            SslOptions =
            {
                ClientCertificates = [clientCertificate],
                LocalCertificateSelectionCallback = (_, _, _, _, _) => clientCertificate,
            },
            ConnectCallback = AddressGuard.ConnectAsync,
        };
    }
}

builder.Services.AddSingleton<IOAuth2MtlsHandlerFactory, GuardedOAuth2MtlsHandlerFactory>();
```

`AddressGuard.ConnectAsync` stands for the host's own callback that resolves the host, refuses addresses it should not reach and opens the socket. `UseProxy = false` matters: through a proxy, `ConnectCallback` only sees the proxy's address. Code that constructs `DefaultOAuth2TokenService` passes an `IOAuth2MtlsHandlerFactory` as the second argument.

## Server

```csharp
using CrestApps.Core.AI.Mcp;
using CrestApps.Core.AI.Mcp.Knowledge;
using CrestApps.Core.AI.Mcp.Models;

builder.Services.AddCrestAppsCore(crestApps => crestApps
    .AddAISuite(ai => ai
        .AddOpenAI()
        .AddMcpServer(mcpServer => mcpServer
            .AddYesSqlStores()           // McpPrompt and McpResource catalogs
            .AddKnowledgeResources())));

builder.Services.Configure<McpServerOptions>(options =>
{
    options.AuthenticationType = McpServerAuthenticationType.ApiKey;
    options.ApiKey = builder.Configuration["Mcp:ServerApiKey"];
    options.Tools = ["crestapps-docs", "calculator"];
    options.Agents = ["researcher"];
});

builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new() { Name = "My MCP Server", Version = "1.0" };
})
.WithHttpTransport(options =>
{
    // The SDK default (Stateless) does not map GET and DELETE /mcp.
    options.SessionMode = HttpServerSessionMode.StatefulForInitializeClients;
})
.WithCrestAppsHandlers();

var app = builder.Build();

app.MapMcp("mcp");
```

- The first `AddMcpServer(...)` is the CrestApps builder (`AddCoreAIMcpServer()` registers `IMcpServerPromptService` and `IMcpServerResourceService`). `builder.Services.AddMcpServer()`, `WithHttpTransport()` and `app.MapMcp(...)` come from the MCP SDK.
- `WithCrestAppsHandlers()` wires list and call handlers for tools, prompts, resources and resource templates.
- The endpoint answers `POST /mcp` for JSON-RPC, `GET /mcp` for a session's server-to-client stream and `DELETE /mcp` to end a session. `HttpServerSessionMode` (`ModelContextProtocol.AspNetCore`) is `StatefulForInitializeClients` (clients using the `initialize` handshake get an `Mcp-Session-Id`; clients on the `2026-07-28` revision or later are served without a session; the sample hosts' default), `Stateful` or `Stateless` (no `GET`/`DELETE`, answered `405`). Sessions live in process memory, so several nodes need session affinity or `Stateless`. The sample hosts read the mode from `CrestApps:AI:McpServer:SessionMode`.
- `McpServerOptions` is read through `IOptionsMonitor`, so hosts that back it with site settings change exposure without a redeploy.
- `McpServerOptions.AuthenticationType` is `OpenId` (default), `ApiKey` or `None` (development only), and `RequireAccessPermission` (default `true`) asks the host to require an access permission for OpenId callers. These are settings, not middleware: the framework does not enforce them on `/mcp`. The sample hosts add a `UseWhen` branch for the endpoint path itself (`/mcp`, with or without a trailing slash, so admin pages under `/Mcp/...` keep the normal sign-in) that reads `IOptionsMonitor<McpServerOptions>`, compares the bearer or `ApiKey` header for `ApiKey` mode, challenges anonymous users for `OpenId`, and checks a role when `RequireAccessPermission` is set. Apply equivalent authentication before exposing the endpoint.

## What a Client May Call

Exposure is opt-in. Nothing is listed or callable until allowed.

| Option | Effect |
|---|---|
| `Tools` | allow-list of tool and tool instance names, case-insensitive, also matched by a tool's aliases; read even when `ExposeAllTools` is on |
| `ExposeAllTools` | every **selectable** tool and tool instance except `Destructive` and `Security` tools and tools that require an approval (`.RequireApproval()`, or `External` without `.RequireApproval(false)`), which are exposed only when `Tools` names them; system and hidden tools are never exposed |
| `Agents` | allow-list of agent profile names |
| `ExposeAllAgents` | every agent profile (`AIProfileType.Agent`) that has a description, including code-defined system agents |

- An MCP client calls a tool directly and cannot approve a call, so a tool that requires an approval and is named in `Tools` runs without one. Name such tools only for clients you trust with them.
- Each tool is listed with the MCP annotations of its kind, every hint set explicitly: `Read` (`readOnlyHint`), `Write`, `Destructive` and `Security` (`destructiveHint` true for the last two), `External` (`openWorldHint`). A tool without a kind has no annotations.
- An agent is listed as one tool named after the agent, described by its description, taking a single `prompt`.
- Agents have their own switch so a host that already exposes tools does not start exposing agents on upgrade.
- An agent's internal tools, data sources and MCP connections are never filtered by `Tools`, and using them does not make them directly callable.
- An agent runs its own tools only when its profile sets `AgentMetadata.AllowToolInvocation = true`. Nested agent delegation stays suppressed. `AgentAvailability` is ignored for MCP.
- An agent's tools that require an approval do not run over MCP; the agent gets a "was not run" result, even when its profile runs them without asking (an MCP client is not a calling profile).
- A name shared with an exposed tool resolves to the tool, and the agent is skipped with a warning.
- The call handler opens an `AIInvocationScope` for each call, so agents run at top-level depth and citation tools register their references.

## Tool Results

`McpToolResultMapper` maps a tool result onto MCP content blocks: a `string` is one text block, an `IMcpToolContentProvider` returns its own `ContentBlock` list, and an `IAIToolContentProvider` (for example `DataSourceRetrievalResult` or `KnowledgeObjectToolResult`) is mapped from its `AIContent` list, so a search that found a figure returns text plus a resource link. In chat completions the same results reach the model as text.

## Custom Resource Types

```csharp
using CrestApps.Core.AI.Mcp;
using CrestApps.Core.AI.Mcp.Models;
using Microsoft.Extensions.Localization;
using ModelContextProtocol.Protocol;

// IProductCatalog is the host's own service.
public sealed class ProductSheetResourceHandler : McpResourceTypeHandlerBase
{
    public const string TypeName = "product-sheet";

    private readonly IProductCatalog _catalog;

    public ProductSheetResourceHandler(IProductCatalog catalog)
        : base(TypeName)
    {
        _catalog = catalog;
    }

    protected override async Task<ReadResourceResult> GetResultAsync(
        McpResource resource,
        IReadOnlyDictionary<string, string> variables,
        CancellationToken cancellationToken)
    {
        if (!variables.TryGetValue("sku", out var sku) || string.IsNullOrWhiteSpace(sku))
        {
            return CreateErrorResult(resource.Resource.Uri, "A product SKU is required.");
        }

        var markdown = await _catalog.GetSheetMarkdownAsync(sku, cancellationToken);

        return new ReadResourceResult
        {
            Contents =
            [
                new TextResourceContents
                {
                    Uri = resource.Resource.Uri,
                    MimeType = "text/markdown",
                    Text = markdown,
                },
            ],
        };
    }
}

builder.Services
    .AddCoreAIMcpServer()
    .AddCoreAIMcpResourceType<ProductSheetResourceHandler>(ProductSheetResourceHandler.TypeName, entry =>
    {
        entry.DisplayName = new LocalizedString("ProductSheet", "Product sheet");
        entry.Description = new LocalizedString("ProductSheet Description", "Reads a product data sheet by SKU.");
        entry.SupportedVariables = [new McpResourceVariable("sku")];
    });
```

- `AddCoreAIMcpResourceType<THandler>(type, configure)` adds an `McpResourceTypeEntry` to `McpOptions`, registers the handler scoped, as `IMcpResourceTypeHandler`, and keyed by `type`. Some docs call it `AddMcpResourceType`; that method does not exist.
- A stored `McpResource` with `Source = "product-sheet"` and a URI template such as `product-sheet://catalog/{sku}` is published as a resource template; a fixed URI is published as a resource. `McpResourceUri.TryMatch` extracts the variables, and the last variable may span path segments.
- Use `SanitizePath(...)` from the base class for path variables, and `IMcpResourceHandler.Exporting` to strip secrets from exported resources.
- `AddKnowledgeResources()` (`CrestApps.Core.AI.Mcp.Knowledge`, type `datasource-figure`) publishes `crestapps://datasource/{dataSourceId}/figure/{figureId}` and serves only figures and charts that belong to that data source.

## Upgrading Within 2.0 Previews

- `ExposeAllTools` leaves out `Destructive` and `Security` tools and tools that require an approval; name them in `Tools` to expose them. Hosts that set no kinds and call `.RequireApproval()` on no tool see no change.
- ModelContextProtocol 2.x defaults the Streamable HTTP transport to `Stateless`, which answers `GET` and `DELETE /mcp` with `405`; set `HttpServerTransportOptions.SessionMode`.
- OAuth2 token requests no longer follow redirects; mTLS requests use `IOAuth2MtlsHandlerFactory`.

## Upgrading from 1.x

- Add `Agents` or `ExposeAllAgents` to expose agents; existing `Tools` and `ExposeAllTools` settings never expose agents.
- Tool results are no longer flattened to text over MCP. Implement `IAIToolContentProvider` or `IMcpToolContentProvider` on rich results.
- `CrestApps.Core.AI.Mcp.Ftp` and `CrestApps.Core.AI.Mcp.Sftp` are replaced by `CrestApps.Core.AI.Ftp` and `CrestApps.Core.AI.Sftp`; see `crestapps-core-mcp-file-resources`.
- The pinned MCP SDK moved from 2.0.0 to 2.4.0.
