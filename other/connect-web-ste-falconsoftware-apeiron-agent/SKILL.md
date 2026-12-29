---
name: connect-web
description: Pair this agent with the Apeiron Engine editor open in a browser tab on this computer
---

<!-- Generated from the agent onboarding record. -->

1. Ask the user to open the Apeiron Engine web editor at https://engine.apeironengine.com/.
   In the editor, open **Help > Connect Agents** and choose **Connect**.
2. Have the user run the two commands shown under Codex, one at a time. The
   first clears a previous registration. Proceed if it reports that the server
   was not found. Substitute the port and pairing code displayed in the tab. Keep the code
   out of chat and logs.

   ```text
   codex mcp remove apeiron-web
   codex mcp add apeiron-web -- ngine mcp bridge --serve 127.0.0.1:8731 --pair {code}
   ```

   Install Apeiron Engine on the same computer: the `ngine` command comes with it. If the client cannot find `ngine`, open a new terminal and restart the client. A default install on Windows puts it in `%LOCALAPPDATA%\Programs\Ngine\bin`, on Linux in `~/.local/bin`.
   Without a `codex` command on this computer, add the same server in the ChatGPT desktop app:
   **Settings > MCP servers**, with the command after `--`.
3. Restart the app or the session so it loads the new MCP server.
4. Call `editor.context` first on `apeiron-web`. If busy or opening, wait and repeat the call.
   Follow its recovery instructions and summarize what is open. Leave the scene unchanged.
   The `ngine` server of this plugin is the installed editor, not the browser tab.

If Chrome or Edge asks whether the page may access the local network, choose **Allow**.
Keep the editor tab visible while using it. Use the native editor with Safari.
The local bridge requires the browser and the agent to run on the same computer.
