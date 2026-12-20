---
name: mnc-lld
description: 'Write and verify the low-level design: modules, interfaces with types, error cases, sequence of calls and test points, checked against the code graph. Use in fast mode and above before writing code.'
---

# Low-level design and its check

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. List each module or file you will add or change.
2. For each, write the interface with types: function signatures, classes, events, config keys.
3. Errors: every way each call can fail, and what the caller does (retry, return error, crash).
4. Sequence: the order of calls for the main path and one failure path.
5. Test points: where unit tests and contract tests attach.
6. Verify the design before coding:
   - run `mnc-code-graph` and check each changed file's fan-in and cycles;
   - if a change touches a file with fan-in of 5 or more, a cycle or a public API, the LLD must use an adapter or extension point instead of an in-place edit;
   - check every interface against the contract from `mnc-api-contract`.
7. Libraries: every general problem in the design points to a row in `.mnc/evidence/libraries.md` (`mnc-library-first`). Code written from scratch needs the user's yes there and its own module.
8. Principles: run `mnc-principles` on the design and add the kept findings under "Principles".
9. Save to `.mnc/evidence/lld.md`.

## Template

```md
## Changes
| File | New or changed | Why |

## Interfaces
<typed signatures>

## Errors
| Call | Failure | Handling |

## Sequence
1. ...

## Graph check
| File | Fan-in | In cycle | Public | Decision (edit / adapter) |

## Principles
| Part | Principle | Cost if left | Fix |
```

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "LLD verified"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
