---
name: npm-first-publish
description: Walk a new npm package through its first release, which trusted-publisher CI cannot do on its own. Use when a new package is ready for its first release, on "publish", "first publish", "release a new package", or when CI hits an npm publish E404.
---

# First publish of a new npm package

## The rule

A new package's first release is **0.0.1, published by CI**. The hand step only
claims the name: **0.0.0, published by hand**, before any release. Then the
trusted publisher is registered, and release-please's 0.0.1 is the first release
CI publishes (trusted publishing can't create a new name,
[npm/cli#8544](https://github.com/npm/cli/issues/8544)). A new package never
borrows the repo's version or another package's.

## Version setup, before the hand publish

In `release-please-config.json`, on the new package:

```
"initial-version": "0.0.1"
```

and seed `.release-please-manifest.json` with `0.0.0`, with the package's
`package.json` (and its lockfile entry) at `0.0.0`.

A seed alone yields 1.0.0 (a package with no release ignores its manifest
entry). Don't use `release-as`: it pins every later release too.
`initial-version` applies only while no release exists.

A package that is not the repo's root is its own release-please component, with
component tags (`<name>-vX.Y.Z`), and the shared release workflow's
`publish-path` names it.

Prove the version before any merge. Push the branch first: the dry-run reads the
config from GitHub, not the checkout.

```
npx release-please@17 release-pr --dry-run \
  --token "$(gh auth token)" --repo-url <owner/repo> \
  --target-branch <branch>
```

The proposal must read `<name>: 0.0.1`. No proposal at all means no releasable
commit (`feat:` or `fix:`) touches the package's path yet: add one, don't change
the config. Any other version: fix the config.

## Diagnose first

An E404 on the `PUT` during `npm publish` means no trusted publisher is
registered for that name yet, or no auth at all — not a missing package and not
a bad build. Check `npm view <name> version` against the registry before
touching anything. Do not edit the release workflow to fix this; a workflow that
is correct for every later release still fails on a name that was never claimed.

An E422 on the same `PUT`, after a provenance statement was published, means
`repository.url` is missing or doesn't match the repo: fix `package.json`; the
workflow and the publisher are fine.

## Preconditions before asking

All of these must already be green. Fix whichever is red; don't ask the user
until they are:

- the package is at 0.0.0 on the branch to publish from;
- the dry-run above proposes 0.0.1;
- `npm pkg get repository` names the GitHub repo (with `directory` for a
  workspace); the hand publish of 0.0.0 doesn't check it, CI's provenance-signed
  0.0.1 does;
- `npm run build` succeeds;
- the tests pass;
- `npm publish --dry-run` produced the tarball and its file list has been
  checked. `--dry-run` needs no auth, so there's no excuse for skipping it.

## Ask inline, not a card

Make the checkout yourself before asking: a worktree at the branch whose package
is at 0.0.0, installed and built, with `npm publish --dry-run` showing
`version: 0.0.0`. A version once published can never be reused, so never hand
over a `cd` into a directory you haven't just checked exists. Then ask the user
in chat for one command:

```
cd <that worktree> && npm login && npm publish   # workspace: -w <dir>; scoped name: --access public
```

`npm login` is named explicitly rather than left implicit — a past ask that
omitted it left them unsure what it would do. It opens (or prints) a browser
auth URL; they approve with their passkey. Never pass `--otp`. A scoped package
(`@scope/name`) publishes as private unless `--access public` or
`publishConfig.access: public` says otherwise, and a free account fails on
private. Provenance stays opt-in; leave it to CI.

## After the 0.0.0 publish

npm may show a `0.0.0-stage` placeholder for a few minutes while it processes
the publish. Wait for `0.0.0`; there is nothing to approve.

Register the trusted publisher for the package on npmjs.com (GitHub Actions
publisher: repo plus workflow filename). Under Allowed actions, tick
`npm publish`: a new publisher allows only `npm stage publish`. `npm dist-tag`
is needed only if the workflow runs that command. Then merge the release PR:
0.0.1 publishes from CI, and so does every later release. If it merged already
and its publish failed, dispatch the publish workflow on the release's tag
(`vX.Y.Z`, or `<name>-vX.Y.Z` for a component):

```
gh workflow run <workflow file> -R <owner/repo> --ref <tag>
```

## Assumption

Releases use npm trusted publishing (OIDC), not a stored automation token. Don't
"fix" a first-publish failure by adding a token secret: granular write tokens
expire within 90 days, and npm is removing publish from bypass-2FA tokens
(scheduled January 2027).
