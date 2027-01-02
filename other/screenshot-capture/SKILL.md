---
name: screenshot-capture
description: "Capture the requested app or desktop surface using available Rebel, Electron, or operating-system tools."
---

# Screenshot Capture

Choose a capture route that shows the requested surface, and inspect the returned image before using it as visual evidence.

- Inside Rebel, `rebel_get_app_screenshot` returns saved paths and image content. The person's window never moves. With `destination` left out, the default is one viewport shot that reads exactly what Rebel's main window shows now. Pass `destination` to screenshot another built-in page, drawn in the background: for Settings add `settings_tab` and `settings_section` as needed, for Library `filter` and `view` as needed; never call `rebel_navigate_app` to take a screenshot. A destination is scrolled by default; a scroll capture is always drawn in the background, covering long pages but possibly showing a different tab, view or scroll position from the one the person has open. Use `theme: "current"`: `light` or `dark` labels the image without repainting it.
- For a separate Electron dev or test app, connect available Electron tools to that app's CDP target and use their screenshot tool. In the Rebel development repository, `npx tsx scripts/capture-rebel-dev-screenshot.ts --port=<test-app-port>` is the command-based route; always pass the test app's own port, since its navigation, theme and scroll options change the app it captures, so never point it at the Rebel the person is using.
- For a generic desktop capture, use the available operating-system capture tool. Check that the captured window or region is the one requested.

A screenshot proves only what its actual surface, version, and state show. An isolated test app can verify that instance; it cannot establish what the user's currently running app displays. Leave the person's own app as they had it.

Keep returned image content available to the model: Rebel's text-only Read tool cannot inspect a PNG by reading its path. Use unique output names and report saved paths and material limitations. If capture is unavailable, report the tool error without pretending that visual inspection occurred.
