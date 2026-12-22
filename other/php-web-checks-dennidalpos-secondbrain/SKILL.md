---
name: php-web-checks
description: Checks for a PHP (Composer) web project with a JavaScript build. Use in repositories with composer.json before committing changes.
---

# PHP web checks

1. Read AGENTS.md and README first: their commands win over this list.
2. `composer install` from composer.lock; run the scripts defined in composer.json (for example `test`, `lint`) and `php -l` on changed files.
3. Front end: use the package.json scripts (`build`) as in the node-ts-checks skill; do not commit generated assets unless already tracked.
4. Never commit `.env` or credentials; use parameterized queries and escape output.
5. Report what ran and what failed or was skipped.
