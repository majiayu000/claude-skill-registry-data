---
name: diagnose-safe-mode
description: "Diagnose startup issues when Rebel enters Safe Mode. Use startup facts and built-in file reads to investigate, then guide the user through recovery."
---

# Diagnose Safe Mode Issues

Use this skill when someone asks for help with Safe Mode. The tools router and its connectors are disabled in Safe Mode. Start with the local evidence you already have.

## Start with the startup facts

The troubleshooting request can include the Safe Mode state, reason, error category, trigger time and support ID. Use those facts and the Safe Mode system context. A manual entry may have no startup failure. Ask what the person saw and what changed recently if you need that context. Treat a category as a clue and distinguish observed facts from possible causes.

## Investigate with built-in reads

Use `LS` or `Glob` to find relevant files in locations you can access, then `Read` a specific file or a small relevant excerpt. Use `SearchFiles` for a narrow text search when you know what you are looking for. These tools are built into Rebel. Use the actual tools offered in the conversation. Start with the relevant path or evidence the person identified. Check only what bears on the problem, and leave credentials and unrelated content out of the report. If the evidence is outside your access or needs a system check you cannot run, use the manual route below.

## Follow the category

| Startup category | What to investigate |
| --- | --- |
| `timeout` | Slow startup after an update, resource pressure at launch, security software scanning the tools runtime, or a startup process stuck before reporting ready. Check when it began and whether an update or a busy startup explains the delay. |
| `port_conflict` | Another app or development tool using the local tools port, a stale Rebel process after a crash, or orphan cleanup missing a process. Check for evidence of a port already in use before recommending that the person close another app or restart. |
| `config_parse` | Malformed configuration, a partial write during a crash, a locked file, or sync or backup software interrupting a read. If you have the relevant settings or tools configuration file, inspect only the affected portion. Preserve a backup before a repair. |
| `permission` | Changed file permissions, a security or privacy prompt blocking access, quarantined runtime files, or a directory Rebel can no longer access. Check whether the file or directory can be reached and identify who can grant access. |
| `network` | A local firewall rule, VPN or proxy policy intercepting local traffic, security software blocking Rebel's connection, or loopback restrictions. Focus on the local connection and have the person check the applicable policy. |
| `process_crash` | A stale Node process, file locks from a previous crash, security scanning or quarantine of the runtime, or a runtime crash during startup. Ask about the previous shutdown and look for evidence that distinguishes a previous crash from a current one. |
| `missing_bundle` | An incomplete update or install, deleted or quarantined runtime files, or a stale install directory. Check for missing files where accessible and suggest reinstalling or updating Rebel. |
| `spawn_missing_executable` | A missing executable after an interrupted install or quarantine, or an executable that is present but cannot be launched. Distinguish missing files from access failure. Reinstalling or updating Rebel is the manual route for missing files. |
| `fs_exhaustion` | Too many open files across the computer, handles left after a crash, sync or indexing apps holding handles, or another process exhausting file descriptors. Consider whether descriptor pressure interrupted startup. Suggest closing a few apps or restarting the computer. |
| `health_timeout` | A process that started and stayed live but never reported ready, a delay from security software, a stale process blocking readiness, or slow local networking. Ask whether readiness was delayed after launch. |
| `unknown` | Check the symptoms for file locks, security scanning, a stale Node process, a port conflict, configuration read failures or resource exhaustion. Start with the likeliest explanation that can be checked with the evidence available. |

## Explain findings and next steps

Say what you checked, what you found, and what is still uncertain. Offer the most useful next step first. Before making a change, explain what it changes, its impact on the person or their data, and how to undo it. Use ordinary tools under the existing permission bands. Keep data and access rules in place.

## Offer Support

If the evidence is unavailable, the startup problem persists, or the person needs manual help, guide them to [Settings → Advanced → Support](rebel://settings/support). There they can use **System Health → Run System Check** or **Download Diagnostic Logs**. They can look the bundle over before sending it to Support. Include the support ID if available and summarize what they already tried.
