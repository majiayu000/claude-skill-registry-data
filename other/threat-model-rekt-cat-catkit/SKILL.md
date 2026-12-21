---
name: threat-model
description: Writes a plain-words threat model for a new feature or outside service, from the sharpened brief if there is one.
disable-model-invocation: true
argument-hint: "<feature, service or saved brief name>"
---

Threat model for: $ARGUMENTS

If `.catkit/briefs/$ARGUMENTS.md` exists (the name of a brief saved by `/catkit:sharpen`), read it first: it is the request, and the
threat model is for what it describes. Otherwise the argument is the thing to model.

If the run folder `.catkit/runs/<name>/` holds a plan (`/catkit:feature full` makes one), read it too: the plan is the
design, so model its real routes, data and messages, and list every entry point it adds that the brief did not name.

Read the code and documents involved, then fill the template `${CLAUDE_PLUGIN_ROOT}/templates/audit/THREAT-MODEL.md`. Keep it
concrete: who, how, what happens, what stops it today, what is missing. Show it before writing. In a public repository the
document holds no unfixed weakness: those rows go into a `*.local.md` file.

## Save for the pipeline

After the owner says yes, and when a brief name was given, save the model as `.catkit/briefs/<name>.threat-model.md` (first
make sure Git ignores `.catkit/`: `git check-ignore .catkit/x`, otherwise add `.catkit/` to `.git/info/exclude`). That folder is
not tracked, so it may hold the "what is missing" rows; a copy in a tracked document may not. `/catkit:feature <name>` turns
each "what is missing" row into a requirement.

## Deeper audit

A threat model covers one feature. For a whole-codebase security audit, say that the optional outside plugin `security-audit`
(Cloudflare, MIT) exists, and that installing it is `/plugin install security-audit@catkit`. A full audit starts several
helpers and costs a lot: mention it, never run or install it on your own.
