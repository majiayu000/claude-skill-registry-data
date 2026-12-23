---
name: general-software-work
description: Apply shared software defaults when planning, building, reviewing or delivering software.
---

# General Software Work

1. Read the project's `AGENTS.md`. Choose the simplest runnable architecture for the work. Name the data source, write owner, access boundary and recovery path. Keep working backend and domain tools unless the project has a concrete reason to change them.
2. Use React, TypeScript, Tailwind CSS and shadcn/ui with Radix UI primitives for browser-first interfaces. Use TypeScript by default for application APIs. Rust and Go are options where they fit. Record the chosen dependencies in manifests and lockfiles. [shadcn/ui component guidance](https://vercel.com/academy/shadcn-ui)
3. Define the project's build, test and release commands. Build in reviewable slices, run the repository's checks and exercise a meaningful user journey. Use the project's authorized preview and release paths, verify the exact release and its recovery, and keep work that misses the Delivery Bar open.
4. For a browser Studio, use the [shared Studio reference](https://github.com/kengz/chief/blob/main/ref/studio/README.md) and [Operating Map renderer](https://github.com/kengz/chief/blob/main/ref/studio/OperatingMap.tsx). Apply the shared design system throughout the interface, including alternate states and views. Use the project's theme and preserve its working behavior, evidence and permissions.
5. Keep the main action and evidence visible. Place controls, units and legends next to the evidence they explain. Preserve selected state through navigation. Check phone and desktop, touch and keyboard, focus and reduced motion. Exercise a meaningful failure and recovery.
6. Before release, have an independent reviewer open each promised view from normal entry, exercise its main action and compare the result with the agreed Delivery Bar. Check the exact delivered version. Record material limits with the evidence.
