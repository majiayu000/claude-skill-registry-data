---
name: test-strength
description: >
  Checks whether tests would catch a real bug, then closes the gaps. Covers
  mutation testing with Stryker (plant small bugs, see which ones no test
  notices), property tests with fast-check 5, tables of values that must be
  refused, and walking every state of a small workflow. For JavaScript and
  TypeScript logic: money, limits, permissions, order or booking status,
  parsers. Use when someone asks if the tests are good enough, wants more than
  a coverage number, sets up Stryker or fast-check, sees survived mutants or
  a score of 0, or is about to change logic that must not break. Not for
  component tests (react-testing) or for reviewing a diff for loosened
  assertions (gotchas).
---

# Test strength

**A passing test proves little until it has failed on a bug.** Coverage says a line ran. It does not say a test would notice if the line were wrong.

```
tests pass -> plant small bugs -> did a test fail?
                                    |
                                    +-- yes: that rule is guarded
                                    |
                                    +-- no:  write the test that fails, or say why it does not matter
```

Versions, sources and dates: [SOURCES.md](SOURCES.md).

## What each kind of test catches

The same 71 planted bugs in one 40-line order module (pay, ship, cancel, refund), against different tests:

| Tests | File | Caught, of 71 |
| --- | --- | --- |
| Two happy paths. Line coverage is 100% | `order.happy.test.ts` | 43 |
| Random steps, checking only rules that must always hold | `order.invariants.test.ts` | 29 |
| Random steps, checking each result and each refusal | `order.random.test.ts` | 58 |
| Every step from every state of a small order | `order.walk.test.ts` | 59 |
| **A table of bad values and wrong states** | `order.table.test.ts` | **68** |
| A property with a missing `await` | `order.unawaited.test.ts` | 0 |

Two things to take from it:

- **Start with the table.** It is the cheapest and it caught the most. The 3 it missed are error message texts.
- **"Always true" rules are weak alone.** "Never paid more than the total" still holds when a fractional payment gets through. Check what must be refused as well.

This is one small module, not a benchmark. CI re-runs it, so the numbers match the code in these pages.

## Procedure

1. **Pick the part that must not break.** One file or a few functions where a wrong answer costs money, access or data. Do not run this over a whole app. Layout, copy and glue gain nothing.
2. **Pull the rules out of the UI.** If they sit inside a component or a route handler, move them to functions that take values and return values. Nothing below works well otherwise.
3. **Write the table first.** Each guard gets the values it must refuse, the limit itself, and each wrong state. See [mutation-testing.md](./resources/mutation-testing.md#the-table-comes-first).
4. **Plant bugs.** Run Stryker on that file only. See [mutation-testing.md](./resources/mutation-testing.md).
5. **Read every survivor.** Each one is a missing test, code nobody needs, or an edit that changes nothing. Decide which. Do not chase the score.
6. **Add more only where the table runs out:**

   ```
   many inputs, one rule (split, round, parse, sort) ... properties.md
   steps that change a status or a balance ............. steps.md
   ```

7. **Report** the file, the caught and planted counts, each survivor you left and why, and what was not checked.

## Where to read

| Topic | Resource |
| --- | --- |
| Table tests, Stryker setup for Vitest, running one file or a few lines, reading results, survivors, equivalent mutants, incremental runs, CI | [mutation-testing.md](./resources/mutation-testing.md) |
| Choosing a property, fast-check 5 and `await`, inputs that include bad values, replaying a failure, fast-check under Stryker | [properties.md](./resources/properties.md) |
| Orders, bookings and other workflows: writing the spec as steps, visiting every state, random steps, what "every state" proves | [steps.md](./resources/steps.md) |

## The traps that cost the most time

| Symptom | Cause | Read |
| --- | --- | --- |
| Property tests never fail, or Vitest prints "Unhandled Rejection" beside a green test | fast-check 5 made every property async, and `fc.assert` was not awaited | [properties.md](./resources/properties.md#await-every-assert) |
| Stryker says every mutant survived, but the property tests work | `@fast-check/vitest` puts a random seed in the test name, so Stryker cannot find the test again | [properties.md](./resources/properties.md#fast-check-under-stryker) |
| The score changes between runs with no code change | Property tests draw new values each run | [properties.md](./resources/properties.md#fast-check-under-stryker) |
| Many mutants in the `# errors` column | The run crashed instead of failing a test. They are left out of the score | [mutation-testing.md](./resources/mutation-testing.md#read-the-result) |
| Coverage is 100% and a guard can be deleted with no test failing | The guard ran, but no test sent a value it refuses | [mutation-testing.md](./resources/mutation-testing.md#the-table-comes-first) |
| A workflow test passes with a wrong status | The expected result was computed from the code's own output | [steps.md](./resources/steps.md#write-the-spec-not-a-copy-of-the-code) |

## Review checklist

- [ ] The file under test holds rules, not layout or glue
- [ ] Every guard on a number has a test for zero, a negative, a fraction, `NaN`, the limit and one past it
- [ ] Refusals are asserted: which error, and from which state
- [ ] Every `fc.assert` is awaited
- [ ] Property tests use a fixed seed under Stryker, and random seeds everywhere else
- [ ] Every survivor was read, and the ones left have a reason
- [ ] No mutator was switched off for the whole project to raise the score
- [ ] The report gives counts and what was not checked, not "well tested"
