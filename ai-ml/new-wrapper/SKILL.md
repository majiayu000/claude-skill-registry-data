---
description: Use to wrap a PDO method end to end (function, test, README, changelog).
argument-hint: "[connection|statement] <pdo-method-name>"
disable-model-invocation: true
allowed-tools: "read, write, edit, Glob, Grep, shell(composer *), shell(vendor/bin/phel *)"
---

# New wrapper

1. The argument is `<kind> <name>`: `connection` or `statement`, and the PDO method in camelCase. Ask when one is missing. The Phel name is its kebab-case.
2. Check it is not wrapped yet: `grep -n "<kebab-name>" src/pdo.phel src/pdo/statement.phel README.md`. Stop when it is.
3. Write a failing `deftest` in the matching section of `tests/pdo_test.phel`:

   ```phel
   (deftest <descriptive-name>
     (seed-t1 *conn*)
     (is (= <expected> (pdo/<kebab-name> *conn* ...))))
   ```

4. Add the function next to its peers, in `src/pdo.phel` (connection) or `src/pdo/statement.phel` (statement), following `.agnostic-ai/rules/api-design.md`:

   ```phel
   (defn ^<type> <kebab-name>
     "<one line>"
     [conn <args>]
     (.<phpMethodName> (conn-pdo conn) <args>))
   ```

5. Add its row to the API table in `README.md` and an `### Added` entry under `## [Unreleased]` in `CHANGELOG.md`.
6. Run `composer format`, `composer lint` and `composer test`.
