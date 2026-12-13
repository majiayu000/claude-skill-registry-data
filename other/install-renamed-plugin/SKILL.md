---
name: install-renamed-plugin
description: "skills is now copybook-skills: shows the commands that switch."
disable-model-invocation: true
metadata:
  internal: true
---

# skills is now copybook-skills

The plugin `skills` is now `copybook-skills`. Your existing skills, such as find-root-cause and verify-work-done, keep their names. This plugin holds the switch instructions.

Show the user the commands for their agent and run them only on a yes. Keep the scope the old plugin was installed in: `claude plugin list --json` shows it.

Claude Code:

```bash
claude plugin marketplace update copybook
claude plugin install copybook-skills@copybook --scope <scope>
claude plugin uninstall skills@copybook --scope <scope>
```

The skills load after `/reload-plugins` or at the next launch; say so.

Codex:

```bash
codex plugin marketplace upgrade copybook
codex plugin add copybook-skills@copybook
codex plugin remove skills@copybook
```

They load in a new session; say so.
