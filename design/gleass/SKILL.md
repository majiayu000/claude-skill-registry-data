---
name: gleass
description: Builds liquid glass UI in a Gleam and Lustre web app with gleass (the Hex package), whose components are real refracting glass drawn by one WebGL2 engine, ported from the liquid-glass React kit. Use when the user wants liquid glass, glassmorphism with real refraction or Apple-style glass in Gleam or Lustre (glass buttons, action buttons, slide to confirm, cards, badges, rolling counters, tabs, switches, checkboxes, sliders, inputs, selects, date pickers, menus, popovers, dialogs, accordions, toasts, search fields, carousels, a page sweep), or mentions gleass.
---

# gleass

gleass is liquid glass for [Lustre](https://hexdocs.pm/lustre/): glass that bends and frosts the page behind it, swells under the pointer and stretches like gel. One WebGL2 engine draws it; what each component does (focus, keys, ARIA, popups) comes from UI SDK's web components. This skill sets gleass up in a Lustre app, picks the module for a need and writes the code the way the package means it to be used.

gleass is licensed under [GPL-3.0-only](https://spdx.org/licenses/GPL-3.0-only.html). If you distribute a frontend that combines your app and gleass into one program, license that program under GPLv3 and make its corresponding source available to recipients. See sections 5 and 6 of the licence.

Every page of the documentation is beside this file. Read a module's page before writing its code:

- `references/components/<page>.md`: one module's documentation, its examples (the code the site runs) and its whole API, every type and function with its signature. The page is the module's name with `-` for `_` (`action-button.md` for `gleass/action_button`); `setup.md` is the `gleass` module itself.
- `references/guides/`: `getting-started.md`, `styling.md`, `state-and-effects.md`, `accessibility.md`.

The same pages are online: https://cleissonbarbosa.github.io/gleass/llms.txt is their index.

## Hard rules

1. **Install, never re-implement.** `gleam add gleass`, and `npm install @ui-sdk/web@0.1.0-beta.13 @ui-sdk/core@0.1.0-beta.13` at those exact versions: UI SDK is in beta. Use the Gleam API. Do not write a shader, copy or port the engine or gleass's JavaScript, or edit anything in `build/packages/gleass`.
2. **Register once.** Call `gleass.register()` in `main`, before `lustre.start`. It puts the kit's CSS on the page, registers UI SDK's elements and starts watching the page for glass.
3. **The model owns the state.** Whether a switch is on, an accordion's open items, an action button's `Pending` and `Success`: your model holds it, the view renders it, and the component says it changed with an `on_…` message. Use a `default_…` value only when the app never needs to know.
4. **Imperative calls are effects.** What the React kit did by calling a function, return as an `Effect` from `update`: `toast.show`, `toast.dismiss_all`, `glass.follow`, `glass.light`, `glass.set_tempo`, `sweep.begin`, `sweep.land`, `sweep.let_go`.
5. **Leave alone what the engine writes.** Customise through each builder's functions and `class`. Never set `style` on a glass element, nor `style`, `width` or `height` on its canvas: the engine writes them, and Lustre's next render would undo the motion.
6. **Copy how the examples call a component, not what they say.** In the examples, `model`, the `User…` messages and `ui.…` (icons, a status line, plain buttons) belong to the documentation site, not to gleass. Keep the calls and their order; write the user's own labels, data and messages.
7. **Check the stack first.** Gleam's JavaScript target, Lustre 5, a bundler that resolves npm packages (Vite with vite-gleam), and Tailwind CSS v4 or the prebuilt CSS. gleass runs in the browser only.

## Set up

```sh
gleam add gleass
npm install @ui-sdk/web@0.1.0-beta.13 @ui-sdk/core@0.1.0-beta.13
```

```gleam
import gleass
import lustre

pub fn main() {
  gleass.register()
  let app = lustre.application(init, update, view)
  let assert Ok(_) = lustre.start(app, "#app", Nil)
}
```

For `lustre.component`, return `gleass.observe()` from each component's `init`. Its shadow root needs its own styles too. Use `component.adopt_styles(True)` or supply the utilities in the root. See `references/guides/getting-started.md` for limitations.

The components are styled with Tailwind CSS v4 classes. With Tailwind, point it at the package, relative to the CSS file:

```css
@import "tailwindcss";
@source "../build/packages/gleass/src";

/* Optional: dark looks follow a `dark` class instead of the system's theme. */
@custom-variant dark (&:where(.dark, .dark *));
```

Without Tailwind, import the prebuilt CSS from the JavaScript entry: `import "../build/packages/gleass/priv/static/gleass.css"`. Its rules sit in cascade layers, so a rule of the app's own on a bare element (`button { padding: 1rem }`) restyles the kit: scope such rules with a class. Classes passed to the components must then come from the app's own CSS.

## Pick by the need

One need, one module. Every component is a builder: `new`, then what you need, then `view`.

| Need | Module |
| --- | --- |
| One glass button, or a link that looks like one (`view_as(html.a, …)`) | `gleass/button` |
| One async action whose result shows on the button (Deploy, Deploying, Deployed ✓) | `gleass/action_button` |
| A deliberate action a stray tap must not trigger (Slide to send $240) | `gleass/slide_to_confirm` |
| Two to five related actions in one body of glass (a toolbar, a split button) | `gleass/button_group` |
| An on/off setting that takes effect at once | `gleass/switch` |
| Choosing items in a list or a form | `gleass/checkbox` |
| A value on a range (volume, brightness) | `gleass/range_slider` |
| Short text in a form, with a clear droplet and its errors | `gleass/input`, in a `gleass/field` for a label |
| More than one line of text (a note, a comment) | `gleass/textarea`, in a `gleass/field` for a label |
| Files to attach or upload, chosen or dropped | `gleass/file_picker`, in a `gleass/field` for a label |
| One option from a list that opens out of its button | `gleass/select` |
| A date or a time that is near and roughly known, on wheels | `gleass/date_reel` |
| A small card of content over colour, imagery or motion | `gleass/card` |
| A one-word "New" badge | `gleass/badge` |
| A figure that changes (a total, a price, a distance) and should roll to its new value | `gleass/counter` |
| A segmented control with a sliding lens (one value of a few) | `gleass/tabs` |
| The same sliding lens over options of your own markup (a radiogroup, a filter bar) | `gleass/lens` |
| Tabs that show panels (sections of a page) | `gleass/tab_panels` |
| A short list looked at one item at a time, or questions and answers | `gleass/accordion` |
| A row of slides under glass controls | `gleass/carousel` |
| A task the whole page waits for (a rename, a question before deleting) | `gleass/dialog` |
| A little more about one control, unfolded out of the button itself | `gleass/popover` |
| A few plain actions out of a button | `gleass/dropdown_menu` |
| A full menu: checkable items, radios, groups, shortcuts, submenus | `gleass/menu` |
| A popup that must stay legible over a busy page | the popup's `solid(True)` (select, menu, dropdown menu, popover) |
| News that asks nothing, or offers one way back (Undo) | `gleass/toast` |
| One field that searches several kinds of things at once | `gleass/search` |
| The one step that changes the whole screen (sign in, pay, publish) | `gleass/sweep`, with an action button or a slide |
| Glass on an element of your own | `gleass/glass` |
| A gooey popup of your own on a UI SDK popup | `gleass/popup` |
| The glass's tint, rim, frost, bend, light and shadow | `gleass/optics` |

Clear glass (`glass.Clear`) bends the page behind it. Tinted glass (`glass.Tinted`) is painted in the element's own CSS background: give it a class with one, such as `bg-neutral-900 text-white`.

```gleam
button.new()
|> button.material(glass.Tinted)
|> button.class("bg-blue-600 text-white")
|> button.on_press(UserPressedContinue)
|> button.view([], [html.text("Continue")])
```

## An async action shows real work

An action button or a slide to confirm shows an action from start to end, and the model holds its `State`. On the press, set `Pending` and start the real work (the HTTP request, not a timer); on success, `Success`; on failure, `Idle` with `failed(True)`, and the component shakes and says so.

```gleam
fn update(model: Model, msg: Msg) -> #(Model, Effect(Msg)) {
  case msg {
    UserPressedDeploy -> #(
      Model(..model, deploy: action_button.Pending, deploy_failed: False),
      deploy(),
    )
    ApiDeployed(Ok(_)) -> #(Model(..model, deploy: action_button.Success), effect.none())
    ApiDeployed(Error(_)) -> #(
      Model(..model, deploy: action_button.Idle, deploy_failed: True),
      effect.none(),
    )
  }
}

fn view(model: Model) -> Element(Msg) {
  action_button.new("Deploy")
  |> action_button.state(model.deploy)
  |> action_button.failed(model.deploy_failed)
  |> action_button.pending_label("Deploying")
  |> action_button.success_label("Deployed")
  |> action_button.on_press(UserPressedDeploy)
  |> action_button.view([])
}
```

The button stays merged after a success: set `Idle` again to split its droplet off.

For the one action that changes the whole screen, turn the page behind a wave: `begin` a sweep at the control as the work starts, and `land` it with the message that changes the page, which is dispatched behind the wave. One such place in an app, not one per screen. `references/components/sweep.md` has the whole pattern.

## Toasts

The toaster goes once near the root of the view; each toast is an effect from `update`.

```gleam
toast.toaster() |> toast.title("Notifications") |> toast.view

#(model, toast.new("Saved") |> toast.kind(toast.Success) |> toast.show)
```

## Glass needs something behind it

Clear glass bends what is behind it, so put it over something. The engine pictures the page from the DOM and sees flat colours and borders, not gradients or images. Until the glass draws its first frame, and always in a browser without WebGL2, an element wears its own CSS look (a frosted fill and a border); the page still works.

## Accessibility

UI SDK gives every component its roles, states and keys. What only the app knows, say: an icon-only button needs an `aria_label` (a button group's icon item, `item_label`), and switches, checkboxes, sliders, selects, tabs and tab panels take their label in `new`. Reduced motion is handled by the engine. For readers who ask for less transparency, or a popup over a busy page, give a select, menu, dropdown menu or popover `solid(True)`: an opaque panel with the same keys, roles and dismissal, which can change while it is open.

A file picker's files are `File`s the model keeps: `on_change` hands over the whole list after each choice, drop, paste or removal, and `on_reject` says which files its checks turned down and why. Say why in the picker's field (`input.error(input.Own, …)` with `field.invalid(True)`); upload with an effect of your own.
