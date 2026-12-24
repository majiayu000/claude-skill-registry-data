---
name: gha-coverage-summary
description: Add test-coverage reporting to a repository's GitHub Actions test job, writing a Job Summary and retained HTML artifact without PR comments or external coverage services, and optionally a coverage floor. Use for Go, Vitest, or Jest coverage in GitHub Actions; not for third-party coverage platforms.
---

# GitHub Actions coverage summary

Add coverage output that stays inside GitHub Actions: a Job Summary and an HTML artifact kept for 7 days. Extend the existing test job; do not add a duplicate workflow.

## Boundaries

- Do not add Codecov, Coveralls, SonarCloud, Code Climate, third-party tokens, or PR comments. Do not add `pull-requests: write`.
- An existing external coverage upload stays unless the user asks to remove it; mention it in the report. On removal, also delete its config file (`codecov.yml`), its ignore entries (the uploader it downloads), and name the secret and app left in the repository settings for the user.
- Preserve existing `permissions`, test commands, flags (`-race`, `-coverpkg`, `-short`, tags), matrix settings, paths, and `working-directory`.
- Summary and upload steps get `if: always()`. A step that reads coverage output first checks that it exists and writes a one-line explanation to `$GITHUB_STEP_SUMMARY` when it does not.
- Give each stack its own artifact name: `coverage-go`, `coverage-web`.
- A threshold only when the user asks for one. Never invent the number (see **Floors**).
- Do not commit or push unless the user asks.

## Before editing

1. **Sync.** `git fetch` and check the branch is at `origin/main` (or its upstream). Look for uncommitted work and recent commits by others; another person or session may be working in the same checkout. Re-check before committing.
2. **Read the repository's rules.** `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, and comments at the top of the workflow often say how CI must be written - for example "CI calls the same targets a developer calls", "every action pinned by commit", or "edit with the editor, not scripts". They override the defaults below.
3. **Find the real test command.** Workflows frequently run `task test`, `make test`, `npm run test`, or a `test:ci` target rather than `go test` directly. Open that target: the coverage flags go there, not in a second copy of the command inside the workflow. Note any variable that already names the profile (`COVERAGE_FILE: coverage.out`) and reuse it.
4. **Look for coverage already produced or reported.** An existing `-coverprofile`, a step that writes a total to the summary, a threshold gate, or a Codecov upload. Build on it; do not duplicate it.
5. **No test job at all?** If no workflow runs the tests (only a release or manual-dispatch workflow exists), stop and ask. The usual answer is a small new `ci.yml` on `push: [main]` and `pull_request`, running the repository's own lint and test targets, with setup copied from its existing workflows (checkout, toolchain, the task runner pinned as they pin it).

## Match the repository's conventions

- **Action versions and pinning.** Use `actions/upload-artifact` at the major the repository already uses elsewhere, or the current major if it uses none; never downgrade. If the repository pins actions by commit SHA with a version comment (`@<40-hex> # v7.0.1`), resolve and pin the same way:

  ```bash
  gh api repos/actions/upload-artifact/releases/latest --jq .tag_name
  gh api repos/actions/upload-artifact/commits/v7.0.1 --jq .sha
  ```

- **Task runner targets.** When the job calls a target, extend the target. If the local target must stay cheap, add a sibling (`test:ci`, `dashboard:test:ci`) and make both CI and any local aggregate (`task ci`, `make ci`) call it.
- **Ignore the outputs.** Add `coverage.out`, `coverage.html`, any intermediate file the summary writes, and JavaScript `coverage/` directories to `.gitignore`, because a local run now writes them into the tree.

## Go

If the command does not already write a profile, add `-covermode=atomic -coverprofile=coverage.out` beside its existing flags and package arguments.

```yaml
- name: Coverage summary
  if: always()
  run: |
    if [ ! -f coverage.out ]; then
      echo "coverage.out was not produced; the tests may have failed before coverage ran." >> "$GITHUB_STEP_SUMMARY"
      exit 0
    fi
    go tool cover -func=coverage.out > coverage.func
    {
      echo "## Go coverage"
      echo
      echo "**$(awk '/^total:/ {print $3}' coverage.func)** total"
      echo
      # A step summary over 1 MiB is dropped whole, total included.
      if [ "$(wc -c < coverage.func)" -le 921600 ]; then
        echo '<details><summary>Function detail</summary>'
        echo
        echo '```'
        cat coverage.func
        echo '```'
        echo '</details>'
      else
        echo "Function detail is too large for the summary; it is in the coverage-go artifact."
      fi
    } >> "$GITHUB_STEP_SUMMARY"
    go tool cover -html=coverage.out -o coverage.html

- name: Upload Go coverage HTML
  if: always()
  uses: actions/upload-artifact@<pinned as the repository pins>
  with:
    name: coverage-go
    path: coverage.html
    retention-days: 7
    if-no-files-found: ignore
```

- Anchor the total on `/^total:/`. `grep total` matches a function with "total" in its name and reports that function's number as the repository's.
- A large module (`-coverpkg=./internal/...` across hundreds of files) can exceed the 1 MiB summary limit; keep the size guard. A small one can drop it.
- If an existing gate step already writes the total to the summary, move that line into the `always()` summary step, so the total is still shown when the gate fails.

## Vitest and Jest

Both write Istanbul's `coverage/coverage-summary.json` with the `json-summary` reporter. Use the runner's reporters and a short Node script, not a coverage-reporting action.

- **Vitest** needs its provider package at the same version as `vitest` (`@vitest/coverage-v8` or `@vitest/coverage-istanbul`). Install it with the repository's package manager (pnpm, npm, yarn), and commit the lockfile so a frozen-lockfile install in CI passes. In `vite.config.*` / `vitest.config.*`:

  ```ts
  coverage: {
    provider: "v8",
    reporter: ["text", "json-summary", "html"],
    reportOnFailure: true, // a red suite still writes the summary the CI step reads
  }
  ```

  Run it with `vitest run --coverage`, through the package's existing script (`test:coverage`) when there is one.
- **Jest**: `--coverage --coverageReporters=text --coverageReporters=json-summary --coverageReporters=html`.
- The `html` reporter writes `coverage/index.html`, not `coverage/lcov-report/`. `lcov-report/` is only written by the `lcov` reporter. Upload the directory the reporter actually wrote, and check it locally.

```yaml
- name: Dashboard coverage summary
  if: always()
  working-directory: dashboard   # the package's directory, if not the root
  run: |
    if [ ! -f coverage/coverage-summary.json ]; then
      echo "coverage/coverage-summary.json was not produced; the tests may have failed before coverage ran." >> "$GITHUB_STEP_SUMMARY"
      exit 0
    fi
    node - <<'NODE' >> "$GITHUB_STEP_SUMMARY"
    const { total } = require('./coverage/coverage-summary.json');
    console.log('## JavaScript coverage\n');
    console.log('| Metric | Covered | Total | % |');
    console.log('|---|---:|---:|---:|');
    for (const key of ['lines', 'statements', 'functions', 'branches']) {
      const metric = total[key];
      console.log(`| ${key} | ${metric.covered} | ${metric.total} | ${metric.pct}% |`);
    }
    NODE

- name: Upload JavaScript coverage HTML
  if: always()
  uses: actions/upload-artifact@<pinned as the repository pins>
  with:
    name: coverage-web
    path: dashboard/coverage   # upload paths are not affected by working-directory
    retention-days: 7
    if-no-files-found: ignore
```

`working-directory` applies to `run:` steps only; an `uses:` step's `path` is relative to the workspace root.

## Floors

Only when the user asks. Measure first, and measure what CI will see: run the target in a fresh clone (`git clone -q <repo> <scratch dir>`), not in the working checkout. A working checkout has build outputs, fetched binaries and caches; tests that skip without them run there, and the local total reads higher than CI's. A floor of 85 set against a local 85.7% failed main at 84.7%. Then offer the user numbers below today's total, for example rounded down to the nearest 5, or about 3 points under. Say which option leaves no slack (a floor equal to today's number means any drop fails).

- **Put the gate in the target CI already calls** (`task test`, the package script), so it fails the same way locally. Keep it out of `always()` steps.
- **Go**: after `go test`,

  ```bash
  total=$(go tool cover -func=coverage.out | awk '/^total:/ {print $3}' | tr -d '%')
  awk -v got="$total" -v floor="$FLOOR" 'BEGIN {
    if (got + 0 < floor + 0) { printf "coverage is %s%%, below the floor of %s%%\n", got, floor; exit 1 }
    printf "coverage: %s%% (floor %s%%)\n", got, floor
  }'
  ```

- **Vitest**: `coverage.thresholds: { statements: N }`. **Jest**: `coverageThreshold` in its config.
- Write the rule beside the number: raise it when coverage has moved up and stayed; never lower it to let a change through.
- **Prove it can fail.** Temporarily set the floor above today's number, run the target, and see it fail with the message. Then restore the number and see it pass. Some runners do not let a command-line variable override a task's own variable (Task does not), so edit the file for the plant.

## Validate

- **actionlint.** If it is not installed, run `go run github.com/rhysd/actionlint/cmd/actionlint@latest <files>`. Self-hosted or third-party runner labels (`runs-on/fleet=...`, `ubuntu-latest-16-cores`) are reported as unknown unless `.github/actionlint.yaml` lists them. That error is not yours: tell the user, and use `-ignore 'label "<prefix>'` to see the rest.
- **Run the changed targets locally**: tests with coverage, the summary's input file exists, the HTML opens, the repository's lint and prose/reference checks still pass.
- **Final checks.** No PR-write permission, PR-commenting action, secret, or external service was added. The producer, summary, and artifact use the same paths. The summary and upload steps tolerate missing output, so the test result still decides the job. No threshold was added that the user did not choose.

## Report

State the changed files and the artifact names. Say where the result appears: Actions run → job → **Summary**, and the HTML under **Artifacts** for 7 days. Give the locally measured totals. Say what you left alone and why: an external uploader, a stack without a coverage provider, an actionlint finding on lines you did not touch. Say that the workflow has not run in CI until it is pushed.
