---
name: zcrypto-bump-nautilus
description: Bump the nautilus-trader pin end to end, on one branch. Human-run only.
disable-model-invocation: true
---

# zcrypto-bump-nautilus

The one owner of the bump's order. The pieces it points at stay where they are: the attended pass is `infra/runbooks/order-semantics-verification.md`, the arming step is `infra/runbooks/engine-procedures.md`, the guards are tests, the records are `docs/reference/adapter-verification/` and `cli/engine/order-semantics-verified.json`. This page says what happens in which order and hands off by pointer; it copies none of those texts, so there is one carrier of each.

**The bump, its attended pass and its registration land in one pull request**, red until the write-up lands: `infra/runbooks/order-semantics-verification.md` §1.6 says why, §7.4 (1) what alone registers a version.

## What a bump costs, so the decision is taken once

An attended session for the pass (`order-semantics-verification.md` §0: ~EUR 0.16 of fees and spread on the normal path), the pin frozen from the pass to the merge (§1.6), and an engine converge inside an inter-cycle gap for the rollout. A build is bumped for a reason the branch names: an upstream fix the engine waits on, a Dependabot reminder whose build carries one, or a premise a spec rests on that the nightly has moved.

## Step 1 — the candidate build

1. Read the index raw and grep it: `curl -fsS https://packages.nautechsystems.io/simple/nautilus-trader/index.html | grep -oE '2\.0\.0rc[0-9]+\.dev[0-9]{8}(\+[0-9]+)?' | sort -uV`. A summarising fetch of the page truncates without saying so, so the raw fetch is the read.
2. Filter to `^2\.0\.0rc[0-9]+\.dev[0-9]{8}$` before taking the newest. A `+NNNNN` suffix is an ad-hoc build, deleted hours after creation; one date can carry both forms, and pinning the suffixed one breaks `uv lock` on the next resolve, far from its cause.
3. Verify the premise the bump is taken for against upstream, not against the date: the `nightly` branch's tip (`gh api repos/nautechsystems/nautilus_trader/compare/<merge-sha>...nightly --jq .status` reads `ahead` or `identical` for a merged PR), the upstream build run's sha, and the wheel's `last-modified` on the index.
4. Read the upstream items the engine waits on — the `WORK-ITEMS QUEUE` items of `.local/memo.md` whose `DependsOn:` names an upstream release, fix or issue — and the release notes from the pin up to the candidate, and what each does to this bump; the node's client wiring is read against their compatibility notes.

## Step 2 — the branch

1. Cut `feat/engine-arm-<build>` from `develop` into its own worktree; move `pyproject.toml`'s `nautilus-trader===<build>` and run `uv lock` (the lock resolves through the `nautechsystems` index `pyproject.toml` names) and `uv sync`.
2. Open the draft PR through `open-pr` at the first commit, its red expected: the pin test fails by design until Step 5, and CI's `-x` stops the run there, so the test files sorting after it mostly do not run before Step 5. Step 3, run locally, is the pre-money gate; a CI red for another reason, before the pin test, is read first.
3. Close the Dependabot reminder PR for the same build as superseded, with this branch named in the comment; the `dependabot` skill leaves that PR open by design and this is where it ends.

## Step 3 — the static guards and the premises

Run on the bump branch, before any money:

- `tests/test_nautilus_adapter.py` — the installed version equals the pin, and a pin past `_NEWEST_PIN_WITHOUT_THE_TWO_START_CASE` owes the two-start case its red names, on the bump's branch. That limit is not moved to clear the red.
- `tests/test_nautilus_interface_pin.py` — the symbols, shapes and values `cli/` depends on, at the paths it imports them from; this file answers "what changed under us" in one run.
- `tests/test_kraken_wheel_contract.py`, `tests/test_kraken_order_semantics_probe.py` and `tests/test_order_semantics_probe.py` — the harness and its contract against the new wheel.
- `tests/test_cache_restart.py` — the two-process restart harness against a real `valkey-server`, the library's restore and reconciliation paths on this build. Its spot-lot and DOGE cases record what `2.0.0rc6.dev20260921` does and are expected red where that is fixed: `docs/reference/adapter-verification/2.0.0rc6.dev20260921.md`'s `## For the next pin` says what each red is, and each is written to the new record before its case is re-recorded.
- `tests/test_engine_stub_fidelity.py` — each engine-suite double classified against the installed type, the guard that catches a real type moving under a stub; with it `tests/test_engine_node.py`, `tests/test_kraken_window_reads.py` and `tests/test_engine_flatten.py`, which build the node or drive the client on this wheel.
- `ZCRYPTO_LIVE_VENUE_TESTS=1 uv run pytest tests/test_engine_node.py -k test_the_listing_the_book_reads -q -p no:cacheprovider` — the floors the venue book keeps against public `AssetPairs` on all twelve legs; without the flag it reads as a skip.

A change one of these reports is read, then either absorbed on the branch or the reason the build is held; the guard is re-pinned to the new shape, not loosened.

The wheel ships stripped: `_libnautilus.cpython-*.so` with no symbols, no sdist, no source checkout. A question about the adapter's behaviour on this build is answered by what the installed package states — PyO3 signatures and docstrings through introspection, the `.pyi` stubs, a `strings` dump whose Rust doc comments survive concatenated without separators — with a positive control beside each negative (another adapter's strings found by the same query), and by an empirical probe where those fall short. Binding a dated dev wheel to a guessed upstream commit is a version error, and a wrong commit answering a gate question is worse than no answer.

Then the premises: each spec whose decisions rest on the library's startup or reconciliation behaviour names what it measured, and Step 1 item 4's read says which of those a build moved. Re-measure them on this build, on the branch, and write the reading into the record page Step 5 opens.

## Step 4 — the attended pass

`infra/runbooks/order-semantics-verification.md`, in full, from the bump branch's worktree (§2), on the candidate Step 2 installed.

## Step 5 — the write-up

`order-semantics-verification.md` §7.4, whole, on the same branch, Step 3's premise readings on the record page. A version's note in `cli/engine/order-semantics-verified.json` records what that pass said, dated; a later bump leaves an earlier note as written.

## Step 6 — landing and rollout

1. The review trio, the undraft through `open-pr`, the merge through `merge-pr` on the owner's word. A pin past `dev20261103`, Step 3's `_NEWEST_PIN_WITHOUT_THE_TWO_START_CASE`, owes an owner's read before that merge, nothing the engine does: from the workstation, `uv run python infra/scripts/grafana-query.py 'zcrypto_exec_reconciliation_positions{host="zcrypto"}'` reads 0 by value. Above 0, the pin stays off `develop` and `infra/runbooks/engine.md#zcrypto-engine-reconciliation-position` names what stands; `(no series)` is a read that has not completed, or an engine running without the cache, which publishes none, and the merge waits for a read.
2. The engine image built from the merged tree, rolled through `zcrypto-rollout-image`. A wheel past `dev20261103` takes item 1's read again immediately before the rollout; `zcrypto-rollout-image`'s *Engine converges* says what each reading does. The bump past upstream PR #5155 rolls in one rollout with the engine changes deferred past rung 2's box, `docs/research/14.phase6-decisions.md`'s `[iter-173]` list, and not ahead of that list's item 2: the ordering constraint its item 5 states. A wheel that changes what the store holds — a record's shape, or the asset codes the instruments and the account are keyed by — takes a store rebuilt before its first start: with the account flat and the engine stopped, every key under the trader prefix deleted by `infra/scripts/cache-prefix-clear.py`, as `infra/runbooks/engine-procedures.md#engine-clear-stored-account-prefix-wide` runs it; never `flush_on_start`, which empties the whole logical database at every start (`tests/test_engine_node.py` pins it `False`). The first starts after such a bump read the cache load's ERROR count, 0 being the pass. A wheel that writes instruments through a blocking EVAL also reads 0 `Error on cache insert` at each start, `instruments:*` keys near probe 3's `instruments loaded`, and the data-connect to exec-connect gap inside the 60 s `timeout_connection`; and with a fill in the last 720 minutes `external=N` and an `Applied N bounded fill(s)` WARN per instrument at the first start are benign on a flat account, while the same wording with an own position open means the position may be stale.
3. Arming, by `infra/runbooks/engine-procedures.md#engine-probe-window`'s pre-probe steps, the record's `## Owed checks not discharged by this pass` discharged first.

## Closeout

- The engine restart rule's lift: on a build carrying #5065 the rule waits on the live read its version record's *When the operating rule lifts* names, a bullet the new pin's record carries forward.
- Rung 3's precondition, when this build carries the adapter's fix of the spot-lot restore: the two reads `docs/research/00.master-plan.md` §12 names, together — Step 3's spot-lot case red at its restore assertion, and one spot lot restored live across an engine restart at Kraken's quantity with no `EXTERNAL` line beside it.
- Each `WORK-ITEMS QUEUE` item of `.local/memo.md` whose `DependsOn:` names an upstream wait re-trued to what the next bump waits on: the text goes to `zcrypto-marco`, the memo's one writer.
