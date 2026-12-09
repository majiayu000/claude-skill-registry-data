---
name: spark-demo-showcase
description: Create the documentation page of a component in the demo app (new architecture with ComponentShowcaseView), or migrate the current demo of a component (ComponentViewable / XXXConfiguration) to this new architecture.
---

# Demo Showcase Skill

## Overview

The new demo architecture displays one **documentation page** per component:
- a playground component (configurable from a configuration sheet),
- one section per property, showing all its values side by side with the matching code,
- links (Figma, DocC), appearance and dynamic type tools.

**Reference implementation: `Demo/Sources/Core/Scene/Components/Components/Avatar`**. Always read all its files before starting, and copy their structure, naming, MARKs and comments.

Common code (do not duplicate it, reuse it): `Demo/Sources/Core/Scene/Components/Common/SwiftUI`
- `Model/ComponentShowcaseModel.swift`: the base `@Observable` model (theme, enabled, accessibility, size) with `copy(from:)`, `copy()` and `with(_:_:)`.
- `Protocol/ComponentShowcaseCodeBuilder.swift` and `ComponentShowcaseCodeModifier.swift`: build the code displayed for a model.
- `View/ComponentShowcaseView.swift`: the page.
- `View/ComponentShowcasePropertyView.swift`: one property section.
- `View/ComponentShowcaseConfigurationView.swift`: the configuration sheet (pinned component + form).
- Configuration items: `Common/Configuration/View/Item` (`EnumConfigurationItemView`, `OptionalEnumConfigurationItemView`, `ToggleConfigurationItemView`, `TextFieldConfigurationItemView`, `SliderConfigurationItemView`, `StepperConfigurationItemView`, ...).

## Component Selection

- If the skill is invoked with a parameter (e.g. `/spark-demo-showcase button`), use it as the component name and check that `Modules/Components/{Name}` exists.
- Otherwise, list the folders in `Demo/Sources/Core/Scene/Components/Components/` and use AskUserQuestion to let the user select ONE component.

Then detect the mode:
- **Migration**: `Demo/Sources/Core/Scene/Components/Components/{Name}/` exists with `UIKit/Configuration` / `UIKit/Integration` (`XXXConfiguration`, `XXXConfigurationView`, `XXXComponentView` typealias of `ComponentViewable`).
- **Creation**: no demo exists for the component.

## Analysis (before writing any code)

1. Read the public SwiftUI API of the component in `Modules/Components/{Name}/Sources/Core`:
   - every public `init` of the `SparkXXX` views (all the combinations: content, action, optional subviews...),
   - every public modifier (`.sparkXXX...` in `View/` and `Environment/`),
   - the public enums (`Enum/`) and their `allCases` / `default`.
2. In migration mode, read `{Name}/Configuration/*` and `{Name}/Integration/*`: they list the properties already configurable, the demo enums (`{Name}/Enum`) and the mock extensions (`{Name}/Extension`) to reuse.
3. Group the properties into a few categories (e.g. content, style, corner, badge...) for the property sections.

## Files to create

In `Demo/Sources/Core/Scene/Components/Components/{Name}/SwiftUI/` (or directly in `{Name}/` for a SwiftUI-only component, see *Integration*) with two subfolders: `View/` (`{Name}ShowcaseView`, `{Name}ShowcaseComponentView`, `{Name}ShowcaseConfigurationView`) and `Data/` (`{Name}ShowcaseModel`, `{Name}ShowcaseCode`, `{Name}DocumentationLinks` and the other documentation enums) (header: `Created by robin.lemaire on DD/MM/YYYY` with today's date and the current year for new files only):

| File | Content |
|---|---|
| `{Name}ShowcaseModel.swift` | `@Observable final class {Name}ShowcaseModel: ComponentShowcaseModel` with one `var` per property (with default values), `required init()`, a `convenience init(...)` with the properties needed to build the specific models of the property sections, and `override func copy(from:)` (call `super`, then copy **every** property). |
| `{Name}ShowcaseComponentView.swift` | `struct {Name}ShowcaseComponentView: View` with `let model`. Applies `.sparkTheme(...)` and all the modifiers. Calls the **exact public inits** of the component in a `switch` on a tuple of the properties which change the init, one case per combination with a comment (`// Image source, no corner, with action`). **Never pass an `EmptyView`** for an optional subview: use the init without this subview. Actions are empty closures (`action: {}`). |
| `{Name}ShowcaseCode.swift` | `enum {Name}ShowcaseCode: ComponentShowcaseCodeBuilder` with a nested `enum Modifier: ComponentShowcaseCodeModifier` (one case per modifier, `func code(_ model:) -> String` with a single `return switch`) and `static func code(_ model:, modifiers:) -> String` producing the SwiftUI code matching the component view (4-space indentation, `.sparkTheme(theme)` then the modifiers). |
| `{Name}ShowcaseConfigurationView.swift` | Wraps `ComponentShowcaseConfigurationView(model:componentView:mainItemsView:)` (optional `otherSectionItemsView` / `otherAccessibilityItemsView`). One configuration item per property, displayed only when it is relevant (`if self.model.cornerType == .badge { ... }`). Add a `#Preview`. |
| `{Name}ShowcaseView.swift` | `struct {Name}ShowcaseView: View` with `typealias Model` / `Code`, `@State private var model = Model()`, and the `ComponentShowcaseView(name:documentationLinks:componentView:configurationView:propertiesView:)`. In a `private extension`: `propertiesView()` calling one `@ViewBuilder` method per category, each property preceded by a short comment (`// Size`), and the generic `property(title:description:model:keyPath:values:valueName:modifiers:)` helper plus `boolName`, copied from Avatar. |
| `{Name}DocumentationLinks.swift` | In migration mode, **move** the existing `{Name}DocumentationLinks` here (keep its header). Otherwise create it with the Figma and DocC links (`https://leboncoin.github.io/spark-ios/sparkcomponent{name}/documentation/sparkcomponent{name}/documentation`). Ask the user for the Figma link if unknown. |

### Property sections rules

- `values`: all the values (`XXX.allCases`, `[false, true]`, `[nil] + XXX.allCases`), or `nil` to display only the current value (free text, numbers).
- `model`: pass a specific model (via the convenience init) when the property is only visible with other values (e.g. `Model(cornerType: .badge)` for the badge intent).
- `modifiers`: the code modifiers to display, depending on the model if needed (`{ $0.cornerType == .button ? [.size, .actionType] : [.size] }`).
- Optional values: `valueName: { $0?.rawValue ?? .showcaseNone }`; bools: `valueName: Self.boolName`.

### Disabled state (interactive components)

If the component can be interacted with (action, selection, input, ...), always manage the disabled state:
- Model: `self.isEnabled.showInShowcase = true` in `required init()` (displays the "is enabled" item of the configuration sheet).
- ComponentView: `.disabled(!self.model.isEnabled.value)`.
- Code: a `case isEnabled` modifier returning `".disabled(\(!model.isEnabled.value))"`.
- View: an `// Enabled` section in the `State` category, with the shared strings `.showcaseEnabledTitle` / `.showcaseEnabledDescription`, `keyPath: \.isEnabled.value`, `values: [true, false]`, `modifiers: { _ in [.isEnabled] }` (with a model making the component interactive if needed, e.g. `Model(isAction: true)`).

## Localization

- Add the strings in `Demo/Sources/Core/Extension/String/String+LocalizedExtension.swift` under a `// MARK: - {Name} Showcase` section, following the Avatar ones:
  - `{name}Title` (`{name}_title`),
  - `{name}{Property}Title` / `{name}{Property}Description` for each property section.
- Add each key in `Demo/Sources/Core/Resources/Localizable.xcstrings` with `en` and `fr` localizations (`"state": "translated"`). Edit the JSON with a script (keep the keys sorted and the Xcode formatting: 2 spaces, `" : "` separator). Descriptions are one or two sentences explaining what the property does, based on the DocC of the component.

## Integration

- In `Demo/Sources/Core/Scene/Components/Main/ComponentsView+ComponentExtension.swift`, replace the case in `swiftUIComponent` with `{Name}ShowcaseView()`.
- **Migration mode**:
  - **SwiftUI-only component** (excluded from the `.uiKit` list in `allCases(for:familly:)`): remove the `UIKit` folder and put the `View/` and `Data/` folders directly in `{Name}/` (no `SwiftUI` subfolder, see `DotsIndicator`). Keep the `Enum` / `Extension` folders still used by the documentation files.
  - **Component with a UIKit demo**: keep the `UIKit` folder (`Configuration`, `Integration`) and the `Enum` / `Extension` folders (still used by the UIKit demo and other screens) unless the user asks to remove them.
  Reuse the demo enums and mocks in the documentation files instead of duplicating them. Check with `grep` before removing anything.
- Mark the code with `#if os(iOS)` only if the component API is iOS-only (the demo also builds for macOS).

## Verification

1. Run `make build-demo-app` from the repository root and fix all errors.
2. Run `swiftlint` on the changed files if available.
3. Report the created/updated files and the property sections to the user.
