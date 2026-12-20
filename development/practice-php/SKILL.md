---
name: practice-php
description: 'Use when writing, reviewing, or refactoring PHP code. Not for other server languages or frontend work.'
---

# PHP practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill makes you write PHP 8.6 code and avoid the forms that PHP 8.3 and 8.4 code still uses. You change only the code the task names, plus its tests and config, and nothing remote.

## Before you write

Grounded on 2026-12-12 against PHP 8.6.0.

Read `composer.json` and `composer.lock` first, then `phpunit.xml`, `phpstan.neon`, and `.php-cs-fixer.dist.php` before you change tests, types, or style. The project's PHP requirement and tool pins win over this skill. Never raise a PHP requirement or a tool pin unasked. Run checks through the project's Composer scripts when they exist.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| Type checker: PHPStan 2.4.0 at level `max`, with `phpstan-strict-rules` | Psalm | 28.9M monthly downloads against Psalm's 2.8M; `max` is the strictest of the levels 0 to 10 |
| Test runner: PHPUnit 13.5.2 | Pest 5.4.0 | Pest 5.4.0 requires PHPUnit `^13.4.7`; PHPUnit has 38.2M monthly downloads against Pest's 14.7M |
| Formatter: PHP-CS-Fixer 3.95.33 with `@PER-CS` | `PHP_CodeSniffer` 4.0.4 | `@PER-CS` tracks the PER Coding Style (php-fig.org publishes PER Coding Style 3.1; PHP-CS-Fixer 3.95.33 aliases `@PER-CS` to `@PER-CS3x0`, which its rule-set docs call PER 3.0) that replaces PSR-12; `PHP_CodeSniffer` 4.0.4 ships PSR-1, PSR-2, and PSR-12 with no PER standard |
| Property testing: Eris 1.4.0 | `innmind/black-box` 7.0.1 | 298k monthly downloads against black-box's 28k |
| Upgrade codemods: Rector 2.9.4; `vendor/bin/rector src --dry-run` first, then drop `--dry-run` to apply | manual version upgrades | automates version upgrades |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Syntax and types:

| Stale form | Current form | Since |
|---|---|---|
| Nested calls such as `strtolower(str_replace(...))` | pipe chains, `$x \|> trim(...) \|> strtolower(...)` | 8.5 |
| Hand-rolled `withAlpha()` copiers | `clone($obj, ['alpha' => $v])` | 8.5 |
| `fn ($v) => f($v, $ctx)` wrappers that hide the signature | `f(?, $ctx)` partial application | 8.6 |
| `parse_url()` arrays for RFC 3986 URIs | `Uri\Rfc3986\Uri` objects; `Uri\WhatWg\Url` follows the WHATWG standard | 8.5 |
| `array_key_last()` to read the last value | `array_first()` and `array_last()` | 8.5 |
| Integer microsecond delays | `Time\Duration` values | 8.6 |
| `max(0, min($v, 100))` bounds | `clamp($v, 0, 100)` | 8.6 |
| Integer `SORT_ASC` flags in new APIs | `SortDirection` enum cases; integer flags accept wrong values without complaint | 8.6 (unconfirmed on 2026-12-12) |
| Silently dropped return values | `#[\NoDiscard]` on the function | 8.5 |
| Userland deprecation in a docblock only | `#[\Deprecated]` on functions, methods, and class constants | 8.4 |

Errors and runtime behavior:

| Stale form | Current form | Since |
|---|---|---|
| `false` sentinels that callers ignore | typed exceptions; many functions throw `ValueError` for out-of-range values, invalid flags, and NUL bytes (`bzcompress()` and `pcntl_exec()` did so in 8.5) | 8.6 |
| Stream failures read from return values | catch `StreamException` and read `StreamError`; set `'stream' => ['error_mode' => StreamErrorMode::Exception]` in the stream context | 8.6 |
| `return` inside a `finally` block | deprecated; it discards in-flight exceptions | 8.6 |
| A value returned from `__construct()` or `__destruct()` | deprecated; `return;` alone stays legal | 8.6 |
| `??` or `empty()` on magic properties expecting `__get()` to run | after `__isset()` materializes the value, they skip `__get()`; test `isset()` paths directly | 8.6 |
| `trim()`, `ltrim()`, `rtrim()` keeping form feed | they strip form feed by default; pass an explicit list when old input must keep it | 8.6 |
| Destructuring non-arrays with `[]` or `list()` silently; casting `NAN` to `int` silently | a warning | 8.5 |
| Objects passed to `array_walk()`, `http_build_query()`, `mb_convert_variables()` | pass `get_object_vars()` first; the object forms are deprecated | 8.6 |
| Session handler with `create_sid()` only | implement both `create_sid()` and `validateId()`; partial handlers are deprecated and `session.use_strict_mode` is on by default | 8.6 |
| Text matching with `mb_ereg()` | PCRE with the `u` modifier; the mbregex family is deprecated in 8.6 and leaves in 9.0 | 8.6 |
| `__sleep()` and `__wakeup()` for serialization | `__serialize()` and `__unserialize()` (`__sleep()` and `__wakeup()` are soft-deprecated) | 8.5 |

Deprecations and renamed functions:

| Stale form | Current form | Since |
|---|---|---|
| Backtick operator | `shell_exec()` | 8.5 |
| `(boolean)`, `(integer)`, `(double)`, `(binary)` casts | `(bool)`, `(int)`, `(float)`, `(string)` | 8.5 |
| `is_double()`, `is_long()`, `is_integer()`, `doubleval()` | `is_float()`, `is_int()`, `floatval()` | 8.6 |
| `spl_object_hash()` | `spl_object_id()` | 8.6 |
| `spl_classes()` | `ReflectionExtension::getClassNames()` | 8.6 |
| `strcoll()` and `SORT_LOCALE_STRING` | `Collator` methods from intl | 8.6 |
| `metaphone()` | a userland phonetic library | 8.6 |
| `mysqli_stmt_init()` followed by a late prepare | `mysqli_prepare()` in one step | 8.6 |
| Third argument to `define()` | two-argument `define()` | 8.6 |
| `is_a()` with string input and `allow_string` false | `class_exists()` with autoload off, then `is_a()` with `allow_string` true | 8.6 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Prefer the project's Composer scripts when they exist. Otherwise run each command under a timeout:

```sh
timeout 60 composer validate --no-check-publish
timeout 120 composer audit
timeout 300 vendor/bin/php-cs-fixer check
timeout 300 vendor/bin/phpstan analyse --no-progress
timeout 600 vendor/bin/phpunit --no-coverage
```

- `php-cs-fixer fix` rewrites files; use `check` as the gate.
- `phpstan analyse -l max src tests` runs the strictest level when the config does not set one.
- `phpunit` selects subsets with `--testsuite`, `--filter`, and `--group`.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task checks a pinned version, a support date, or the source behind a claim |
