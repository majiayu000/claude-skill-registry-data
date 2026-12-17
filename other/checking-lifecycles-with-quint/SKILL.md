---
name: checking-lifecycles-with-quint
description: Use when adding or changing lifecycle / async-ordering code in packages/renderer or packages/core (open/close/dispose, forwardFrames registration, frame fan-out, held/pending frames, resize rollback, Electron events that fire on a later tick), or when writing, running or reading a Quint spec under specs/*.qnt.
---

# Checking lifecycles with Quint

## Overview

`specs/*.qnt` model the state machines the unit tests cannot cover. Those
tests do not try every ordering of events. `quint run` samples many random
traces through the actions you declare and stops at the first state that
breaks an invariant. It samples; it does not enumerate every interleaving, so
"no violation found" is evidence, not a proof. Raise `--max-samples` /
`--max-steps` for more confidence, or use `quint verify` (Apalache) for a
bounded proof.

A counterexample only shows how the model behaves. **It is a bug only after it
reproduces against the implementation**, usually as a vitest case built on
the mocks the existing test file already has.

| Spec | Models | Issue it found |
|---|---|---|
| `specs/preview_manager.qnt` | `PreviewManager` open / close / dispose and the async `"closed"` event; per-page readiness (#291): a token per page load, acks in flight, `did-start-navigation` (own load vs a reload), `render-process-gone`, reloads deferred out of the navigation event (a load started inside it fails, electron#48004) and failing loads retried with backoff (250 ms doubling to 5 s, unbounded failures); invariants `readyMeansAcked`, `canRecover` (an open, alive Loading window always has a way back to Ready), `failureRunReportedOnce`, `retryBacksOff`; witnesses `neverRecoversAfterReissue`, `failuresStayShort`; bug modules `bugAckIgnoresToken` / `bugNavigationKeepsReady` / `bugReloadKeepsToken` / `preFix291` / `bugReloadInsideNavigation` / `bugIgnoresLoadFailure` / `bugCrashKeepsStarted` / `bugRetryForeverSilently` | #114; a stale ack, a self-reload or a crash leaving the preview ready (#291); a reload inside `did-start-navigation` stuck in Loading (`bugReloadInsideNavigation`, review of #317) |
| `specs/shared_texture_receiver.qnt` | mirrors the reducers in `shared-texture-receiver-phase.ts` (actions carry the event names: `framePushed`, `pushRejected`, `tick`, `sendSettled`, `countFailure`, `routeFrame`, `handOff`): push fan-out with per-slot `Idle \| Sending{queued?}`, the held frame of `Pushing{held}`, `SharedImport` refs; receive sources (push subscribe, fallback to poll, drop-latest poll), the circuit breaker as the edge to `Tripped` (push rejections included); the state stays field-encoded so bug modules reach combinations no phase describes, and `phaseOf` / `slotPhaseOf` map it onto `Idle` / `Polling` / `Pushing` / `Tripped` / `Disposed` (`Tripped` = stopped with `errors` at the threshold) and `SlotIdle` / `Sending` / `SendingQueued`; witness `deliveryNeverLeavesTripped`; bug modules per invariant; run with `--main=correct` | #115; the breaker re-tripping on an already-stopped receiver (#287, `noTripWhileStopped`; `bugCountWhileStopped` is the code before the fix) |
| `specs/texture_bridge_resize.qnt` | `TextureBridge` (`bridge-phase.ts`, R8b #257): `Live` / `Disposed`, `resize()` as stop + create-sender with a `sender-created` / `sender-failed` follow-up (rollback, dispose), the preview tap `Off` / `Applied` / `Polling{timer}` (`timerOnlyWithTap`), `forwardFrames` registrations (refusals, the later `"destroyed"` event, status dedupe), the Windows preview poll timer, `"resize"` only on success (`resizeEventOnlyOnSuccess`). Run with `--main=correct` / `--main=bug…` | #116; a poll timer outliving the tap (#340, `bugTimerOutlivesTap`) |
| `specs/frame_source_sender.qnt` | sender plugin: plugin phase (`Open` / `Disposed`, #251), shared receiver (`Idle` / `Receiving` / `Stopped` / `Released`) and connection (`Pending` / `Attached` / `Detached`) reducers, flipY-keyed registry (a receiver factory that re-enters `connect` for the same key, #292), re-entrant callbacks, a throwing `forwardFrames`, the circuit breaker stopping the receiver (`receiverStopsItself`), with an onError that re-enters `connect` for the same key mid-broadcast (#176, witness `neverRestartedByReentry`); bug modules per invariant | the admit-before-forward regression of the first reducer draft (caught before merge); a stopped receiver never restarting on reconnect (`bugNoRestartAfterStop`, review); a connect after plugin dispose building an unreleased receiver (`bugConnectAfterDispose`, #251); the outer register overwriting the entry a re-entrant factory connect added, leaking its receiver (`bugRegisterOverwrites`, `noOrphanReceiver`, #292) |
| `specs/texture_bridge_size_correction.qnt` | the codedSize correction of the window size (#111): up to `IN_FLIGHT` frames of an old size after each setSize, the settle-frames skip, a clamp, a display change, resize(), dispose(); a bug module breaking each invariant (`bugNoCap` through `attemptsCappedTest`, `bugNoClampGuard`, `bugNoDisposeGuard`, `bugNoSettle`) | a 1–2 px resize() mis-corrected by an in-flight frame of the old size (#189, `bugNoSettle`) |
| `specs/frame_source_router.qnt` | router prefix checks, longest-prefix routing, `Open` / `Disposed` reducer (dispose with throwing plugins, connect refused after dispose); bug modules per invariant | connect still routing after dispose (`bugConnectAfterDispose`, review) |
| `specs/texture_receiver_push.qnt` | native `TextureReceiver` push lifecycle (`Polling` / `Pushing` / `Stopped`), teardown effects interleaved with the native push thread, the `Open` / `Closed` pending cell, a `tsfn.call` that can fail (and a closing TSFN that takes no more calls); frames, undescribed frames and rejections on the one TSFN FIFO in native order with the sink's `RejectionGate` (`Delivering` / `Rejected(reason)`, #228 / #265): no stale rejection after a recovered frame, a reason not repeated until a frame re-arms it, no rejection swallowed (witness `neverReportedAfterFrame`: R(A), frame, R(A)); bug modules per invariant | — (no reproducible counterexample on `correct`; written for #180, extended for #265) |
| `specs/texture_sender_preview.qnt` | native `TextureSender` preview tap, mirroring `sender_phase.rs` (`Live` / `Stopped` / `Dropped`, plus the bug-only `Dropping`; `TapSlot::On` / `TapCell::Detached`): `set_preview` replace / clear / failure (macOS -2 clears; the -1 refusal is defensive and unreachable, modelled as an over-approximation), the native preview thread against the swap / destroy barriers, the TSFN queue with the `detached` flag and `PreviewGate`, a `tsfn.call` that fails only during env teardown (napi-rs 2 leaks the payload while the env is closing; witness `noTeardownLeak`), `stop()`, GC drop without `stop()` (R9b #259: `Drop` runs the `Stop` teardown and detaches the tap, so `neverDeliveredAfterDrop` holds; `bugDropSkipsDetach` is the pre-R9b drop); bug modules per invariant | — (no reproducible counterexample on `correct`; written for #258, updated for R9b #259) |

While an issue is open, its invariant **fails on purpose**: the spec models
the current code. When you fix the issue, change the matching action in the
spec so it follows the new code, and check that the invariant passes.

A **reachability witness** (for example `neverRestartedByReentry`) is a second kind of invariant that fails on purpose, permanently. It states "this path never happens", so its violation on `correct` proves the search reaches the path another invariant guards. It is not a bug. Mark it in the spec header as violated by design.

## Commands

```sh
pnpm run spec:typecheck                       # every spec; cheap, run before committing
pnpm exec quint run specs/<file>.qnt --invariant=<name> \
  --max-steps=12 --max-samples=30000 --seed=1 # random simulation (no Java needed)
pnpm exec quint run ... --mbt                 # also print the action taken at each step
```

- To get a short trace, lower `--max-steps` until the violation is just barely still found.
- Specs with bool consts (most of them now; check for `const` at the top of the module) are run through an instance module: add `--main=correct` (must hold) or `--main=bug<Name>` (must be violated). The commands are in each spec's header.
- `quint verify` needs Apalache (Java). It is not installed here; `run` has been enough.

## Modeling recipe

1. **Mirror the code, not the intent.** Use one action per public method or
   external event, and copy its guard clauses. Model each field the method
   reads or writes. A model of what the code *should* do finds nothing.
2. **Model the environment's timing explicitly.** If Electron delivers something
   on a later tick (`BrowserWindow` `"closed"`, `"destroyed"`, a promise from
   `sendSharedTexture` settling), make it a separate action with its own state
   (`Closing`, `inFlight`). Most of the bugs found so far live in that gap.
3. **Let failures be nondeterministic.** Use `nondet ok = Set(true, false).oneOf()` for
   every constructor or native call that can throw (`TextureSender`, `setPreview`).
4. **Put state in one record** (`var s: State`) when a method calls into
   another one (dispatch → fan-out → deliverNext). Then write the helpers as
   `pure def f(st: State, ...): State` and use `{ ...st, field: v }`.
5. **Write invariants as user-visible promises:** frames arrive in order,
   nothing is sent after dispose, no listener outlives its window, a live
   bridge owns a live sender.
6. **Confirm** every counterexample with a throwaway vitest case. Then delete
   the test or turn it into the regression test of the fix. If it does not
   reproduce, fix the model; do not file an issue.

## Quint gotchas met in this repo

| Symptom | Fix |
|---|---|
| `Name 'has' not found` on a map | `m.keys().contains(k)` |
| `Built-in name 'next' is redefined` | `next` is reserved; rename (`queued`) |
| Need to update one map entry | `m.set(k, v)` (key exists), `m.put(k, v)` (new key), `m.setBy(k, f)` |
| Loop over a set with state | `set.fold(st, (acc, x) => step(acc, x))` |
| Iteration order matters in the code | `fold` over a `Set` has no order; only model loops whose effects commute |
