---
name: orchardcore-admin
description: Guidance for the Orchard Core admin panel, including admin controllers and routes, admin menu registration with AdminNavigationProvider, ocat editor forms grouped in cards, admin pages rendering Model.Editor, the UI text casing standard, TheAdmin layout and menu colors, admin branding, the Navbar shape, the Ctrl+K quick navigation palette and QuickNavigationSource, AdminSettings such as MenuBehavior, ShowBreadcrumb, DisplayQuickNavigation, DisplayTitlesInTopbar and ActionsLayout, the AdminDashboard shape, settings pages, and admin filters and zones. Use this skill when requests mention the Orchard Core admin panel, TheAdmin, admin controllers, admin menu registration, an icon on an admin menu item, the AdminSettings recipe step, quick navigation, navigation menu behavior, the admin URL prefix, UI text casing. Strong matches include OrchardCore.Admin, AdminSettings, AdminPermissions, AdminOptions, AdminAttribute, SiteDisplayDriver, IDisplayManager.
license: Apache-2.0
metadata:
  author: CrestApps Team
  version: "1.0"
---

# Orchard Core Admin Panel

The Orchard Core admin panel is the back-office interface for content management and site configuration. It is rendered by the **TheAdmin** theme for every request routed through the admin pipeline (`[Admin]` attribute). Related skills cover the details of specific admin areas:

- `orchardcore-admin-edit-views` for editor views and forms built with the `ocat-*` classes.
- `orchardcore-admin-lists` for admin index (list) pages rendered with the `AdminList` shape.
- `orchardcore-breadcrumbs` for the `<breadcrumb>` page title trail.
- `orchardcore-admin-menu` for the admin-configurable `OrchardCore.AdminMenu` node tree.
- `orchardcore-admin-dashboard` for `DashboardWidget` content.
- `orchardcore-admin-schemes` for the TheAdmin redesign, admin schemes (colors, fonts, density, content width, horizontal forms), the `--ta-*` tokens, and `TheOldAdmin`.

## UI Text Casing

Every label, button, title and message in the admin follows the Orchard Core UI text standard. Apply it to every `S["..."]`, `T["..."]`, `H["..."]`, `LocalizationSource.Create(...)`, Razor or Liquid string you add.

| Use Title Case for | Use sentence case for |
|---|---|
| Admin menu items | Buttons and submit actions (**Save**, **Add widget**) |
| Breadcrumb items | Links and dropdown actions (**Edit nodes**) |
| Page titles and headings, including modal and dialog titles | Field, checkbox and radio labels (**Display name**) |
| Names acting as titles: workflow activities and events, deployment steps | Select options, tab names and card titles (**Sender**) |
| | Table column headers (**Content item ID**) |
| | Tooltips, placeholders, hints, descriptions, messages, validation errors |
| | Permission descriptions (**Manage admin settings**) |

- Title Case capitalizes every word except *a, an, the, and, but, or, nor, as, at, by, for, from, in, of, on, to, with, vs* (unless first or last), and both halves of a hyphenated word (`Two-Factor Authentication`). Sentence case capitalizes only the first word, proper nouns, product names and acronyms.
- Acronyms and product names keep their casing in both: `URL`, `API`, `HTML`, `JSON`, `SQL`, `HTTP`, `ID`, `SMS`, `OpenID Connect`, `JavaScript`, `GitHub`, `Elasticsearch`, `Liquid`, `Orchard Core`. Write **API key**, **Link URL**, **Client ID**, never *Api key* or *Client Id*.
- Whole sentences (hints, descriptions, messages) end with a period; labels, buttons, menu items and titles don't. Placeholders (`{0}`) keep their position: `Edit Content Type - {0}`.
- A menu item, its breadcrumb and its page title use the same words. When the same words appear in two places, each follows its own rule: the **Content Types** menu item, the **Content types** field label.

| Place | Don't | Do |
|---|---|---|
| Admin menu item | `Remote clients` | `Remote Clients` |
| Breadcrumb | `Create a new scope` | `Create a New Scope` |
| Page heading | `Change password` | `Change Password` |
| Button | `Add Widget` | `Add widget` |
| Link | `Edit Nodes` | `Edit nodes` |
| Field label | `Display All Content Types` | `Display all content types` |
| Select option | `Checkbox List` | `Checkbox list` |
| Column header | `Content Item Id` | `Content item ID` |
| Permission | `Manage Media Profiles` | `Manage media profiles` |
| Workflow activity | `Create content task` | `Create Content Task` |

Regenerate the `.pot` files after changing strings in Orchard Core itself (`dotnet build OrchardCore.slnx -p:UpdateLocalizationCatalogs=true`).

## TheAdmin Theme

Orchard Core 4.0 redesigned TheAdmin: its look comes from an admin scheme, page titles show in the top bar by default, and the previous look ships as `TheOldAdmin`. See `orchardcore-admin-schemes`.

### Layout Zones

| Zone | Purpose |
|---|---|
| `HeadMeta` | Extra `<meta>`/`<link>` tags in `<head>` |
| `Title` | Page title; holds the `<breadcrumb>` tag helper |
| `Breadcrumbs` | Rendered right above `Title`; TheAdmin moves visible trails here |
| `Navigation` | Admin sidebar menu |
| `Header` | Top of the content area |
| `Messages` | Notifications and alerts |
| `Content` | Main body (the view itself) |
| `Footer` | Bottom of the layout |

```html
<zone Name="Messages">
    <div class="alert alert-info">@T["Remember to publish your changes."]</div>
</zone>
```

### Admin Menu Layout (4.0)

- First-level items holding children render as **groups** (a muted caption above their items). An item that links to a page and has children renders its label as a link plus a separate `button.nav-toggle`.
- Below the `md` breakpoint the menu is an off-canvas drawer toggled by `button.ta-sidebar-toggler` and closed by `div.ta-sidebar-backdrop`, <kbd>Esc</kbd>, or opening an item. The compact rail only applies from `md` up, where groups open as flyouts.
- The section holding the current page always opens. **Navigation menu behavior** (`AdminSettings.MenuBehavior`) decides the rest: `Focused` (default) opens only the current section and closes siblings; `Persistent` restores what each user left open, remembered per user in the browser.
- Markup changes for overrides of `Navigation-admin.cshtml`, `NavigationItem-admin.cshtml`, or `NavigationItemLink-admin.cshtml`: the selected `li` also has `current` (`active` marks it and its ancestors), group `ul` elements carry `nav-group-items` with an `id` of `m{hash}`, first-level `li` elements carry `nav-group`, no `ul` renders with `show` and toggles render `aria-expanded="false"` (the script applies state), `figcaption` carries `nav-item-row`, and the filter input is wrapped in `div.nav-filter`.
- The admin menu checks each permission/resource once and drops the children of an unauthorized item together with it.
- The menu runs the whole height of the window with the branding at its top (`div.ta-sidebar-brand`); the top bar repeats it (`div.ta-topbar-brand`) only when the menu is a drawer, and the top bar no longer overflows on small screens. The current page is a filled pill in the scheme's primary color.

### Menu Colors

Colors come from the admin scheme (**Design → Themes**, **Schemes** on TheAdmin's card, or the `AdminSchemes` recipe step); see `orchardcore-admin-schemes`. The `--oc-admin-*` menu properties still exist but read the scheme's `--ta-menu-*` tokens, and the dark mode no longer redefines them, so a site that redefined them keeps its colors. `--oc-selected-indicator-color` is `transparent`. Labels wrap instead of truncating, and animations are disabled under `prefers-reduced-motion`.

### Scripts and Styles

- TheAdmin no longer includes `bootstrap-select` styles. Pages that use `bootstrap-select` must require them: `<style asp-name="bootstrap-select" at="Head"></style>`.
- Admin scripts no longer depend on jQuery or jQuery UI, and admin Vue apps use Vue 3. Front-end jQuery resources are still registered; require them explicitly (`<script asp-name="jQuery" at="Foot"></script>`) if your admin view still needs them. AJAX-injected field and part editors are ES modules.

### Admin Editor Forms (`ocat-*`)

Admin editor views lay out their rows with the static `ocat-` (Orchard Core Admin Theme) classes (`ocat-wrapper`, `ocat-label`, `ocat-label-required`, `ocat-end`, `ocat-end-offset`, `ocat-start`, `ocat-limited-wrapper`, `ocat-limited`), so an admin theme can restyle every form, for example as a horizontal layout, by overriding those classes in CSS. Use them only in admin views, never in front-end views:

```cshtml
<div class="ocat-wrapper" asp-validation-class-for="Title">
    <label asp-for="Title" class="ocat-label">@T["Title"]</label>
    <div class="ocat-end">
        <input asp-for="Title" class="form-control" />
        <span asp-validation-for="Title"></span>
        <span class="hint">@T["Hint text."]</span>
    </div>
</div>
```

Content field hints render through the `Hint_Admin` shape (TheAdmin's `Hint.Admin.cshtml`), which a custom admin theme can override. TheAdmin has a built-in horizontal layout, enabled per scheme with **Horizontal form layout**; check new views in both layouts.

Every admin form groups its fields in **cards**, and every card comes from placement: editor shapes declare their card in their location (`.Location(l => l.Zone("Content", "1").Card(S["Server"], "10"))`), placement files move them (`"place": "Content:5%Server;10"`), and views never write card markup. Content item editors are not grouped in cards. See `orchardcore-admin-edit-views` for the full class catalog, cards, `Model.Editor` pages, validation, hints, part and field wrapper classes and complete editor examples, and `orchardcore-admin-lists` for admin index (list) pages.

## Admin Controllers

Apply `[Admin]` to a controller or action to render it in the admin theme and require admin access. Its optional route template and route name work like `[Route]`, with the admin prefix prepended; the name can contain `{area}`, `{controller}`, and `{action}`. An action-level attribute takes precedence.

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Localization;
using OrchardCore.Admin;
using OrchardCore.DisplayManagement.Notify;

[Admin("Person/{action}/{id?}", "Person{action}")]
public sealed class PersonController : Controller
{
    private readonly INotifier _notifier;
    private readonly IHtmlLocalizer H;

    public PersonController(INotifier notifier, IHtmlLocalizer<PersonController> htmlLocalizer)
    {
        _notifier = notifier;
        H = htmlLocalizer;
    }

    [Admin("Person", "Person")]
    public IActionResult Index() => View();

    public IActionResult Edit(string id) => View();

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Update()
    {
        await _notifier.SuccessAsync(H["Settings updated."]);

        return RedirectToAction(nameof(Index));
    }
}
```

With the default prefix, `Index` is `~/Admin/Person` (route `Person`) and `Edit` is `~/Admin/Person/{id}` (route `PersonEdit`). Use `AdminAttribute.IsApplied(httpContext)` to detect admin requests in filters and services.

### Admin URL Prefix

```json
{
  "OrchardCore": {
    "Admin": {
      "AdminUrlPrefix": "Backoffice"
    }
  }
}
```

Read it through `IOptions<AdminOptions>` (`AdminUrlPrefix`). The legacy `OrchardCore_Admin` section still binds but is deprecated.

### Admin Route URL Generation

Prefer tag helpers in views, and `LinkGenerator` with the current `HttpContext` in code, so tenant and admin prefixes are preserved:

```cshtml
<a asp-action="Index" asp-controller="Settings" asp-area="MyModule">@T["Open settings"]</a>
```

```csharp
using Microsoft.AspNetCore.Routing;

public sealed class AdminUrlService
{
    private readonly LinkGenerator _linkGenerator;

    public AdminUrlService(LinkGenerator linkGenerator)
    {
        _linkGenerator = linkGenerator;
    }

    public string GetSettingsUrl(HttpContext httpContext)
        => _linkGenerator.GetPathByAction(httpContext, action: "Index", controller: "Settings", values: new { area = "MyModule" });
}
```

Do not use `@Url.Content("~/...")` for application links.

## Admin Views

Admin views declare their title with the `<breadcrumb>` tag helper (add `@addTagHelper *, OrchardCore.Navigation.Core` to `_ViewImports.cshtml`). It renders the trail, the `<h1>` (in the top bar by default), and the browser title segment, so do not add a separate heading.

An admin page with a form renders an editor built by the display drivers of its view model, so its fields are grouped in cards and other modules can add fields and cards:

```cshtml
@model PersonEditViewModel

<zone Name="Title">
    <breadcrumb name="PersonEdit" title="@T["Edit Person"]">
        <breadcrumb-item id="People" action="Index" controller="Person" area="MyModule">@T["People"]</breadcrumb-item>
    </breadcrumb>
</zone>

<div asp-validation-summary="ModelOnly"></div>
<form asp-action="Edit" method="post" class="no-multisubmit">
    @await DisplayAsync(Model.Editor)

    <div class="action-bar-bottom">
        <a asp-action="Index" class="btn btn-secondary cancel" role="button">@T["Cancel"]</a>
        <button type="submit" class="btn btn-primary save">@T["Save"]</button>
    </div>
</form>
```

The controller builds `Model.Editor` (a `[BindNever] IShape` property) with `IDisplayManager<PersonEditViewModel>.BuildEditorAsync(model, _updateModelAccessor.ModelUpdater, isNew)` and, on post, `UpdateEditorAsync` before checking `ModelState`. A `PersonEditViewModel.Edit.cshtml` template renders `@await DisplayAsync(Model.Content)`, and a `DisplayDriver<PersonEditViewModel>` places each editor shape in a card. The full pattern is in `orchardcore-admin-edit-views`; list pages render their items with `<admin-list>` (see `orchardcore-admin-lists`).

## Admin Menu Registration

Inherit from `AdminNavigationProvider` (a `NamedNavigationProvider` scoped to the `admin` menu) and register it with `AddNavigationProvider<T>()`:

```csharp
using Microsoft.Extensions.Localization;
using OrchardCore.Navigation;

internal sealed class AdminMenu : AdminNavigationProvider
{
    private readonly IStringLocalizer S;

    public AdminMenu(IStringLocalizer<AdminMenu> localizer)
    {
        S = localizer;
    }

    protected override ValueTask BuildAsync(NavigationBuilder builder)
    {
        builder
            .Add(S["Content"], NavigationConstants.AdminMenuContentPosition, content => content
                .Add(S["Taxonomies"], S["Taxonomies"].PrefixPosition(), taxonomies => taxonomies
                    .Permission(MyModulePermissions.ManageTaxonomies)
                    .Action("Index", "Admin", "MyModule")
                    .LocalNav()
                )
            )
            .Add(S["Settings"], settings => settings
                .Add(S["My Module"], S["My Module"].PrefixPosition(), entry => entry
                    .Id("mymodule")
                    .Action("Index", "Admin", new { area = "OrchardCore.Settings", groupId = "mymodule" })
                    .Permission(MyModulePermissions.ManageMyModuleSettings)
                    .LocalNav()
                )
            );

        return ValueTask.CompletedTask;
    }
}
```

```csharp
services.AddNavigationProvider<AdminMenu>();
```

- Standard top-level groups are **Content**, **Design**, **Search**, **Settings**, **Tools**, and **Access Control**. Positions that remain in `NavigationConstants` are `AdminMenuContentPosition`, `AdminMenuDesignPosition`, `AdminMenuSearchPosition`, and `AdminMenuAccessControlPosition`. Settings pages go under **Settings** (often in a sub-group such as **Communication**), utilities under **Tools**.
- `PrefixPosition()` sorts items alphabetically by their localized text. Nest `Add` calls for sub-groups.
- `Permission(...)` hides an item from users who lack it (chain several for "any of"); hiding a parent also hides its children. Use `.Resource(...)` for resource-based checks.
- Use `INavigationProvider` directly only for providers that contribute to several named menus.

### Adding an Icon to an Admin Menu Item

Do not put Font Awesome classes on items with `AddClass(...)`. Give the item an id and add `Views/NavigationItemText-{id}.Id.cshtml`:

```csharp
builder.Add(S["Sports"], sports => sports
    .Id("sports")
    .Add(S["Calendar"], calendar => calendar
        .Action("Index", "Admin", "MyModule")
        .LocalNav()
    )
);
```

```cshtml
<span class="icon">
    <i class="fa-regular fa-futbol" aria-hidden="true"></i>
</span>
<span class="title">@Model.Text</span>
```

## Quick Navigation (Ctrl+K)

`OrchardCore.Admin` provides a quick navigation palette opened with <kbd>Ctrl</kbd>+<kbd>K</kbd> (<kbd>Cmd</kbd>+<kbd>K</kbd> on macOS) or the navbar magnifier. It filters the admin menu items the user can access (case- and accent-insensitive, including parent names shown as a breadcrumb). It is enabled by default; turn it off with **Enable quick navigation** in **Settings → Admin** or `AdminSettings.DisplayQuickNavigation`.

- The palette loads a fresh, localized, permission-filtered JSON index from the `AdminQuickNavigationIndex` route (`~/Admin/QuickNavigation/Index`, requires `AccessAdminPanel`, `404` when disabled) on every open, with `Cache-Control: no-store`. Entries have `source`, `id`, `title`, `path`, `href`, and `target`.
- Admin themes that render the `Navbar` shape with the `DetailAdmin` display type inherit the palette (`QuickNavigationNavbarItem` shape plus `admin-quick-navigation` script and style). Restyle it after that stylesheet: `<style asp-name="my-admin-theme" asp-src="~/MyAdminTheme/Styles/theme.css" depends-on="admin-quick-navigation" at="Head"></style>`.
- Enable **Content Quick Navigation** (`OrchardCore.Contents.QuickNavigation`) to add edit links for the most recently updated content items the user can edit; `ContentQuickNavigationSettings.MaxItems` (default `50`) is configurable in the Admin settings.

### Adding a Source

Derive from `QuickNavigationSource` (`OrchardCore.Admin.QuickNavigation` in `OrchardCore.Admin.Abstractions`) in an opt-in feature that depends on `OrchardCore.Admin`:

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Routing;
using Microsoft.Extensions.Localization;
using OrchardCore.Admin.QuickNavigation;

public sealed class ReportNavigationSource : QuickNavigationSource
{
    private readonly IHttpContextAccessor _httpContextAccessor;
    private readonly IAuthorizationService _authorizationService;
    private readonly LinkGenerator _linkGenerator;
    private readonly IReportStore _reportStore;
    private readonly IStringLocalizer S;

    public ReportNavigationSource(
        IHttpContextAccessor httpContextAccessor,
        IAuthorizationService authorizationService,
        LinkGenerator linkGenerator,
        IReportStore reportStore,
        IStringLocalizer<ReportNavigationSource> localizer)
    {
        _httpContextAccessor = httpContextAccessor;
        _authorizationService = authorizationService;
        _linkGenerator = linkGenerator;
        _reportStore = reportStore;
        S = localizer;
    }

    public override string Name => "Reports";

    public override async ValueTask<IEnumerable<string>> GetEntryIdsAsync()
        => await _reportStore.GetRecentIdsAsync(20);

    public override async ValueTask<QuickNavigationResult> DisplayAsync(string entryId)
    {
        var httpContext = _httpContextAccessor.HttpContext;
        var report = await _reportStore.GetAsync(entryId);

        if (report is null || !await _authorizationService.AuthorizeAsync(httpContext.User, ReportPermissions.ViewReports, report))
        {
            return null;
        }

        return new QuickNavigationResult
        {
            Title = report.Name,
            Path = [S["Reports"].Value],
            Href = _linkGenerator.GetPathByAction(httpContext, "View", "Report", new { area = "My.Reports", id = report.Id }),
        };
    }
}
```

```csharp
[Feature("My.Reports.QuickNavigation")]
public sealed class QuickNavigationStartup : StartupBase
{
    public override void ConfigureServices(IServiceCollection services)
    {
        services.AddScoped<QuickNavigationSource, ReportNavigationSource>();
    }
}
```

- `Name` must be unique, stable, and culture-independent. `Source` and `Id` of the result are assigned by the endpoint; return `null` for missing or unauthorized entries.
- For expensive sources, keep identifiers (never localized labels or pre-authorized results) in the tenant-singleton, in-memory `IQuickNavigationIndex` from a background task or event handler: `index.Replace("Reports", ids)` atomically replaces that source's partition (an empty collection clears it). It is not persisted or distributed, so repopulate it after restarts and on every server.
- Always authorize again and generate links from the current request in `DisplayAsync`.

## Navbar Shape

The `Navbar` shape is rendered with `DetailAdmin` on the admin and `Detail` on the front end. Add items with a display driver:

```csharp
using OrchardCore.Admin.Models;
using OrchardCore.DisplayManagement.Handlers;
using OrchardCore.DisplayManagement.Views;

public sealed class HelpNavbarDisplayDriver : DisplayDriver<Navbar>
{
    public override IDisplayResult Display(Navbar model, BuildDisplayContext context)
    {
        return View("HelpNavbarItem", model)
            .Location(OrchardCoreConstants.DisplayType.DetailAdmin, "Content:25");
    }
}
```

Register it with `services.AddDisplayDriver<Navbar, HelpNavbarDisplayDriver>()`.

## Admin Branding

Override the `AdminBranding` shape (from a custom admin theme or with Admin Templates) to change the logo, site name, and favicon. TheAdmin renders it once and writes it both at the top of the menu and in the top bar, so don't put `id` attributes on its elements:

```cshtml
<zone Name="HeadMeta">
    <link asp-src="~/media/favicon.ico" type="image/x-icon" rel="shortcut icon" />
</zone>
<a class="ta-navbar-brand" asp-route-area="OrchardCore.Admin" asp-controller="Admin" asp-action="Index">
    <div class="d-flex align-items-center">
        <img src="~/media/logo.png" alt="@Site.SiteName" class="pe-2" />
        <span>@Site.SiteName</span>
    </div>
</a>
```

## Admin Home Page Content

Without `OrchardCore.AdminDashboard`, `/admin` renders the `AdminDashboard` shape, which displays an `AdminDashboardContent` child shape. Features add positioned content with a shape table provider:

```csharp
using OrchardCore.DisplayManagement.Descriptors;
using OrchardCore.DisplayManagement.Views;

public sealed class AdminDashboardShapeTableProvider : ShapeTableProvider
{
    public override ValueTask DiscoverAsync(ShapeTableBuilder builder)
    {
        builder.Describe("AdminDashboardContent")
            .OnDisplaying(async displaying =>
            {
                await displaying.Shape.AddAsync(new ShapeViewModel("MyAdminDashboardContent"), "10");
            });

        return ValueTask.CompletedTask;
    }
}
```

Register it with `services.AddShapeTableProvider<AdminDashboardShapeTableProvider>()` and add a `MyAdminDashboardContent.cshtml` template. The built-in cards use this markup since the TheAdmin redesign (TheAdmin styles the `dashboard-card-icon` tile; TheOldAdmin falls back to Bootstrap styles):

```cshtml
<div class="col-md-6 col-xxl-3 mb-3">
    <div class="card h-100">
        <div class="card-body d-flex flex-column">
            <div class="d-flex align-items-center gap-3 mb-3">
                <div class="dashboard-card-icon"><i class="fa-solid fa-chart-line" aria-hidden="true"></i></div>
                <h5 class="card-title fs-6 mb-0">@T["View reports"]</h5>
            </div>
            <p class="card-text text-body-secondary">@T["See how your content performs."]</p>
            <a asp-action="Index" asp-controller="Report" asp-route-area="My.Reports" class="btn btn-sm btn-primary mt-auto align-self-start">@T["Go to reports"]</a>
        </div>
    </div>
</div>
```

## Admin Settings Pages

Store settings on the site and edit them with a `SiteDisplayDriver<T>`:

```csharp
public sealed class NotificationSettings
{
    public bool EnableEmailNotifications { get; set; }

    public string DefaultRecipient { get; set; }
}
```

```csharp
using Microsoft.Extensions.Localization;
using OrchardCore.DisplayManagement.Entities;
using OrchardCore.DisplayManagement.Handlers;
using OrchardCore.DisplayManagement.Views;
using OrchardCore.Settings;

public sealed class NotificationSettingsDisplayDriver : SiteDisplayDriver<NotificationSettings>
{
    public const string GroupId = "notifications";

    internal readonly IStringLocalizer S;

    public NotificationSettingsDisplayDriver(IStringLocalizer<NotificationSettingsDisplayDriver> stringLocalizer)
    {
        S = stringLocalizer;
    }

    protected override string SettingsGroupId => GroupId;

    public override IDisplayResult Edit(ISite site, NotificationSettings settings, BuildEditorContext context)
    {
        return Initialize<NotificationSettingsViewModel>("NotificationSettings_Edit", model =>
        {
            model.EnableEmailNotifications = settings.EnableEmailNotifications;
            model.DefaultRecipient = settings.DefaultRecipient;
        }).Location(l => l.Zone("Content", "5").Card(S["Email notifications"], "10"))
          .OnGroup(SettingsGroupId);
    }

    public override async Task<IDisplayResult> UpdateAsync(ISite site, NotificationSettings settings, UpdateEditorContext context)
    {
        var model = new NotificationSettingsViewModel();
        await context.Updater.TryUpdateModelAsync(model, Prefix);

        settings.EnableEmailNotifications = model.EnableEmailNotifications;
        settings.DefaultRecipient = model.DefaultRecipient;

        return Edit(site, settings, context);
    }
}

public class NotificationSettingsViewModel
{
    public bool EnableEmailNotifications { get; set; }

    public string DefaultRecipient { get; set; }
}
```

```csharp
services.AddSiteDisplayDriver<NotificationSettingsDisplayDriver>();
```

Link it from the **Settings** group with `.Action("Index", "Admin", new { area = "OrchardCore.Settings", groupId = NotificationSettingsDisplayDriver.GroupId })`. When options are populated from these settings, consume them through `IOptionsMonitor<T>.CurrentValue` and refresh them with `IOptionsChangeTokenSource<T>` plus `IOptionsUpdateNotifier` (see `orchardcore-site-settings`).

## Admin Settings Reference

**Settings → Admin** requires `AdminPermissions.ManageAdminSettings`; the admin itself requires `AdminPermissions.AccessAdminPanel`. Its fields are in three cards: **Appearance** (**Enable theme toggler**, **Display titles in top bar**, **Actions layout**), **Navigation** (**Enable admin menu filter**, **Enable quick navigation**, **Display new menu**, **Show breadcrumb**, **Navigation menu behavior**) and **Lists** (**List layout**, **Let users choose the layout of a list**). The shapes are `AdminSettings_Edit`, `AdminSettings_Edit__Navigation` and `AdminSettings_Edit__Lists`.

```json
{
  "steps": [
    {
      "name": "settings",
      "AdminSettings": {
        "DisplayThemeToggler": true,
        "DisplayMenuFilter": true,
        "DisplayQuickNavigation": true,
        "DisplayNewMenu": true,
        "DisplayTitlesInTopbar": true,
        "ShowBreadcrumb": true,
        "MenuBehavior": "Persistent",
        "ListLayout": "Grid",
        "ActionsLayout": "Menu",
        "AllowUserListLayoutSelection": true
      },
      "ContentQuickNavigationSettings": {
        "MaxItems": 25
      }
    }
  ]
}
```

| Property | Default | Description |
|---|---|---|
| `DisplayThemeToggler` | `true` | Theme menu of the top bar (light/dark mode and, in TheAdmin, the scheme picker). |
| `DisplayMenuFilter` | `false` | Filter input above the admin menu. |
| `DisplayQuickNavigation` | `true` | Ctrl+K quick navigation palette. |
| `DisplayNewMenu` | `false` | "New" content menu in the admin navigation. |
| `DisplayTitlesInTopbar` | `true` | Page titles in the top bar instead of above the content (default changed to `true` in 4.0). |
| `ShowBreadcrumb` | `true` | Admin breadcrumb trails (see `orchardcore-breadcrumbs`). |
| `MenuBehavior` | `Focused` | `Focused` or `Persistent` menu sections. |
| `ListLayout` | `null` | `List` or `Grid`; `null` uses `AdminListOptions.DefaultLayout` (see `orchardcore-admin-lists`). |
| `ActionsLayout` | `null` | **Appearance** card. `Buttons` or `Menu` for admin list row actions and the secondary actions of the edit page action bar; `null` uses `AdminListOptions.DefaultActionsLayout`. Named `ListActionsLayout` in 4.0 previews; a value saved under the old name is not migrated. |
| `AllowUserListLayoutSelection` | `true` | Per-user List/Grid selector on every list (on by default; turn it off to force the site layout everywhere). |

## Admin Filters

Run logic for every admin page with an MVC result filter guarded by `AdminAttribute.IsApplied`:

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Filters;
using OrchardCore.Admin;
using OrchardCore.DisplayManagement;
using OrchardCore.DisplayManagement.Layout;

public sealed class AdminBannerFilter : IAsyncResultFilter
{
    private readonly ILayoutAccessor _layoutAccessor;
    private readonly IShapeFactory _shapeFactory;

    public AdminBannerFilter(ILayoutAccessor layoutAccessor, IShapeFactory shapeFactory)
    {
        _layoutAccessor = layoutAccessor;
        _shapeFactory = shapeFactory;
    }

    public async Task OnResultExecutionAsync(ResultExecutingContext context, ResultExecutionDelegate next)
    {
        if (context.Result is ViewResult && AdminAttribute.IsApplied(context.HttpContext))
        {
            var layout = await _layoutAccessor.GetLayoutAsync();
            await layout.Zones["Messages"].AddAsync(await _shapeFactory.CreateAsync("AdminBanner"), "0");
        }

        await next();
    }
}
```

```csharp
services.Configure<MvcOptions>(options => options.Filters.Add<AdminBannerFilter>());
```

The same pattern can require an admin stylesheet defined in a resource manifest (`_resourceManager.RequireStyle("MyModule.AdminStyles")`).

## Upgrading from 3.x

- Remove `AppContext.SetSwitch("LegacyAdminMenuNavigation", true)`; the legacy admin menu layout is gone. `NavigationHelper.UseLegacyFormat()`, `NavigationConstants.AdminMenuSecurityPosition`, `AdminMenuAuditTrailPosition`, `AdminMenuWorkflowsPosition`, and `AdminMenuConfigurationPosition` were removed; use the **Settings**, **Tools**, and **Access Control** groups.
- `OrchardCore.Admin.PermissionsAdminSettings.ManageAdminSettings` was removed; use `OrchardCore.Admin.AdminPermissions.ManageAdminSettings`.
- Replace `<zone Name="Title"><h1>@RenderTitleSegments(...)</h1></zone>` with the `<breadcrumb>` tag helper.
- Re-check overrides of the admin menu templates and custom menu CSS against the new markup and color variables; require `bootstrap-select` styles explicitly.
- Overridden list views must render `<admin-list>` (see `orchardcore-admin-lists`).
- Use `OrchardCore:Admin` instead of `OrchardCore_Admin` in configuration.
- Admin edit pages put their submit buttons in a bottom action bar: replace button rows (and top `position-sticky action-bar` cards) in custom edit views with `<div class="action-bar-bottom">` and mark secondary actions with `action-bar-secondary`. Order them **Cancel** first, secondary actions next, the `btn-primary` main action last; modal footers and `confirmDialog()` put **Cancel** before **OK** (see `orchardcore-admin-edit-views`).
- The content editor action shapes moved: `ContentPreview_Button` `Actions:5`, `Content_DeleteButton` `Actions:10`, **Archive later** `Actions:20.5`, **Publish later** `Actions:25`, `Content_UserTaskButton` `Actions:28`, `Content_PublishButton` `Actions:40`. Re-check placement rules that position shapes next to them.
- TheAdmin was redesigned with admin schemes. Custom admin themes and overrides of `Layout.cshtml`, `Layout-Login.cshtml`, `Layout-TwoFactor.cshtml` or `AdminBranding` must be compared with the new templates, or the site can switch to `TheOldAdmin` (see `orchardcore-admin-schemes`).
- Admin forms group their fields in cards declared in placement; overrides of split editor shapes (for example `Settings_Edit__Site`, `Settings_Edit__TimeZone`, `Settings_Edit__Pagination` instead of the general settings shape) and of admin page views that now render `Model.Editor` must be updated (see `orchardcore-admin-edit-views`).
- The **Actions layout** setting moved to the **Appearance** card of **Settings → Admin**.
- UI strings follow the casing standard above; tests and selectors that match on button or label text must use the new casing (for example **Save draft**, **Add widget**).
- Admin menu items render an extra `oc-navigation-{navigationName}-{parents}-{label}` class built from the untranslated labels (for example `oc-navigation-admin-content-content_items`); use it as a culture-independent hook in CSS or UI tests (see `orchardcore-navigation`).

For practical end-to-end examples, see `references/admin-examples.md`.
