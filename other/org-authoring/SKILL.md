---
name: org-authoring
description: 'Creates, checks and builds one component of the organization directory: a skill, an agent, a command or a hook, and promotes a skill, an agent or a command from the sandbox tier to the organization after review. Use when the user asks to create, write, scaffold, add or build a skill, an agent, a command or a hook for the organization, or to promote a community component to the organization. Reads the format reference of the pinned CrewRig version first and writes no component from memory.'
type: skill
license: Apache-2.0
compatibility: Requires Node.js 24 or later for the bundled scaffold script and the crewrig launcher of the organization repository. Runs in the organization directory, never in a clone of the framework.
metadata:
  provenance:
    canonical: "${CANONICAL_REPO}"
    feedback: "${CANONICAL_REPO}"
    version: "1.1.0"
---

# Organization authoring

Creates a component in the organization's own directory, `artifacts/org/`, and takes it through the commands of the
pinned CrewRig version: `author format` gives the format, `author check` the checks on a skill, an agent or a command,
and `build` the result. The format is not written in this skill. It is read from the reference of the pinned version, so
the component matches the version that the colleague runs.

## Procedure

1. **Read the reference.** Run `node crewrig author format`. If it fails, or the launcher refuses `author` as an unknown
   command, stop. Say that the reference of the pinned version cannot be read, read the `version` of `crewrig.pin.json`
   and name it in that message. Write no component from memory.

2. **Choose the type and read its reference file.** Ask the colleague what the component is for. Then read the file of
   its type: `references/skill.md`, `references/agent.md`, `references/command.md` or `references/hook.md`, in this skill's
   folder. Each one names the questions to ask, the naming rule, the sections of the format to read with
   `node crewrig author format --section <slug>`, and the checks to run.

3. **Scaffold.** Run the script `scripts/scaffold.ts` of this skill with the type and the name; a hook also takes its
   event, `pre-tool` or `session-end`:

   `node <skill-dir>/scripts/scaffold.ts <type> <name>`

   `node <skill-dir>/scripts/scaffold.ts hook <name> <event>`

   `<skill-dir>` is the folder of this skill, and the command runs from the organization directory, not from that folder.
   The script creates `artifacts/org/` and the folders it needs when they are absent, then writes the universal fields and
   a body placeholder, and nothing else. It refuses an existing component of that name, an unsafe name and a link on the
   way. On a refusal, choose another name with the colleague. Do not edit an existing component without asking.

4. **Complete the component.** Replace each placeholder with what the sections of the reference call for, and add every
   other field from those sections. Do not copy a field table of the format into the component or into this skill.

5. **Check.** For a skill, an agent or a command, run `node crewrig author check <name>`, correct each finding, and run it
   again until no finding is an error. `author check` does not cover a hook. For a hook, say so and rely on step 6.

6. **Build and read the result.** Run `node crewrig build` and read its output.
   - A rejection (exit 1) or a warning that names the component's file means the component is not done. Report the
     build's own line, do not present the component as done, correct it, and run the build again.
   - A line that says a hook cannot be wired on a CLI is not a failure. Report that line as it is, name the CLIs on which
     the hook does not run, as the hook events section of the format says, and then the hook may be presented as done.
   - A build that exits 0 with no line naming the component's file is the only success.
   - After a success, run `node crewrig components` so that the component list, `CREWRIG-COMPONENTS.md`, names the
     component. Commit the file with the component: `author check` fails on an outdated list. If the launcher refuses
     `components` as an unknown command, the pinned version has no list: skip this.

7. **Promote, when asked.** To move a skill, an agent or a command from the sandbox tier (the community tier) to the
   organization after review, run `node crewrig author promote <type> <name>`. Then run the check of step 5 and the build
   of step 6 again, which refreshes the component list. Promotion does not cover a hook.
