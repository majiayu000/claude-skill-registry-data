---
name: core/fetch-saga
description: >-
  Use fetchSaga for native fetch calls in sagas, especially when request
  sharing, cancellation, or response-body lifetime matters.
type: sub-skill
requires:
  - core
  - core/sagas
triggers:
  - fetchSaga
  - fetch saga
  - native fetch in saga
  - fetch response body cancellation
---
# fetchSaga — agent implementation rules

Use this skill for Themis's abort-aware native fetch helper. The canonical
human-facing contract and longer examples are in
`@themislib/themis/docs/SAGAS.md` under **Abort-aware API Calls**.

## Public API

- Import `fetchSaga` from `@themislib/themis/saga` and call it with the same
  inputs as native `fetch` inside a typed-redux-saga generator.
- It returns a native `Response`, including for non-2xx HTTP statuses. Check
  `response.ok` and `response.status` when the caller needs an HTTP error path.
- The caller owns body consumption/parsing and any application dispatch or
  state updates; `fetchSaga` does not parse, dispatch, or manage state.

## Request sharing and cancellation

- Only equivalent pending GET/HEAD requests share a transport. This is
  in-flight sharing, not completed-result caching; later calls always fetch
  again.
- Matching uses the effective URL and safely keyable fetch options, including
  headers and credentials. Consumer signals are not part of the match; each
  caller's signal or saga cancellation removes only that consumer.
- A `Request` input matches only when callers pass the same `Request` object.
  Other methods and inputs/options that cannot be safely keyed (including
  request bodies and custom accessors or iterators) use independent fetches.
- Each waiting consumer may cancel independently. The shared transport is
  aborted only when its last waiting consumer leaves; pre-aborted consumers do
  not start or join it.
- Shared consumers receive independently readable `Response` objects when
  needed. Cloning tees the body and can buffer data for a slower or unread
  consumer; `Response` object identity is not guaranteed.
- Sharing ends as soon as fetch delivers the `Response`, not when the body is
  consumed. On this shared path, caller signals no longer control the transport
  or body after delivery. Independent fetches retain native caller-signal body
  cancellation.
- Saga cancellation through `fetchSaga` covers only the pending fetch-to-
  `Response` wait. For cancellation that includes body reading, use native
  `fetch` and consume the body inside `callWithAbort`; compose any caller signal
  with the helper signal using `AbortSignal.any` when needed.

## Example

Check the HTTP status and consume the body at the call site:

```ts
import { call } from "typed-redux-saga";
import { fetchSaga } from "@themislib/themis/saga";

type Item = { id: string; name: string };

function* loadItem() {
  const response = yield* fetchSaga("/api/items/42");
  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }

  const item: Item = yield* call([response, response.json]);
  return item;
}
```

## See also

- `core/sagas` — general typed-redux-saga implementation and lifecycle routing.
- `@themislib/themis/docs/SAGAS.md#abort-aware-api-calls` — full request,
  response, and cancellation contract.